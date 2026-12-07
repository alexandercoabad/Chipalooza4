"""Adds the routing's wire resistance to the hierarchical extracted netlist (top/pex/chipalooza_v2_amp_hier.spice: Magic extraction with C to substrate and coupling C, one .subckt per block).
Every block pin on a routed net gets a series resistor between the net node and the pin: R = effective resistance from the first pin of the net (where the port label sits) to this pin,
from top/pex/pin_r.json (wire_r.py: rectangles of the routed m2/m3/m4 + vias).  The routing capacitance stays on the net node (lumped at the port side).
A net with more than two pins is a star around its first pin: a pessimistic simplification for the pin-to-pin paths (trunk resistance counted twice); exact for two-pin nets and for port-to-pin paths.
Not included: metal inside the blocks.  usage: python3 wire_netlist.py   -> top/pex/wrapped_pex_wr.spice (with R) and wrapped_pex_r0.spice (the same netlist with all wire resistances x 0.001: the check against the flat wrapped_pex.spice; with exactly 0 ohm the ngspice operating point does not converge to the same state)"""
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(HERE, '..', 'top', 'pex'); TOP = 'chipalooza_v2_amp'
def logical(path):                                              # join '+' continuation lines
    out = []
    for l in open(path).read().splitlines():
        if l.startswith('+') and out: out[-1] += ' ' + l[1:].strip()
        else: out.append(l)
    return out
L = logical(os.path.join(P, TOP + '_hier.spice')); PR = json.load(open(os.path.join(P, 'pin_r.json')))
ports = {}                                                      # subckt name -> port list
for l in L:
    t = l.split()
    if t and t[0].lower() == '.subckt': ports[t[1]] = t[2:]
RES = {(p['inst'], p['local']): p['R'] for v in PR.values() for p in v}
def build(with_r, scale=1.0):
    out = []; nr = 0; top = False; tot = 0.0
    for l in L:
        t = l.split()
        if t and t[0].lower() == '.subckt': top = (t[1] == TOP)
        if with_r and top and t and t[0].startswith('X') and t[-1] in ports:
            inst = t[0][1:]; pl = ports[t[-1]]; args = t[1:-1]; new = []; add = []
            for a, pn in zip(args, pl):
                r = RES.get((inst, pn), 0.0)
                if r > 0.01: node = f"{a}__{inst}_{pn}"; new.append(node); add.append(f"Rw_{inst}_{pn} {a} {node} {r*scale:.6g}"); nr += 1; tot += r
                else: new.append(a)
            out.append(' '.join([t[0]] + new + [t[-1]])); out += add; continue
        out.append(l)
    return '\n'.join(out) + '\n', nr, tot
for with_r, scale, name in ((True, 1e-3, 'wrapped_pex_r0.spice'), (True, 1.0, 'wrapped_pex_wr.spice')):
    s, nr, tot = build(with_r, scale); open(os.path.join(P, name), 'w').write(s); print(name, 'wire resistors:', nr, 'sum', round(tot))
