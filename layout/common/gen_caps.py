"""Chipalooza v2: 2-D MiM capacitor array generator (Top-cell step 1).  layout/<cell>/<cell>_sch.spice (only cap_mim devices) -> layout/<cell>/build/<cell>.mag
All capacitors share one bottom-plate net (the 'a' / 'g' node); the top-plate nets form groups (e.g. cm1, cm2, cm3).  One group = one or more rows of COLS capacitors.
  top plates : via4 on the centre of every metal4 top plate, one horizontal metal5 bar per row; rows of one group are tied by a vertical metal5 strap at the left edge (pin on metal5)
  bottom plate: every cap has a metal4 bar on its right edge; the bars of a row are tied by a horizontal metal4 bus under the row, the buses by a metal4 trunk at the left edge (pin on metal4)
usage: COLS=10 python3 gen_caps.py <cell>   (run from layout/<cell>; needs magic and PDK_ROOT)"""
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import autolay3 as A
cell = sys.argv[1]; D = os.path.join(os.path.dirname(HERE), cell); B = os.path.join(D, 'build'); os.makedirs(B, exist_ok=True)
COLS = int(os.environ.get('COLS', 10))
text = open(os.path.join(D, f'{cell}_sch.spice')).read()
ports = re.search(r'^\.subckt \S+ (.*)$', text, re.M).group(1).split()
caps = []
for ln in text.splitlines():
    t = ln.split()
    if not t or t[0].startswith(('*', '.')): continue
    assert 'cap_mim' in ln, ln
    w = float(re.search(r'\bw=(\S+)', ln).group(1)); caps.append(dict(name=t[0][1:], top=t[1], bot=t[2], w=w))
tops = {c['top'] for c in caps}; bots = {c['bot'] for c in caps}
assert len(tops) == 1 or len(bots) == 1, (tops, bots)         # one plate net is common to all capacitors, the other one forms the groups
groups = {}
for c in caps: groups.setdefault(c['bot'] if len(tops) == 1 and len(bots) > 1 else c['top'], []).append(c)
specs = [dict(name='c_' + c['name'], kind='c', w=c['w'], l=c['w'], nf=0, strips=[c['top'], c['bot']], gates=[], bulk=None, row='n') for c in caps]
env = dict(os.environ); env['PDK'] = 'sky130A'
magic = f"magic -dnull -noconsole -rcfile {env['PDK_ROOT']}/sky130A/libs.tech/magic/sky130A.magicrc"
cells = A.gen_cells(specs, B, magic, env); info = {k: A.pin_info_cap(B, c) for k, c in cells.items()}
key = lambda c: ('c', c['w'], c['w'], 0, 'g5v0d10v5')
GAPX, GAPY = 300, 600       # between cap metal3 outlines (1.5 um); between rows: 3 um (holds the metal4 bus)
BUS_W = 120                 # metal4 bus / trunk width 0.6 um
V4 = 118; M5W = 200          # via4 contact half size 118 units: Magic draws the contact 1.18 um square (0.8 cut + 2 x 0.19 enclosure; a 0.8 um contact is a width error and writes NO via4 cut to the GDS); metal5 bar half width 1.0 um
R = []; LAB = []; uses = ''
def rect(l, x1, y1, x2, y2): R.append((l, int(x1), int(y1), int(x2), int(y2)))
rows = []                     # (group net, [caps])
for net, cl in groups.items():
    for i in range(0, len(cl), COLS): rows.append((net, cl[i:i + COLS]))
