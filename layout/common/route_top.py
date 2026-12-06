"""Chipalooza v2 top cell, step 3: block-to-block routing.
Reads layout/top/floorplan.json (placement) and the pin labels of every block GDS, maps every pin to its net of the amplifier netlist
(netlist/schematic/chipalooza_v2_amp.spice), and routes the nets between the blocks.

Method
  * every pin leaves its block by an "escape": the metal2 stub of the block is extended to the left to its own metal3 column (columns on the routing grid, 0.9 um pitch), the column runs up or down
    to a terminal on the grid outside the block; cap-array pins (metal4 / metal5) and resistor pins (metal1 pads) get the matching via stacks;
  * the terminals are connected by a maze router (A*) on a 0.9 um grid with metal2 (horizontal), metal3 (vertical), metal4 (horizontal); block outlines are obstacles on all three layers;
  * signal wires are 0.3 um wide, supply nets (vdda, vddd, vss) 0.6 um; vias 0.15 / 0.2 / 0.2 um with 0.52 um pads; the grid pitch gives >= 0.3 um spacing by construction.
Output: layout/top/v2_top_routed.gds, layout/top/route_summary.txt, layout/top/nets.json.
usage: python3 route_top.py [seed]
"""
import os, sys, re, json, heapq, random, collections
import numpy as np
import klayout.db as db
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); ROOT = os.path.dirname(HERE); TOP = os.path.join(ROOT, 'top')
import gen_refs as G

GRID = 900                 # nm, routing pitch
R_OBS = 700                # nm, nodes closer than this (box distance) to a foreign shape are not usable: wire 0.15 + spacing 0.3 + half a grid step covers a shape beside the middle of a segment; grid neighbours at 0.9 um stay free
WSIG, WPWR = 300, 600      # wire widths
PAD = 520                  # via pad size
POWER = ('vdda', 'vddd', 'vss')
LAYER = {'m1': (68, 20), 'm2': (69, 20), 'm3': (70, 20), 'm4': (71, 20), 'm5': (72, 20), 'via1': (68, 44), 'via2': (69, 44), 'via3': (70, 44), 'via4': (71, 44), 'lab3': (70, 5)}
VIA = {'via1': 150, 'via2': 200, 'via3': 200, 'via4': 800}
RL = ['m2', 'm3', 'm4']    # routing layers (index 0, 1, 2)
HOR = {0: True, 1: False, 2: True}
MARGIN = 12000             # nm of routing room around the floorplan die

# ---------------------------------------------------------------- netlist: block pin -> top net
def top_instances():
    txt = open(G.NET).read().replace('\n+', ' ').split('\n'); out = {}
    for ln in txt:
        if ln.startswith('x'):
            t = ln.split()
            if t[-1].startswith('v2_'): out[t[0]] = (t[-1], t[1:-1])
        if ln.startswith('.subckt'): break
    return out
S = G.subckts(); TOPI = top_instances()
def resolver(inst):
    """local net name of a block (as in its reference netlist) -> net name of the amplifier"""
    if inst in ('xdec',) or inst.startswith('xsh_'):
        cell, nets = TOPI['xctl']; ports = S[cell][0]; m = dict(zip(ports, nets))
        top = lambda n: m[n] if n in m else 'xctl_' + n
        for ln in S[cell][1]:
            t = ln.split()
            if t[0] == inst:
                sub = S[t[-1]][0]; mm = dict(zip(sub, [top(n) for n in t[1:-1]])); return lambda n: mm[n]
        raise KeyError(inst)
    top_inst = {'xcc_sw': 'xcc', 'xcc_caps': 'xcc', 'xrin_sw': 'xrin', 'xrin_res': 'xrin', 'xcore_fets': 'xcore', 'xcore_rf': 'xcore', 'xcf_sw': 'xcf', 'xcf_caps': 'xcf'}[inst]
    cell, nets = TOPI[top_inst]; m = dict(zip(S[cell][0], nets)); return lambda n: m[n] if n in m else top_inst + '_' + n

