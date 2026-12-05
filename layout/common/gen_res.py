"""Poly-resistor cells (v2_rf, v2_rin_res): one res_xhigh_po_5p73 pcell per resistor of <cell>_sch.spice, side by side, standing upright.
First net of a resistor = bottom end, second net = top end.  Top ends sharing a net are joined by a metal2 strap (via1 on the end pad); every end pad gets a port label.
The guard ring of every resistor is the 'vss' bulk connection: it carries a 'vss' label (nets of equal name join in the extraction); it is NOT routed to a rail here.
usage: python3 gen_res.py <cell>   (from layout/<cell>/)"""
import os, re, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import magparse as mp
cell = sys.argv[1]; D = os.path.join(os.path.dirname(HERE), cell); B = os.path.join(D, 'build'); os.makedirs(B, exist_ok=True)
text = open(os.path.join(D, f'{cell}_sch.spice')).read()
ports = re.search(r'^\.subckt \S+ (.*)$', text, re.M).group(1).split()
res = []
for ln in text.splitlines():
    t = ln.split()
    if t and t[0].startswith('X'): res.append((t[0][1:], t[1], t[2], t[3], float(re.search(r'\bl=(\S+)', ln).group(1))))
tcl = ['proc mk {tag args} {', '  cellname create top_$tag; load top_$tag; box 0 0 0 0', '  eval magic::gencell sky130::sky130_fd_pr__res_xhigh_po_5p73 inst_$tag $args', '  save top_$tag',
       '  set child [lindex [cellname list children top_$tag] 0]', '  if {$child ne ""} { load $child; save $child }', '  puts "PCELL $tag $child"', '}']
for i, r in enumerate(res): tcl.append(f'mk r{i} w 5.73 l {r[4]}')
tcl.append('quit -noprompt')
open(os.path.join(B, 'gen.tcl'), 'w').write('\n'.join(tcl) + '\n')
env = dict(os.environ); env['PDK'] = 'sky130A'
out = subprocess.run(f"cd {B} && magic -dnull -noconsole -rcfile {env['PDK_ROOT']}/sky130A/libs.tech/magic/sky130A.magicrc gen.tcl < /dev/null", shell=True, capture_output=True, text=True, env=env).stdout
pc = dict(re.findall(r'PCELL (\S+) (\S+)', out)); assert len(pc) == len(res), out[-500:]
GAP = 400; x = 0; uses = []; labs = []; rects = {'locali': [], 'viali': [], 'metal1': [], 'metal2': [], 'via1': []}; tops = {}
for i, (nm, n1, n2, bulk, l) in enumerate(res):
    d = mp.parse(os.path.join(B, pc[f'r{i}'] + '.mag'))['layers']; cp = d['checkpaint'][0]; bb = mp.bbox({k: v for k, v in d.items() if k != 'checkpaint'}); m1 = d['metal1']
    ym = max(r[3] for r in m1); yn = min(r[1] for r in m1); xo = x - bb[0]; x = xo + bb[2] + GAP; yo = -ym      # tops of all resistors aligned at y = 0: a shared top net is one straight strap
    uses.append(f"use {pc[f'r{i}']}  r_{nm}\ntimestamp 0\ntransform 1 0 {xo} 0 1 {yo}\nbox {cp[0]} {cp[1]} {cp[2]} {cp[3]}\n")
    yn += yo; ym += yo; yb = min(r[1] for r in d['locali']) + 17 + yo       # centre of the ring's bottom strip
    rects['metal1'].append((xo - 569, ym - 409, xo + 569, ym)); rects['metal1'].append((xo - 569, yn, xo + 569, yn + 409))    # parent-level copy of the end pads: Magic attaches port labels to paint of the cell that holds the label
    labs.append(('metal1', xo, yn + 204, n1)); labs.append(('metal1', xo, ym - 204, n2)); tops.setdefault(n2, []).append((xo, ym - 204))
    # guard-ring tie: locali pad on the ring's bottom edge, mcon, metal1 pad carrying the bulk label
    rects['locali'].append((xo - 29, yb - 29, xo + 29, yb + 34)); rects['viali'].append((xo - 17, yb - 17, xo + 17, yb + 17)); rects['metal1'].append((xo - 36, yb - 36, xo + 36, yb + 36)); labs.append(('metal1', xo, yb, bulk))
for net, pts in tops.items():
    if len(pts) > 1:
        for (px, py) in pts: rects['via1'].append((px - 26, py - 26, px + 26, py + 26))
        rects['metal2'].append((min(p[0] for p in pts) - 100, pts[0][1] - 100, max(p[0] for p in pts) + 100, pts[0][1] + 100))
o = ['magic', 'tech sky130A', 'magscale 1 2', 'timestamp 0'] + [u.strip() for u in uses]
for lay in ('locali', 'viali', 'metal1', 'metal2', 'via1'):
    if rects[lay]: o += [f'<< {lay} >>'] + [f'rect {a} {b} {c} {d}' for a, b, c, d in rects[lay]]
o += ['<< labels >>']
for k, (lay, px, py, net) in enumerate(labs):
    o.append(f'rlabel {lay} {px} {py} {px} {py} 0 {net}' + ('\nport %d nsew' % (ports.index(net) + 1) if net in ports else ''))
o.append('<< end >>')
open(os.path.join(B, f'{cell}.mag'), 'w').write('\n'.join(o) + '\n')
print(cell, len(res), 'resistors, width um', round(x * 0.005, 1))