XL = 0; y = 0; rowinfo = []   # y = bottom of the metal3 outline of the lowest row
for ri, (net, cl) in enumerate(rows):
    hmax = max(info[key(c)]['m3'][3] - info[key(c)]['m3'][1] for c in cl)
    ybus = y; ybase = y + GAPY             # bus sits in the gap below the row
    x = 0; placed = []
    for c in cl:
        i = info[key(c)]; m3 = i['m3']; h = m3[3] - m3[1]
        xo = x - m3[0]; yo = ybase + (hmax - h) // 2 - m3[1]
        uses += f"use {cells[key(c)]}  c_{c['name']}\ntimestamp 0\ntransform 1 0 {xo} 0 1 {yo}\nbox {i['cp'][0]} {i['cp'][1]} {i['cp'][2]} {i['cp'][3]}\n"
        t = i['top4']; rect('metal4', xo + t[0], yo + t[1], xo + t[2], yo + t[3])           # metal4 over the top plate (same shape as in the cc_bank row generator)
        bx = xo + i['bar'][0], xo + i['bar'][2]; rect('metal4', bx[0], ybus + (GAPY - BUS_W) // 2, bx[1], yo + i['bar'][3] - 0)   # bar of this cap, extended down to the bus
        cx, cy = xo + i['top_x'], yo + (t[1] + t[3]) // 2
        rect('via4', cx - V4, cy - V4, cx + V4, cy + V4)
        placed.append((cx, cy, bx)); x = xo + m3[2] + GAPX
    xend = x - GAPX
    rowinfo.append(dict(net=net, tn=cl[0]['top'], bn=cl[0]['bot'], cy=placed[0][1], xs=[p[0] for p in placed], busy=ybus + GAPY // 2, xr=placed[-1][2][1], xo_first=placed[0][2][0]))
    y = ybase + hmax
XT = -3 * 200 - 400                 # trunk / strap x (left of the array); trunk metal4 x XT..XT+BUS_W
for r in rowinfo:
    rect('metal4', XT, r['busy'] - BUS_W // 2, r['xr'], r['busy'] + BUS_W // 2)        # bus under the row, reaching the trunk
for bn in dict.fromkeys(r['bn'] for r in rowinfo):                                       # one metal4 trunk per bottom-plate net, spanning its rows
    rs = [r for r in rowinfo if r['bn'] == bn]; rect('metal4', XT, rs[0]['busy'] - BUS_W // 2, XT + BUS_W, rs[-1]['busy'] + BUS_W // 2)
    LAB.append(('metal4', XT + BUS_W // 2, rs[0]['busy'], bn))
XS = XT - 600                       # metal5 straps at the left edge, 3 um left of the trunk
for tn in dict.fromkeys(r['tn'] for r in rowinfo):                                       # one metal5 strap per top-plate net, spanning its rows
    rs = [r for r in rowinfo if r['tn'] == tn]
    for r in rs: rect('metal5', XS - M5W, r['cy'] - M5W, max(r['xs']) + 160, r['cy'] + M5W)
    if len(rs) > 1: rect('metal5', XS - M5W, rs[0]['cy'] - M5W, XS + M5W, rs[-1]['cy'] + M5W)
    LAB.append(('metal5', XS, rs[0]['cy'], tn))
out = ['magic', 'tech sky130A', 'magscale 1 2', 'timestamp 0']; by = {}
for l, a, b, c, d in R: by.setdefault(l, []).append((a, b, c, d))
for l, rs in by.items(): out.append(f'<< {l} >>'); out += [f'rect {a} {b} {c} {d}' for a, b, c, d in rs]
out.append('<< labels >>')
for i, (l, x, yy, t) in enumerate(LAB): out.append(f'flabel {l} {x} {yy} {x} {yy} 0 FreeSans 120 0 0 0 {t}'); out.append(f'port {i+1} nsew')
out.append('<< end >>')
head, rest = ('\n'.join(out) + '\n').split('<< labels >>', 1)
open(os.path.join(B, f'{cell}.mag'), 'w').write(head + uses + '<< labels >>' + rest)
allx = [r[1] for r in R] + [r[3] for r in R]; ally = [r[2] for r in R] + [r[4] for r in R]
print(cell, 'caps', len(caps), 'rows', len(rows), 'cols', COLS, 'size um', round((max(allx) - min(allx)) * 0.005, 1), 'x', round((max(ally) - min(ally)) * 0.005, 1))
