"""Electromigration check of the routed supply nets (VDD_A, VSS): current in every wire rectangle and every via cut against the Sky130 limits.
1. Block supply currents: ngspice operating point of the netlist with the wire resistance (top/pex/wrapped_pex_wr.spice; the series resistor of every block pin carries that block's current), several corners and gain codes, each case is checked with its own temperature (limit x 1 up to 100 C, x 0.5 above).
   The pin that sits at the port (first pin of the net, no resistor) takes the rest of the total supply current.
2. The routing (top/build/routes.json) is solved as a resistor network (as in wire_r.py) with these currents injected at the pins; current per rectangle (mA per um of width) and per via cut.
3. Limits: layout/.. tech LEF of the PDK clone (sky130_fd_pr.tlef: DC average current at Tj = 90 C: met2 2.8, met3 6.8, met4 6.8 mA/um; via1 0.29, via2 0.48, via3 0.48, via4 2.49 mA per cut); above 100 C the BAG tech file halves the limit
   (idc_em_scale), so the check is also made with the limits x 0.5 (hot corner).  Block-internal metal is not checked; the VDD_D net carries leakage only (about 0.1 nA) in the steady state.
usage: SKY130PR=<pdk clone> python3 em_check.py -> top/pex/em_check.txt"""
import json, os, re, subprocess, sys, tempfile, collections, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); TOP = os.path.join(HERE, '..', 'top'); P = os.path.join(TOP, 'pex'); U = 0.005
sys.path.insert(0, os.path.join(HERE, '..', '..', 'v2', 'sim')); import mylib
LIM = {'m2': 2.8, 'm3': 6.8, 'm4': 6.8}; VLIM = {'via1': 0.29, 'via2': 0.48, 'via3': 0.48, 'via4': 2.49}
SH = {'m2': 0.125, 'm3': 0.047, 'm4': 0.047}; VR = {'via1': (4.5, 'm1', 'm2'), 'via2': (3.41, 'm2', 'm3'), 'via3': (3.41, 'm3', 'm4'), 'via4': (0.38, 'm4', 'm5')}
CASES = [(7, 3, 'tt', 27, 3.3, 1.8), (0, 3, 'tt', 27, 3.3, 1.8), (7, 3, 'ff', -40, 3.63, 1.98), (0, 3, 'ff', -40, 3.63, 1.98), (7, 3, 'tt', 110, 3.3, 1.8), (0, 3, 'tt', 110, 3.3, 1.8), (7, 3, 'ss', 110, 2.97, 1.62), (7, 3, 'ff', 110, 3.63, 1.98)]   # each with its own temperature: limit x 1 up to 100 C, x 0.5 above
def currents(case):
    code, hp, corner, T, vdda, vddd = case; body = open(os.path.join(P, 'wrapped_pex_wr.spice')).read()
    body = re.sub(r"\b(ad|as|pd|ps|nrd|nrs)=expr\('[^']*'\)", '', body)
    ports = re.search(r'^\.subckt chipalooza_v2_amp (.*?)(?=\n[^+])', body, re.M | re.S).group(1).replace('\n+', ' ').split(); nm = lambda p: re.sub(r'\W', '_', p)
    bit = lambda v, k: vddd * ((v >> k) & 1)
    ctl = {'gain[0]': bit(code, 0), 'gain[1]': bit(code, 1), 'gain[2]': bit(code, 2), 'hp[0]': bit(hp, 0), 'hp[1]': bit(hp, 1), 'lp[0]': 0, 'lp[1]': 0, 'en': vddd}
    rs = re.findall(r'^(Rw_x\S+_(?:vdda|vss)) ', body, re.M)
    tb = f"* tb\n{mylib.lib(corner)}\n.temp {T}\n" + body + '\nXdut ' + ' '.join('0' if p == 'vss' else nm(p) for p in ports) + ' chipalooza_v2_amp\n'
    tb += f"Vdda vdda 0 {vdda}\nVddd vddd 0 {vddd}\nVin in 0 dc 0\nVmid vmid 0 {vdda/2}\nRload out vmid 100k\nCload out 0 20p\nCext in cext 1u\n"
    for p, v in ctl.items(): tb += f"V{nm(p)} {nm(p)} 0 {v}\n"
    tb += ".control\nop\nprint i(vdda)\n" + ''.join(f"print @r.xdut.{r.lower()}[i]\n" for r in rs) + ".endc\n.end\n"
    w = tempfile.mkdtemp(); open(w + '/run.cir', 'w').write(tb); open(w + '/.spiceinit', 'w').write('set ngbehavior=hsa\nset skywaterpdk\noption noinit\n')
    r = subprocess.run(['ngspice', '-b', 'run.cir'], cwd=w, capture_output=True, text=True, timeout=1800).stdout
    g = lambda k: float(re.search(re.escape(k) + r'\s*=\s*([-0-9.e+]+)', r).group(1))
    out = {'total': -g('i(vdda)')}
    for x in rs: out[x] = g('@r.xdut.' + x.lower() + '[i]')
    return out
