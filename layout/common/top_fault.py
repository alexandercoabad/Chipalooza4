"""Layout fault injection for the top-level LVS (the faults must make LVS fail).  usage: python3 top_fault.py <top.mag> <routes.json> <fault> <out.mag>
 open:<net>          removes one routing via (via3, else via2) of that net, which cuts a column from the rest of the net
 short:<netA>:<netB> adds a metal3 bar that joins the closest metal3 rectangles of the two nets"""
import json, sys
mag, rj, fault, out = sys.argv[1:5]; R = json.load(open(rj)); kind, *a = fault.split(':')
txt = open(mag).read()
def drop(layer_name, rect):
    global txt
    sec = txt.index(f'<< {layer_name} >>'); line = 'rect %d %d %d %d\n' % tuple(rect); i = txt.index(line, sec); txt = txt[:i] + txt[i + len(line):]
if kind == 'open':
    net = a[0]
    for vl, mn in (('via3', 'via3'), ('via2', 'via2')):
        c = [r for r in R.get(vl, []) if r[4] == net]
        if c:
            r = c[len(c) // 2]; cx, cy = (r[0] + r[2]) // 2, (r[1] + r[3]) // 2; hw = {'via3': 32, 'via2': 28}[vl]       # the Magic contact is drawn at its own size
            drop(mn, (cx - hw, cy - hw, cx + hw, cy + hw)); break
    else: raise SystemExit('no via on net ' + net)
elif kind == 'short':
    A = [r for r in R['m3'] if r[4] == a[0]]; B = [r for r in R['m3'] if r[4] == a[1]]
    best = None
    for p in A[::3]:
        for q in B[::3]:
            d = max(max(p[0], q[0]) - min(p[2], q[2]), max(p[1], q[1]) - min(p[3], q[3]), 0)
            if best is None or d < best[0]: best = (d, p, q)
    d, p, q = best; x1, y1 = min(p[0], q[0]), min(p[1], q[1]); x2, y2 = max(p[2], q[2]), max(p[3], q[3])
    txt = txt.replace('<< metal3 >>\n', '<< metal3 >>\nrect %d %d %d %d\n' % (x1, y1, x2, y2), 1)
else: raise SystemExit('unknown fault ' + fault)
open(out, 'w').write(txt)
