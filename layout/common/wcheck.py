"""Total-width check that complements Netgen: the sky130 netgen setup merges parallel devices and adds their widths, and in practice a width fault on one of
several parallel fingers/cells was not flagged.  Here devices are grouped by (model, {drain,source}, gate, bulk) and the summed W (and the L values) must agree
between the extracted layout and the reference netlist, to 0.5 %.  usage: python3 wcheck.py <cell>_ext.spice <ref.spice> <cell>   -> exit 0 / 1"""
import re, sys, collections
def prm(ln, k):
    m = re.search(r'\b' + k + r'=([0-9.eE+-]+)', ln); return float(m.group(1)) if m else None
def norm(model, d, g, s, b, w, l): return ((model, frozenset((d, s)), g, b), w, l)
def groups(devs):
    G = collections.defaultdict(lambda: [0.0, set(), 0])
    for key, w, l in devs: G[key][0] += w; G[key][1].add(l); G[key][2] += 1
    return G
def main(ext, ref, cell):
    # extracted: "X0 S G D B model" inside the cell with pin list "B D S G"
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
            u = ln.split(); E.append(norm(u[5], net[u[3]], net[u[2]], net[u[1]], net[u[4]], prm(ln, 'w'), prm(ln, 'l')))   # u = X0 S G D B model: u[1]=S u[2]=G u[3]=D u[4]=B
    R = []
    for ln in open(ref):
        t = ln.split()
        if t and t[0].startswith('X'): R.append(norm(t[5], t[1], t[2], t[3], t[4], prm(ln, 'w'), prm(ln, 'l')))
    GE, GR = groups(E), groups(R); bad = []
    for k in set(GE) | set(GR):
        if k not in GE or k not in GR: bad.append(('missing', k)); continue
        if abs(GE[k][0] - GR[k][0]) > 0.005 * GR[k][0] or GE[k][1] != GR[k][1]: bad.append(('W/L', k, GE[k][0], GR[k][0]))
    print('wcheck:', 'OK' if not bad else 'FAIL', len(GR), 'device groups, total W', sum(v[0] for v in GR.values()), 'um', *bad[:3])
    return 0 if not bad else 1
if __name__ == '__main__': sys.exit(main(*sys.argv[1:4]))
