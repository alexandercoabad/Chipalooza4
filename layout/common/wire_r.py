"""Resistance of the routing per net, from the routed rectangles (layout/top/build/routes.json): every wire rectangle is a resistor along its centre line (sheet resistance x length / width),
junctions are the rectangle end points, via centres and the pin points; each via cut is one resistor.  Effective resistance between all pin pairs of a net (Laplacian pseudo-inverse).
Sheet resistance (sky130A typ.): met2 0.125, met3 0.047, met4 0.047 ohm/sq; via1 4.5, via2 3.41, via3 3.41, via4 0.38 ohm per cut (Magic sky130A.tech contact values).  Not included: the metal inside the blocks.
usage: python3 wire_r.py  -> layout/top/pex/wire_r.txt"""
import json, os, sys, collections, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.join(HERE, '..', 'top')
SH = {'m2': 0.125, 'm3': 0.047, 'm4': 0.047}; VR = {'via1': (4.5, 'm1', 'm2'), 'via2': (3.41, 'm2', 'm3'), 'via3': (3.41, 'm3', 'm4'), 'via4': (0.38, 'm4', 'm5')}; U = 0.005     # um per magic unit
R = json.load(open(os.path.join(TOP, 'build', 'routes.json'))); pins = json.load(open(os.path.join(TOP, 'pins.json')))
def nets():
    s = set()
    for v in R.values(): s |= {r[4] for r in v}
    return s
out = []; worst = []; sup = []; PR = {}
for net in sorted(nets()):
    P = [p for p in pins if p['net'] == net]
    if len(P) < 2: continue
    segs = []; pads = collections.defaultdict(list); pts = collections.defaultdict(set)         # layer -> segments / points
    for l in SH:
        for x1, y1, x2, y2, n in R.get(l, []):
            if n != net: continue
            w, h = x2 - x1, y2 - y1
            if abs(w - h) <= 2: pts[l].add(((x1 + x2) // 2, (y1 + y2) // 2)); continue                      # square pad: a node
            if w > h: segs.append((l, (x1 + h // 2, (y1 + y2) // 2), (x2 - h // 2, (y1 + y2) // 2), h * U))     # centre line between the end pads of width h
            else: segs.append((l, ((x1 + x2) // 2, y1 + w // 2), ((x1 + x2) // 2, y2 - w // 2), w * U))
    vias = []
    for v, (rv, la, lb) in VR.items():
        for x1, y1, x2, y2, n in R.get(v, []):
            if n == net: c = ((x1 + x2) // 2, (y1 + y2) // 2); vias.append((v, c)); pts[la].add(c); pts[lb].add(c)
    for l, a, b, w in segs: pts[l].add(a); pts[l].add(b)
    idx = {}; 
    def node(l, p):
        k = (l, p)
        if k not in idx: idx[k] = len(idx)
        return idx[k]
    E = []                                                                                          # (node a, node b, ohm)
    for l, a, b, w in segs:
        on = sorted([p for p in pts[l] if min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]) and (p[0] == a[0] == b[0] or p[1] == a[1] == b[1])],
                    key=lambda p: (p[0], p[1]))
        for p, q in zip(on, on[1:]):
            d = (abs(p[0] - q[0]) + abs(p[1] - q[1])) * U
            if d > 0: E.append((node(l, p), node(l, q), SH[l] * d / w))
    for v, c in vias: E.append((node(VR[v][1], c), node(VR[v][2], c), VR[v][0]))
    n = len(idx)
    if n == 0: continue
    G = np.zeros((n, n))
    for a, b, r in E:
        g = 1 / max(r, 1e-6); G[a, a] += g; G[b, b] += g; G[a, b] -= g; G[b, a] -= g
    Pi = np.linalg.pinv(G); pn = []; far = 0
    for p in P:                                                                                    # the pin is the routed node closest to the pin point (any layer: cap-array pins are on metal4)
        q = (p['xc'] // 5, p['y'] // 5); k = min(idx, key=lambda k: abs(k[1][0] - q[0]) + abs(k[1][1] - q[1])); far = max(far, abs(k[1][0] - q[0]) + abs(k[1][1] - q[1])); pn.append(idx[k])
    assert far <= 120, (net, far)
    comps = {}; 
    # connectivity check: all pins in one component?
    import scipy.sparse.csgraph as cg, scipy.sparse as sp
    nc, lab = cg.connected_components(sp.csr_matrix(np.abs(G) > 0), directed=False)
    if len({lab[i] for i in pn}) > 1: out.append(f"{net:20s} pins {len(P):2d}  NOT CONNECTED in the model (check)"); continue
    reff = max(Pi[i, i] + Pi[j, j] - 2 * Pi[i, j] for i in pn for j in pn)
    ln = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for l, a, b, w in segs) * U
    worst.append((reff, net, len(P), ln))
    PR[net] = [dict(inst=p_['inst'], local=p_['local'], R=float(Pi[pn[0], pn[0]] + Pi[pn[i], pn[i]] - 2 * Pi[pn[0], pn[i]])) for i, p_ in enumerate(P)]      # resistance from the first pin (where the port label sits) to each pin
    if net in ('vdda', 'vss'):                                                                      # supply: resistance from the port (first pin, where the top-cell label sits) to every pin
        for i, p_ in enumerate(P): sup.append((net, p_['inst'], Pi[pn[0], pn[0]] + Pi[pn[i], pn[i]] - 2 * Pi[pn[0], pn[i]]))
worst.sort(reverse=True)
out = [f"{'net':22s} pins  wire um   worst pin-to-pin R (ohm)"] + [f"{n:22s} {k:3d} {ln:8.0f}   {r:7.1f}" for r, n, k, ln in worst] + out
IDD = 0.487e-3      # steady VDD_A current (AC/transient test)
out += ['', f"supply: resistance from the port to the pins of each block, and the drop at the steady current of {IDD*1e3:.3f} mA if all of it flowed through that path (the core takes most of it):"]
for net, inst, r in sorted(sup, key=lambda t: -t[2])[:8]: out.append(f"  {net:5s} -> {inst:12s} {r:6.1f} ohm  {r*IDD*1e3:5.1f} mV")
for net, inst, r in sup:
    if inst.startswith('xcore'): out.append(f"  {net:5s} -> {inst:12s} {r:6.1f} ohm  {r*IDD*1e3:5.1f} mV   (core)")
json.dump(PR, open(os.path.join(TOP, 'pex', 'pin_r.json'), 'w'), indent=1)
open(os.path.join(TOP, 'pex', 'wire_r.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out[:3]), '\n'.join(out[-22:]))
