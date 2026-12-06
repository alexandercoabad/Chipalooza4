"""Chipalooza v2 top cell, step 2: floorplan.  Places the 24 sub-cell instances (16 distinct layout cells) of the amplifier in rows, writes the placed GDS and a labelled diagram.
Every block has its pins (metal2 labels) on its LEFT edge, so each block gets an escape margin on its left; rows are separated by routing channels.
All numbers are micrometres; the position given is the lower-left corner of the block's GDS bounding box.
usage: python3 floorplan.py    (run from layout/common; reads layout/<cell>/<cell>.gds, writes layout/top/)"""
import os, sys, json
import klayout.db as db
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); OUT = os.path.join(ROOT, 'top')
ESC = {'v2_decoder': 40.0, 'v2_lvlup': 14.0, 'v2_lvlup_en': 14.0}     # escape margin left of a block (um): vertical wires leave the block pins here (default 30)
CH = float(os.environ.get("CH", 8.0))       # routing channel between rows (um)
ESCF = float(os.environ.get("ESCF", 0.85))   # scale of the escape margins
RF_X = float(os.environ.get("RF_X", 5.0))     # gap left of the tall feedback resistor to the nearest block
def bbox(cell):
    ly = db.Layout(); ly.read(os.path.join(ROOT, cell, cell + '.gds')); b = ly.top_cell().dbbox(); return b.width(), b.height()
SIZE = {c: bbox(c) for c in ['v2_decoder', 'v2_lvlup', 'v2_lvlup_en', 'v2_core_fets', 'v2_rf', 'v2_rin_sw', 'v2_rin_res', 'v2_cf_sw', 'v2_cf_caps', 'v2_cc_sw', 'v2_cc_caps']}
# rows from the bottom: (row name, [(instance, cell, rotation)]) ; rotation 'R90' turns the tall resistor cell on its side (pins then sit on the bottom edge)
ROWS = [      # items: (instance, cell, rotation[, y offset inside the row (um)]); a row is as tall as its tallest item
    ('control decoder',  [('xdec', 'v2_decoder', 'R0')]),
    ('level shifters',   [(f'xsh_s{k}', 'v2_lvlup', 'R0') for k in range(8)] + [('xsh_h1', 'v2_lvlup', 'R0'), ('xsh_h2', 'v2_lvlup', 'R0')]),
    ('core',             [('xcore_fets', 'v2_core_fets', 'R0')]),
    ('rin and cf switches', [('xrin_sw', 'v2_rin_sw', 'R0'), ('xrin_res', 'v2_rin_res', 'R0'), ('xcf_sw', 'v2_cf_sw', 'R0'), ('xsh_en', 'v2_lvlup_en', 'R0')]),
    ('cc switches',      [('xcc_sw', 'v2_cc_sw', 'R0')] + [(n, 'v2_lvlup', 'R0') for n in ('xsh_h3', 'xsh_l1', 'xsh_l2', 'xsh_l3')]),
    ('capacitors',       [('xcc_caps', 'v2_cc_caps', 'R0'), ('xcf_caps', 'v2_cf_caps', 'R0')]),
]
def dims(cell, rot):
    w, h = SIZE[cell]; return (h, w) if rot == 'R90' else (w, h)
def place():
    pl = []; y = 0.0; die_w = 0.0
    for rname, items in ROWS:
        x = 0.0; hrow = max((it[3] if len(it) > 3 else 0) + dims(it[1], it[2])[1] for it in items); col = {}
        for it in items:
            inst, cell, rot = it[:3]; yo = it[3] if len(it) > 3 else 0; w, h = dims(cell, rot)
            if yo:                                   # second line of a stack: same x as the first-line item above it
                x0 = col[len(col) - 3 + [i[0] for i in items if len(i) > 3 and i[3] == yo].index(inst)]; pl.append(dict(inst=inst, cell=cell, rot=rot, x=x0, y=y + yo, w=w, h=h, row=rname)); continue
            x += ESC.get(cell, 30.0) * ESCF; col[len(col)] = x; pl.append(dict(inst=inst, cell=cell, rot=rot, x=x, y=y, w=w, h=h, row=rname)); x += w
        die_w = max(die_w, x); y += hrow + CH
        if rname == 'core': ycore = pl[-1]['y']
    w, h = dims('v2_rf', 'R0')                      # the tall resistor stands right of the rows, below the capacitor row, as far left as the rows it passes allow
    ycap = next(b['y'] for b in pl if b['row'] == 'capacitors'); yrf = max(0.0, ycap - CH - h)
    xrf = max(b['x'] + b['w'] for b in pl if b['y'] < yrf + h and b['y'] + b['h'] > yrf) + RF_X
    pl.append(dict(inst='xcore_rf', cell='v2_rf', rot='R0', x=xrf, y=yrf, w=w, h=h, row='feedback resistor')); die_w = max(die_w, xrf - RF_X)
    for i, a in enumerate(pl):                      # no two blocks may overlap
        for b in pl[i + 1:]:
            assert a['x'] + a['w'] <= b['x'] or b['x'] + b['w'] <= a['x'] or a['y'] + a['h'] <= b['y'] or b['y'] + b['h'] <= a['y'], (a['inst'], b['inst'])
    return pl, max(die_w, xrf + w) + 15, max(y - CH, yrf + h)
if __name__ == '__main__':
    pl, W, H = place(); os.makedirs(OUT, exist_ok=True)
    json.dump(dict(die=[W, H], blocks=pl), open(os.path.join(OUT, 'floorplan.json'), 'w'), indent=1)
    # placed GDS: every block GDS is read into one layout (clashing child cell names are renamed), top cell = instances only
    ly = db.Layout(); ly.dbu = 0.001; top = ly.create_cell('chipalooza_v2_amp'); tops = {}
    opt = db.LoadLayoutOptions(); opt.cell_conflict_resolution = db.LoadLayoutOptions.CellConflictResolution.RenameCell
    for c in sorted({b['cell'] for b in pl}):
        before = set(ly.cell_names()) if hasattr(ly, 'cell_names') else set(); ly.read(os.path.join(ROOT, c, c + '.gds'), opt); tops[c] = ly.cell(c)
    for b in pl:
        cell = tops[b['cell']]; bb = cell.dbbox(); rot = b['rot']
        if rot == 'R90': t = db.DCplxTrans(1, 90, False, 0, 0); bb2 = cell.dbbox().transformed(t); tr = db.DCplxTrans(1, 90, False, b['x'] - bb2.left, b['y'] - bb2.bottom)
        else: tr = db.DCplxTrans(1, 0, False, b['x'] - bb.left, b['y'] - bb.bottom)
        top.insert(db.DCellInstArray(cell.cell_index(), tr))
    li = ly.layer(235, 4); top.shapes(li).insert(db.DBox(0, 0, W, H))
    ly.write(os.path.join(OUT, 'v2_top_placed.gds'))
    for b in pl: print(f"{b['inst']:12s} {b['cell']:13s} {b['rot']:3s} x={b['x']:7.1f} y={b['y']:7.1f}  {b['w']:6.1f} x {b['h']:6.1f}")
    area = sum(b['w'] * b['h'] for b in pl)
    print(f'die {W:.1f} x {H:.1f} um = {W*H:.0f} um2; block area {area:.0f} um2 ({100*area/(W*H):.0f} %)')
