"""Total-size check that complements Netgen: the sky130 netgen setup merges parallel devices and adds their widths, and in practice a width fault on one of
several parallel fingers/cells was not flagged.  Devices are grouped by (model, terminal nets) and the summed size must agree between the extracted layout and the
reference netlist, to 0.5 %:  MOSFET: summed W and the set of L;  MiM capacitor: summed area W*L;  poly resistor: summed length (W is fixed by the model).
Nets that are not ports of the cell are internal and count as '#' (Magic and xschem name them differently).
usage: python3 wcheck.py <cell>_ext.spice <ref.spice> <cell>   -> exit 0 / 1"""
import re, sys, collections
def prm(ln, k):
    m = re.search(r'\b' + k + r'=([0-9.eE+-]+)', ln); return float(m.group(1)) if m else None
PORTS = set()
def key(model, nets, roles):
    f = lambda n: n if n in PORTS else '#'
    sym = frozenset(f(n) for n in nets[:roles[0]]) if roles[0] > 1 else (f(nets[0]),)    # drain/source (or the two plates / resistor ends) interchangeable
    return (model, sym) + tuple(f(n) for n in nets[roles[0]:])
def dev_of(model, ln, nets):
    """-> (group key, size, l)"""
    if 'fet' in model: return key(model, [nets[0], nets[2], nets[1], nets[3]], (2, 0)), prm(ln, 'w'), prm(ln, 'l')       # d s g b
    if 'cap_mim' in model: return key(model, nets, (2, 0)), prm(ln, 'w') * prm(ln, 'l'), None
    if 'res_' in model: return key(model, nets[:2] + [nets[2]], (2, 1)), prm(ln, 'l'), None
    raise SystemExit('unknown model ' + model)
def main(ext, ref, cell):
    PORTS.update(re.search(r'^\.subckt \S+ (.*)$', open(ref).read(), re.M).group(1).split())
    sub = {}; cur = None; top = []
    for ln in open(ext).read().replace('\n+', ' ').splitlines():
        t = ln.split()
        if not t: continue
        if t[0] == '.subckt': cur = t[1]; sub[cur] = [t[2:], []]; continue
        if t[0] == '.ends': cur = None; continue
        if cur and cur != cell and t[0].startswith('X'): sub[cur][1].append(ln)
        if cur == cell and t[0].startswith('X'): top.append(t)
    E = []
    for t in top:
        pins, devs = sub[t[-1]]; net = dict(zip(pins, t[1:-1]))
        for ln in devs:
            u = ln.split(); model = [x for x in u if x.startswith('sky130')][0]; mi = u.index(model)
            nets = [net[x] if x in net else x for x in u[1:mi]]
            if 'fet' in model: nets = [nets[2], nets[1], nets[0], nets[3]]       # extraction order is S G D B -> d g s b
            if 'res_' in model: nets = nets[:3]
            E.append(dev_of(model, ln, nets))
    R = []
    for ln in open(ref):
        t = ln.split()
        if not t or not t[0].startswith('X'): continue
        model = [x for x in t if x.startswith('sky130')][0]; mi = t.index(model)
        R.append(dev_of(model, ln, t[1:mi]))
    def groups(devs):
        G = collections.defaultdict(lambda: [0.0, set(), 0])
        for k, w, l in devs: G[k][0] += w; G[k][1].add(l); G[k][2] += 1
        return G
    GE, GR = groups(E), groups(R); bad = []
    for k in set(GE) | set(GR):
        if k not in GE or k not in GR: bad.append(('missing', k)); continue
        if abs(GE[k][0] - GR[k][0]) > 0.005 * GR[k][0] or (GE[k][1] != GR[k][1] and 'fet' in k[0]): bad.append(('size', k, GE[k][0], GR[k][0]))
    print('wcheck:', 'OK' if not bad else 'FAIL', len(GR), 'device groups', *bad[:3])
    return 0 if not bad else 1
if __name__ == '__main__': sys.exit(main(*sys.argv[1:4]))