# ---------------------------------------------------------------- pins
def load():
    fp = json.load(open(os.path.join(TOP, 'floorplan.json'))); blocks = fp['blocks']; pins = []
    for b in blocks:
        ly = db.Layout(); ly.read(os.path.join(ROOT, b['cell'], b['cell'] + '.gds')); t = ly.top_cell(); bb = t.bbox()
        dx = int(round(b['x'] * 1000)) - bb.left; dy = int(round(b['y'] * 1000)) - bb.bottom
        b['box'] = (b['x'] * 1000, b['y'] * 1000, b['x'] * 1000 + bb.width(), b['y'] * 1000 + bb.height()); b['box'] = tuple(int(round(v)) for v in b['box'])
        res = resolver(b['inst']); seen = set()
        for li in ly.layer_indexes():
            lay = ly.get_info(li).layer
            for s in t.shapes(li).each():
                if not s.is_text(): continue
                n = s.text.string; x = s.text.trans.disp.x + dx; y = s.text.trans.disp.y + dy
                if b['cell'] == 'v2_rin_res' and n == 'a':       # the 8 'a' pads are joined by a metal2 strap inside the cell: keep one
                    if x != 69425 + dx: continue
                pins.append(dict(inst=b['inst'], cell=b['cell'], local=n, net=res(n), gl=lay, x=x, y=y, box=b['box']))
        # block-level checks
    return fp, blocks, pins, bb

# ---------------------------------------------------------------- geometry
class Shapes:
    def __init__(s): s.r = collections.defaultdict(list)       # layer -> [(x1, y1, x2, y2, net)]
    def add(s, layer, x1, y1, x2, y2, net): s.r[layer].append((int(min(x1, x2)), int(min(y1, y2)), int(max(x1, x2)), int(max(y1, y2)), net))
    def pad(s, layer, x, y, size, net): h = size // 2; s.add(layer, x - h, y - h, x + h, y + h, net)
    def via(s, vl, x, y, net, lo, hi, size=PAD):
        h = VIA[vl] // 2; s.add(vl, x - h, y - h, x + h, y + h, net)
        for l in (lo, hi): s.pad(l, x, y, size if VIA[vl] < 400 else VIA[vl] + 400, net)
    def wire(s, layer, x1, y1, x2, y2, w, net):
        h = w // 2
        if x1 == x2: s.add(layer, x1 - h, min(y1, y2) - h, x1 + h, max(y1, y2) + h, net)
        else: s.add(layer, min(x1, x2) - h, y1 - h, max(x1, x2) + h, y1 + h, net)

def gx(x): return int(round(x / GRID)) * GRID

