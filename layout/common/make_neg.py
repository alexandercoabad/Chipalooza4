"""Fault-injected copies of <cell>_sch.spice (layout/<cell>/ref/neg_*.spice); every one must make LVS fail.  usage: python3 make_neg.py <cell>  (from anywhere)
 swap_gate   gate of the first device swapped with its source
 width       width of the last device +25 %
 bulk        bulk of the first device tied to the other rail
 short       drain and source of the first device shorted
 drop_dev    one device removed
 net_rename  one internal/pin connection of the second device moved to another net (first different net in the cell)"""
import os, re, sys
cell = sys.argv[1]; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', cell); os.makedirs(os.path.join(D, 'ref'), exist_ok=True)
lines = open(os.path.join(D, f'{cell}_sch.spice')).read().splitlines()
dev = [i for i, l in enumerate(lines) if l.startswith('X')]
nets = sorted({t for i in dev for t in lines[i].split()[1:5]})
def put(name, new):
    assert new != lines, name
    open(os.path.join(D, 'ref', f'neg_{name}.spice'), 'w').write('\n'.join(new) + '\n')
def mod(i, fn):
    t = lines[i].split(); fn(t); new = lines[:]; new[i] = ' '.join(t); return new
i0, i1 = dev[0], dev[-1]
put('swap_gate', mod(i0, lambda t: t.__setitem__(slice(2, 4), [t[3], t[2]])))
put('width', mod(i1, lambda t: [t.__setitem__(j, 'w=%g' % (float(x[2:]) * 1.25)) for j, x in enumerate(t) if x.startswith('w=')]))
rails = [n for n in nets if n.startswith('vdd') or n == 'vss']
put('bulk', mod(i0, lambda t: t.__setitem__(4, next(r for r in rails if r != t[4]))))
put('short', mod(i0, lambda t: t.__setitem__(3, t[1])))
put('drop_dev', [l for i, l in enumerate(lines) if i != i1])
sig = [n for n in nets if n not in rails]
def ren(t): t[1] = next(n for n in sig if n != t[1] and n != t[2])
put('net_rename', mod(dev[min(1, len(dev) - 1)], ren))
print(cell, 'negative netlists:', len(os.listdir(os.path.join(D, 'ref'))))