def main():
    cases = []
    for c in CASES:
        o = currents(c); cases.append((c, o)); print(c, 'total', round(o['total'] * 1e3, 3), 'mA', flush=True)
    R = json.load(open(os.path.join(TOP, 'build', 'routes.json'))); pins = json.load(open(os.path.join(TOP, 'pins.json'))); out = []; summary = {}
    for net in ('vdda', 'vss'):
        P_ = [p for p in pins if p['net'] == net]; segs = []; pts = collections.defaultdict(set)
        for l in SH:
            for x1, y1, x2, y2, n in R.get(l, []):
                if n != net: continue
                w, h = x2 - x1, y2 - y1
                if abs(w - h) <= 2: pts[l].add(((x1 + x2) // 2, (y1 + y2) // 2)); continue
                if w > h: segs.append((l, (x1 + h // 2, (y1 + y2) // 2), (x2 - h // 2, (y1 + y2) // 2), h * U))
                else: segs.append((l, ((x1 + x2) // 2, y1 + w // 2), ((x1 + x2) // 2, y2 - w // 2), w * U))
        vias = []
        for v, (rv, la, lb) in VR.items():
            for x1, y1, x2, y2, n in R.get(v, []):
                if n == net: c = ((x1 + x2) // 2, (y1 + y2) // 2); vias.append((v, c)); pts[la].add(c); pts[lb].add(c)
        for l, a, b, w in segs: pts[l].add(a); pts[l].add(b)
        idx = {}
        def node(l, p):
            if (l, p) not in idx: idx[(l, p)] = len(idx)
            return idx[(l, p)]
        E = []
        for l, a, b, w in segs:
            on = sorted([p for p in pts[l] if min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]) and (p[0] == a[0] == b[0] or p[1] == a[1] == b[1])], key=lambda p: (p[0], p[1]))
            for p, q in zip(on, on[1:]):
                d = (abs(p[0] - q[0]) + abs(p[1] - q[1])) * U
                if d > 0: E.append((node(l, p), node(l, q), SH[l] * d / w, 'w', w, l, p))
        for v, c in vias: E.append((node(VR[v][1], c), node(VR[v][2], c), VR[v][0], 'v', v, v, c))
        n = len(idx); G = np.zeros((n, n))
        for a, b, r, *_ in E:
            g = 1 / max(r, 1e-6); G[a, a] += g; G[b, b] += g; G[a, b] -= g; G[b, a] -= g
        Pi = np.linalg.pinv(G); pn = []
        for p in P_:
            q = (p['xc'] // 5, p['y'] // 5); k = min(idx, key=lambda k: abs(k[1][0] - q[0]) + abs(k[1][1] - q[1])); pn.append(idx[k])
        port = [k for k, v in idx.items() if v == pn[0]][0][1]; sgn = -1 if net == 'vdda' else 1
        res = []                                   # (utilisation, in port stack, text, layer, case)
        for case, cur in cases:
            T = case[3]; fac = 1.0 if T <= 100 else 0.5; I = np.zeros(n); known = 0.0
            for p, i in zip(P_[1:], pn[1:]):
                c_ = abs(cur.get(f"Rw_{p['inst']}_{p['local']}", 0.0)); I[i] += sgn * c_; known += c_
            I[pn[0]] -= I.sum(); V = Pi @ I
            for a, b, r, kind, w, l, pt in E:
                i = abs(V[a] - V[b]) / max(r, 1e-6); stack = abs(pt[0] - port[0]) + abs(pt[1] - port[1]) <= 120 and kind == 'v'
                if kind == 'w': d = i * 1e3 / w; res.append((d / (LIM[l] * fac), False, f"{l} at ({pt[0]*U:.0f},{pt[1]*U:.0f}) um, w {w:.2f}: {d:.2f} mA/um (limit {LIM[l]*fac:.2f}) {case[2]} {T} C code {case[0]}", l, case))
                else: d = i * 1e3; res.append((d / (VLIM[l] * fac), stack, f"{l} cut at ({pt[0]*U:.0f},{pt[1]*U:.0f}) um: {d:.3f} mA (limit {VLIM[l]*fac:.2f} per cut) {case[2]} {T} C code {case[0]}", l, case))
        out.append(f"{net} per case: worst wire utilisation / worst via-cut utilisation / via cuts over the limit (of {sum(1 for e in E if e[3] == 'v')}) / cuts needed per junction")
        for case, cur in cases:
            rc = [t for t in res if t[4] == case]; wu = max([t[0] for t in rc if t[3] in LIM] or [0]); vu = max([t[0] for t in rc if t[3] in VLIM] or [0]); no = sum(1 for t in rc if t[3] in VLIM and t[0] > 1)
            out.append(f"   {case[2]} {case[3]} C {case[4]} V code {case[0]}: total {cur['total']*1e3:.3f} mA, limit factor {1.0 if case[3] <= 100 else 0.5}: wires {wu*100:.0f} %, via cuts {vu*100:.0f} %, {no} cuts over, {int(np.ceil(vu))} cuts needed where the whole current passes")
        res.sort(key=lambda t: -t[0])
        out.append(f"{net}: {len(E)} elements; port at ({port[0]*U:.0f},{port[1]*U:.0f}) um = first pin ({P_[0]['inst']}); currents per case: " + ', '.join(f"{c[2]} {c[3]}C {o['total']*1e3:.3f} mA" for c, o in cases[::2]))
        for l in list(LIM) + list(VLIM):
            ls = [t for t in res if t[3] == l and not t[1]]
            if ls: out.append(f"   worst {l}: {ls[0][0]*100:.0f} % of the limit   {ls[0][2]}")
        st = [t for t in res if t[1]]
        if st: out.append(f"   port stack (vias at the port pin, where the whole supply current enters in this model): {st[0][0]*100:.0f} %  {st[0][2]}")
        summary[net] = (max(t[0] for t in res if not t[1]), st[0][0] if st else 0)
    out.append('')
    for net, (a, b) in summary.items(): out.append(f"{net}: worst utilisation {a*100:.0f} % of the limit away from the port stack; port stack {b*100:.0f} %")
    open(os.path.join(P, 'em_check.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
main()