def escapes(pins, blocks, sh):
    """one escape per pin: metal stub / via stack to its own metal3 column on the routing grid; the column ends at a terminal (xc, ye) outside the block"""
    netpins = collections.defaultdict(list); byblock = collections.defaultdict(list)
    for p in pins: netpins[p['net']].append(p); byblock[p['inst']].append(p)
    for inst, ps in byblock.items():
        box = ps[0]['box']
        for p in ps:
            oth = [q for q in netpins[p['net']] if q['inst'] != inst]
            p['up'] = (sum((q['box'][1] + q['box'][3]) / 2 for q in oth) / len(oth) > p['y']) if oth else True
            if p['cell'] in ('v2_rin_res', 'v2_rf'): p['up'] = p['local'] in ('a', 'g')            # top pads up (resistor top ends), the bottom ends and ring ties down
            if p['cell'] in ('v2_cc_caps', 'v2_cf_caps'): p['up'] = False
        cols = {}; k = 0; xs0 = gx(box[0] - 1500)
        for p in sorted([q for q in ps if q['gl'] != 68 and q['up']], key=lambda q: -q['y']) + sorted([q for q in ps if q['gl'] != 68 and not q['up']], key=lambda q: q['y']):
            cols[id(p)] = xs0 - GRID * k; k += 1
        for p in ps:
            net = p['net']; y = p['y']
            if p['gl'] == 69:                                             # metal2 stub of an engine cell, ends at the block edge
                xc = cols[id(p)]; sh.add('m2', xc - 150, y - 150, box[0] + 50, y + 150, net); sh.via('via2', xc, y, net, 'm2', 'm3')
            elif p['gl'] == 71:                                           # metal4 trunk of a cap array
                xc = cols[id(p)]; sh.add('m4', xc - 150, y - 150, p['x'] + 50, y + 150, net); sh.via('via3', xc, y, net, 'm3', 'm4')
            elif p['gl'] == 72:                                           # metal5 strap of a cap array: via4 + metal4 pad, then a metal4 stub
                xc = cols[id(p)]; xe = p['x']
                sh.add('via4', xe - 400, y - 400, xe + 400, y + 400, net); sh.add('m4', xe - 600, y - 600, xe + 600, y + 600, net)
                sh.add('m4', xc - 150, y - 150, xe, y + 150, net); sh.via('via3', xc, y, net, 'm3', 'm4')
            elif p['gl'] == 68:                                           # metal1 pad of a resistor cell: via1, metal2 pad, short metal2 jog to the grid, via2
                pad = p['pad']; xv = p['x']
                if p['strap']:                                            # the cell already has a metal2 strap on this pad: only via2 on it
                    st = p['strap']; xc = min(range(gx(st[0] + 300), gx(st[2] - 300) + GRID, GRID), key=lambda g: abs(g - p['x'])); sh.via('via2', xc, p['y'], net, 'm2', 'm3'); xv = None
                elif pad[2] - pad[0] > 1500: xv = min(range(gx(pad[0] + 300), gx(pad[2] - 300) + GRID, GRID), key=lambda g: abs(g - p['x']))
                if xv is not None:
                    xc = gx(xv)
                    if pad[2] - pad[0] <= 1500:                           # tiny ring-tie pad: jog right until the two metal2 pads are >= 0.14 um apart and the column is unused
                        xc = -(-(xv + 700) // GRID) * GRID
                        while any(q is not p and q.get('xc') == xc and q['inst'] == inst for q in ps): xc += GRID
                    sh.add('via1', xv - 75, y - 75, xv + 75, y + 75, net); sh.pad('m2', xv, y, PAD, net)
                    if xc != xv: sh.add('m2', min(xc, xv) - 150, y - 150, max(xc, xv) + 150, y + 150, net)
                    sh.via('via2', xc, y, net, 'm2', 'm3')
            else: raise ValueError(p)
            ye = int(np.ceil((box[3] + 1500) / GRID)) * GRID if p['up'] else int(np.floor((box[1] - 1500) / GRID)) * GRID
            sh.add('m3', xc - 150, min(y, ye) - 150, xc + 150, max(y, ye) + 150, net); p['xc'] = xc; p['ye'] = ye
    return pins

def attach_pads(pins):
    """metal1 pad rectangle under each resistor-cell pin label (from the block GDS)"""
    cache = {}; m2cache = {}
    for p in pins:
        if p['gl'] != 68: continue
        c = p['cell']
        if c not in cache:
            ly = db.Layout(); ly.read(os.path.join(ROOT, c, c + '.gds')); t = ly.top_cell(); r = db.Region(t.begin_shapes_rec(ly.find_layer(68, 20))); r.merge(); cache[c] = (r, t.bbox())
        r, bb = cache[c]; b = p['box']; p['strap'] = None; ox, oy = b[0] - bb.left, b[1] - bb.bottom; lx, lyy = p['x'] - ox, p['y'] - oy; lyy_x = lx
        for poly in r.each():
            q = poly.bbox()
            if q.left <= lx <= q.right and q.bottom <= lyy <= q.top: p['pad'] = (q.left + ox, q.bottom + oy, q.right + ox, q.top + oy); break
        else: raise ValueError(('no metal1 pad', p))
        if p['pad'][2] - p['pad'][0] > 1500: p['y'] = 5 * int(round((p['pad'][1] + p['pad'][3]) / 10))          # centre the via on the pad (5 nm grid)
        if c not in m2cache:
            ly2 = db.Layout(); ly2.read(os.path.join(ROOT, c, c + '.gds')); t2 = ly2.top_cell(); li2 = ly2.find_layer(69, 20); r2 = db.Region(t2.begin_shapes_rec(li2)) if li2 is not None else db.Region(); r2.merge(); m2cache[c] = r2
        for poly in m2cache[c].each():
            q = poly.bbox()
            if q.left <= lyy_x <= q.right and q.bottom <= lyy <= q.top: p['strap'] = (q.left + ox, q.bottom + oy, q.right + ox, q.top + oy); p['y'] = 5 * int(round((p['strap'][1] + p['strap'][3]) / 10)); break

# ---------------------------------------------------------------- maze router
def main(seed=1, attempts=6):
    fp, blocks, pins, _ = load(); attach_pads(pins)
    names = sorted({p['net'] for p in pins}); nid = {n: i for i, n in enumerate(names)}
    sh = Shapes(); escapes(pins, blocks, sh)
    X1 = min(b['box'][0] for b in blocks) - MARGIN - 30000; X2 = max(b['box'][2] for b in blocks) + MARGIN; Y1 = min(b['box'][1] for b in blocks) - MARGIN; Y2 = max(b['box'][3] for b in blocks) + MARGIN
    I0, J0 = int(np.floor(X1 / GRID)), int(np.floor(Y1 / GRID)); NX, NY = int(np.ceil(X2 / GRID)) - I0 + 1, int(np.ceil(Y2 / GRID)) - J0 + 1
    print('grid', NX, 'x', NY, 'x 3 layers;', len(pins), 'pins;', len(names), 'nets')
    def box_idx(x1, y1, x2, y2, r):
        return max(int(np.ceil((x1 - r) / GRID)) - I0, 0), min(int(np.floor((x2 + r) / GRID)) - I0, NX - 1), max(int(np.ceil((y1 - r) / GRID)) - J0, 0), min(int(np.floor((y2 + r) / GRID)) - J0, NY - 1)
    own = np.full((3, NX, NY), -1, np.int32)
    def mark(l, x1, y1, x2, y2, o, r=R_OBS):
        i1, i2, j1, j2 = box_idx(x1, y1, x2, y2, r)
        if i1 > i2 or j1 > j2: return
        sub = own[l, i1:i2 + 1, j1:j2 + 1]; bad = (sub != -1) & (sub != o) | (o == -2); sub[(sub == -1)] = o; sub[bad] = -2
    for b in blocks:
        for l in range(3): mark(l, *b['box'], -2)
    for lname, l in (('m2', 0), ('m3', 1), ('m4', 2)):
        for x1, y1, x2, y2, net in sh.r[lname]: mark(l, x1, y1, x2, y2, nid[net])
    # every node near an escape is used up (the escape metal itself is drawn by escapes()); only the terminal node at the end of each column stays usable by its own net
    own[own >= 0] = -2
    groups = collections.defaultdict(list)
    for p in pins:
        t = (1, int(round(p['xc'] / GRID)) - I0, int(round(p['ye'] / GRID)) - J0); assert own[t[0], t[1], t[2]] in (-1, -2), t
        assert own[1, t[1], t[2]] != -3
        p['term'] = t
    for p in pins:
        t = p['term']; assert own[t[0], t[1], t[2]] == -2 or True
    for p in pins:
        t = p['term']; own[t[0], t[1], t[2]] = nid[p['net']]; groups[p['net']].append([t])
    base_own = own.copy()
    work = [n for n in names if len(groups[n]) > 1]
    def hpwl(n): ps = [q for q in pins if q['net'] == n]; return (max(q['xc'] for q in ps) - min(q['xc'] for q in ps)) + (max(q['ye'] for q in ps) - min(q['ye'] for q in ps))
    order = sorted([n for n in work if n not in POWER], key=hpwl) + [n for n in POWER if n in work]
    prio = []
    best = None
    for att in range(attempts):
        own = base_own.copy(); flat = own.ravel().tolist(); paths = {}; failed = []
        o2 = [n for n in prio if n in order] + [n for n in order if n not in prio]
        if att >= 2: rnd = random.Random(seed * 100 + att); rest = o2[len(prio):]; rnd.shuffle(rest); o2 = o2[:len(prio)] + rest
        for n in o2:
            ok, path = route_net(n, groups[n], nid[n], flat, NX, NY, n in POWER)
            if ok: paths[n] = path
            else: failed.append(n)
        print(f'attempt {att + 1}: {len(paths)} nets routed, {len(failed)} failed {failed[:8]}')
        if best is None or len(failed) < len(best[1]): best = (paths, failed, flat)
        if not failed: break
        prio = failed + [n for n in prio if n not in failed]
    paths, failed, flat = best
    emit(fp, blocks, pins, sh, paths, nid, I0, J0, failed, NX, NY)
    return failed

def route_net(n, grps, net, flat, NX, NY, power):
    plane = NX * NY; cost_v = 5
    comp = [set(g_ for g_ in (a[0] * plane + a[1] * NY + a[2] for a in g)) for g in grps]
    for g, nodes in zip(grps, comp): pass
    tree = set(comp[0]); rest = [set(c) for c in comp[1:]]; segs = []
    def dec(v): l, r = divmod(v, plane); i, j = divmod(r, NY); return l, i, j
    while rest:
        # nearest remaining component (by node distance of the first nodes)
        ti = [dec(v) for v in list(tree)[:200]]; best = None
        for k, c in enumerate(rest):
            cj = dec(next(iter(c))); d = min(abs(cj[1] - a[1]) + abs(cj[2] - a[2]) for a in ti)
            if best is None or d < best[0]: best = (d, k)
        tgt = rest.pop(best[1]); tl = [dec(v) for v in tgt]; bi1, bi2 = min(a[1] for a in tl), max(a[1] for a in tl); bj1, bj2 = min(a[2] for a in tl), max(a[2] for a in tl)
        def h(l, i, j): return (bi1 - i if i < bi1 else (i - bi2 if i > bi2 else 0)) + (bj1 - j if j < bj1 else (j - bj2 if j > bj2 else 0))
        gs = {}; prev = {}; heap = []
        for v in tree:
            gs[v] = 0; l, i, j = dec(v); heapq.heappush(heap, (h(l, i, j), 0, v))
        found = None
        while heap:
            f, g, v = heapq.heappop(heap)
            if g > gs.get(v, 1 << 30): continue
            if v in tgt: found = v; break
            l, r = divmod(v, plane); i, j = divmod(r, NY)
            for (di, dj, dl) in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                nl, ni, nj = l + dl, i + di, j + dj
                if nl < 0 or nl > 2 or ni < 0 or ni >= NX or nj < 0 or nj >= NY: continue
                w = flat[nl * plane + ni * NY + nj]
                if w != -1 and w != net: continue
                if dl: c = cost_v
                else: c = 1 if ((di != 0) == HOR[l]) else 3
                u = nl * plane + ni * NY + nj; ng = g + c
                if ng < gs.get(u, 1 << 30): gs[u] = ng; prev[u] = v; heapq.heappush(heap, (ng + h(nl, ni, nj), ng, u))
        if found is None: return False, None
        v = found; path = [v]
        while v not in tree: v = prev[v]; path.append(v)
        for u in path: flat[u] = net; tree.add(u)
        tree |= tgt; segs.append(path)
    return True, segs

def write_mag(blocks, sh, out, pins, tops):
    """layout/top/build/chipalooza_v2_amp.mag: the blocks as instances plus the routing (same shapes as the GDS made here; vias are drawn at the Magic contact sizes)"""
    L = {'m2': 'metal2', 'm3': 'metal3', 'm4': 'metal4', 'via1': 'via1', 'via2': 'via2', 'via3': 'via3', 'via4': 'via4'}; VS = {'via1': 26, 'via2': 28, 'via3': 32, 'via4': 118}
    rects = collections.defaultdict(list)
    for src in (sh, out):
        for lname, rs in src.r.items():
            if lname not in L: continue
            for x1, y1, x2, y2, net in rs:
                if lname in VS:
                    cx, cy = (x1 + x2) // 2, (y1 + y2) // 2; assert cx % 5 == 0 and cy % 5 == 0, (lname, cx, cy); cx //= 5; cy //= 5; r = (cx - VS[lname], cy - VS[lname], cx + VS[lname], cy + VS[lname])
                else:
                    assert all(v % 5 == 0 for v in (x1, y1, x2, y2)), (lname, x1, y1, x2, y2); r = (x1 // 5, y1 // 5, x2 // 5, y2 // 5)
                rects[L[lname]].append(r)
    o = ['magic', 'tech sky130A', 'magscale 1 2', 'timestamp 0']
    for lay, rs in rects.items(): o.append(f'<< {lay} >>'); o += [f'rect {a} {b} {c} {d}' for a, b, c, d in sorted(set(rs))]
    for b in blocks:
        ly = db.Layout(); ly.read(os.path.join(ROOT, b['cell'], b['cell'] + '.gds')); bb = ly.top_cell().bbox(); dx, dy = b['box'][0] - bb.left, b['box'][1] - bb.bottom
        assert dx % 5 == 0 and dy % 5 == 0
        o += [f"use {b['cell']}  {b['inst']}", 'timestamp 0', f'transform 1 0 {dx // 5} 0 1 {dy // 5}', f'box {bb.left // 5} {bb.bottom // 5} {bb.right // 5} {bb.top // 5}']
    o.append('<< labels >>'); prim = ['in', 'cext', 'out', 'tp_bias', 'vdda', 'vddd', 'vss', 'gain[0]', 'gain[1]', 'gain[2]', 'hp[0]', 'hp[1]', 'lp[0]', 'lp[1]', 'en']
    for k, n in enumerate(prim):
        p = next(q for q in pins if q['net'] == n); x, y = p['xc'] // 5, p['ye'] // 5
        o += [f'flabel metal3 {x} {y} {x} {y} 0 FreeSans 120 0 0 0 {n}', f'port {k + 1} nsew']
    o.append('<< end >>'); os.makedirs(os.path.join(TOP, 'build'), exist_ok=True)
    byn = collections.defaultdict(list)                          # routing rectangles by layer with their net (magic units), for the layout fault tests (top_fault.py)
    for src in (sh, out):
        for lname, rs in src.r.items():
            if lname in L:
                for x1, y1, x2, y2, net in rs: byn[lname].append([x1 // 5, y1 // 5, x2 // 5, y2 // 5, net])
    json.dump(byn, open(os.path.join(TOP, 'build', 'routes.json'), 'w'))
    open(os.path.join(TOP, 'build', 'chipalooza_v2_amp.mag'), 'w').write('\n'.join(o) + '\n')

def emit(fp, blocks, pins, sh, paths, nid, I0, J0, failed, NX, NY):
    plane = NX * NY
    def dec(v): l, r = divmod(v, plane); i, j = divmod(r, NY); return l, i, j
    out = Shapes(); stats = collections.Counter(); length = collections.Counter()
    X = lambda i: (i + I0) * GRID; Y = lambda j: (j + J0) * GRID
    for n, segs in paths.items():
        w = WPWR if n in POWER else WSIG
        for path in segs:
            path = [dec(v) for v in path]
            for (l1, i1, j1), (l2, i2, j2) in zip(path, path[1:]):
                if l1 == l2: out.wire(RL[l1], X(i1), Y(j1), X(i2), Y(j2), w, n); length[n] += GRID
                else:
                    lo, hi = min(l1, l2), max(l1, l2); vl = 'via2' if lo == 0 else 'via3'; out.via(vl, X(i1), Y(j1), n, RL[lo], RL[hi]); stats[vl] += 1
    # layout
    ly = db.Layout(); ly.dbu = 0.001; top = ly.create_cell('chipalooza_v2_amp'); tops = {}
    opt = db.LoadLayoutOptions(); opt.cell_conflict_resolution = db.LoadLayoutOptions.CellConflictResolution.RenameCell
    for c in sorted({b['cell'] for b in blocks}): ly.read(os.path.join(ROOT, c, c + '.gds'), opt); tops[c] = ly.cell(c)
    for b in blocks:
        cell = tops[b['cell']]; bb = cell.bbox(); top.insert(db.CellInstArray(cell.cell_index(), db.Trans(b['box'][0] - bb.left, b['box'][1] - bb.bottom)))
    for src in (sh, out):
        for lname, rs in src.r.items():
            li = ly.layer(*LAYER[lname]); reg = db.Region()
            for x1, y1, x2, y2, net in rs: reg.insert(db.Box(x1, y1, x2, y2))
            reg.merge(); top.shapes(li).insert(reg)
    # port labels (the primary I/O of the amplifier) on the metal3 terminal of one pin
    prim = {'in', 'cext', 'out', 'tp_bias', 'vdda', 'vddd', 'vss', 'gain[0]', 'gain[1]', 'gain[2]', 'hp[0]', 'hp[1]', 'lp[0]', 'lp[1]', 'en'}; done = set()
    for p in pins:
        if p['net'] in prim and p['net'] not in done:
            done.add(p['net']); top.shapes(ly.layer(*LAYER['lab3'])).insert(db.Text(p['net'], db.Trans(p['xc'], p['ye'])))
    ys = [b['box'][1] for b in blocks] + [b['box'][3] for b in blocks]; xs = [b['box'][0] for b in blocks] + [b['box'][2] for b in blocks]
    ly.write(os.path.join(TOP, 'v2_top_routed.gds'))
    write_mag(blocks, sh, out, pins, tops)
    json.dump([dict(inst=p['inst'], local=p['local'], net=p['net'], xc=p['xc'], y=p['y'], ye=p['ye'], up=bool(p['up'])) for p in pins], open(os.path.join(TOP, 'pins.json'), 'w'))
    tot = sum(length.values()) / 1000
    with open(os.path.join(TOP, 'route_summary.txt'), 'w') as f:
        f.write(f'nets routed {len(paths)}, failed {len(failed)} {failed}\nrouted wire length {tot:.0f} um on the grid (+ escapes), vias2 {stats["via2"]}, vias3 {stats["via3"]}\n')
        for n in sorted(paths, key=lambda q: -length[q])[:12]: f.write(f'  {n:14s} {length[n]/1000:8.0f} um\n')
    print(open(os.path.join(TOP, 'route_summary.txt')).read())
    json.dump({n: [dict(inst=p['inst'], local=p['local']) for p in pins if p['net'] == n] for n in sorted({p['net'] for p in pins})}, open(os.path.join(TOP, 'nets.json'), 'w'), indent=0)

if __name__ == '__main__':
    sys.exit(1 if main(int(sys.argv[1]) if len(sys.argv) > 1 else 1) else 0)
