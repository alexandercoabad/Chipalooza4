"""Make the GDS that Magic extracts for the top-level LVS: all text labels inside the blocks are removed (their local net names, such as 'out' or 'g', would
join different nets of different blocks when Magic flattens the design); only the labels of the top cell (the amplifier's own pins) stay.
usage: python3 prep_extract.py in.gds out.gds [fault]
 fault (layout fault injection for the negative LVS tests):  open:<net>  removes one via3 of that net's routing;  short:<netA>:<netB>  adds a metal3 bar joining a column of A and one of B."""
import sys, os, json
import klayout.db as db
src, dst = sys.argv[1], sys.argv[2]; fault = sys.argv[3] if len(sys.argv) > 3 else None
ly = db.Layout(); ly.read(src); top = ly.top_cell()
for ci in range(ly.cells()):
    c = ly.cell(ci)
    if c.cell_index() == top.cell_index(): continue
    for li in ly.layer_indexes():
        for s in list(c.shapes(li).each()):
            if s.is_text(): c.shapes(li).erase(s)
if fault:
    here = os.path.dirname(os.path.abspath(src)); kind = fault.split(':')[0]
    pins = json.load(open(os.path.join(here, 'pins.json')))
    if kind == 'open':
        net = fault.split(':')[1]; xs = [p for p in pins if p['net'] == net]; p = xs[0]
        # cut the metal3 column of the first pin of the net just above its metal2 stub (a 1 um gap)
        li = ly.layer(70, 20); cut = db.Region(db.Box(p['xc'] - 400, p['y'] + 700, p['xc'] + 400, p['y'] + 1700)) if p['up'] else db.Region(db.Box(p['xc'] - 400, p['y'] - 1700, p['xc'] + 400, p['y'] - 700))
        r = db.Region(top.begin_shapes_rec(li)); r.merge(); new = r - cut; top.shapes(li).clear(); top.shapes(li).insert(new)
        # (children keep their own metal3; the cut only touches the top-level routing, which is where the column lives)
    elif kind == 'short':
        a, b = fault.split(':')[1:3]; pa = [p for p in pins if p['net'] == a][0]; pb = [p for p in pins if p['net'] == b][0]
        li = ly.layer(70, 20); xa, ya, xb, yb = pa['xc'], pa['ye'], pb['xc'], pb['ye']
        top.shapes(li).insert(db.Box(min(xa, xb) - 150, ya - 150, max(xa, xb) + 150, ya + 150)); top.shapes(li).insert(db.Box(xb - 150, min(ya, yb) - 150, xb + 150, max(ya, yb) + 150))
ly.write(dst)
