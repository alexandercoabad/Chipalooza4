"""Check the generated xschem files of the v2 amplifier against the simulation netlist (does not run xschem, ngspice or the PDK).

1. Re-reads every .sch and .sym in this directory: every device / instance pin must sit on a wire (nets are the connected wires, named by lab_pin / port labels; wires meet at end points only); the ports of a .sch must equal the
   pins of its .sym (names and order).
2. Flattens the hierarchy from chipalooza_v2_amp.sch and compares it with the flat netlist that v2/sim/ctlint.py simulates (v2.netlist +
   switched Cc/Cf banks + ctl.control_block, sources and load removed).  The comparison is a graph comparison (colour refinement over the
   device/net incidence graph, drain/source and resistor ends treated as interchangeable), so it does not depend on net or instance names.
3. Fault injection: eight deliberately wrong versions of the flat schematic netlist must all be rejected.
usage: python3 check_v2_xschem.py [SIM_DIR] [SCHEMATIC_DIR]     (defaults ../v2/sim, ../schematic/xschem)"""
import os, re, sys, ast, random, collections
HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, '..', 'v2', 'sim')
SCH = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(HERE, '..', 'schematic', 'xschem')
sys.path.insert(0, SIM)
import v2, ctl
TOP = 'chipalooza_v2_amp'
RAILS = {'vss': '0', 'vdda': 'vdda', 'vddd': 'vddd'}
ALIAS = {'cext': 'a', 'tp_bias': 'g', 'gain[0]': 'gn0', 'gain[1]': 'gn1', 'gain[2]': 'gn2', 'hp[0]': 'hp0', 'hp[1]': 'hp1', 'lp[0]': 'lp0', 'lp[1]': 'lp1', 'en': 'en_in',
         'in': 'in', 'out': 'out'}
FETS = ('nfet_g5v0d10v5', 'pfet_g5v0d10v5', 'nfet_01v8', 'pfet_01v8')
fails = []
def bad(msg): fails.append(msg); print('FAIL', msg)

# ---------------- reader ----------------
def read_sym(fn):
    pins = []
    for m in re.finditer(r'^B 5 (\S+) (\S+) (\S+) (\S+) \{name=(\S+) dir=inout\}', open(fn).read(), re.M):
        x1, y1, x2, y2 = map(float, m.groups()[:4]); pins.append((m[5], ((x1 + x2) / 2, (y1 + y2) / 2)))
    return pins
def read_sch(fn):
    """wires (N lines) are joined where their end points coincide; a net takes the name of the lab_pin / port symbol / wire label that sits on it
    (two nets with the same name are one net, as in xschem); a net without any name gets a private one.  Connections are made at end points only:
    a pin or a wire end that touches the inside of another wire is reported, because that is not guaranteed to connect."""
    txt = open(fn).read(); wires = []; labels = []; comps = []; ports = []
    for m in re.finditer(r'^N (\S+) (\S+) (\S+) (\S+) \{(.*?)\}$', txt, re.M):
        p1 = (float(m[1]), float(m[2])); p2 = (float(m[3]), float(m[4])); wires.append((p1, p2)); lb = re.search(r'lab=(\S+)', m[5])
        if lb: labels.append((p1, lb[1]))
    for m in re.finditer(r'^C \{(\S+)\} (\S+) (\S+) (\d) (\d) \{(.*?)\}$', txt, re.M | re.S):
        sym, x, y, props = m[1], float(m[2]), float(m[3]), m[6]
        if 'lab_pin' in sym: labels.append(((x, y), re.search(r'lab=(\S+)', props)[1])); continue
        if re.search(r'/(ipin|opin|iopin)\.sym$', sym) or sym in ('ipin.sym', 'opin.sym', 'iopin.sym'):
            lab = re.search(r'lab=(\S+)', props)[1]; ports.append(lab); labels.append(((x, y), lab)); continue
        comps.append((sym, x, y, props))
    par = {}
    def find(a):
        par.setdefault(a, a)
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for p1, p2 in wires: par[find(p1)] = find(p2)
    for pt, _ in labels: find(pt)
    names = {}
    for pt, lb in labels: names.setdefault(find(pt), set()).add(lb)
    for r, ns in names.items():
        if len(ns) > 1: bad(f'{os.path.basename(fn)}: wire net carries several names {sorted(ns)}')
    ends = {q for w in wires for q in w}
    def inside(pt, w):
        (x1, y1), (x2, y2) = w
        if pt in w: return False
        if x1 == x2 == pt[0]: return min(y1, y2) < pt[1] < max(y1, y2)
        if y1 == y2 == pt[1]: return min(x1, x2) < pt[0] < max(x1, x2)
        return False
    for w in wires:
        if (w[0][0] != w[1][0]) and (w[0][1] != w[1][1]): bad(f'{os.path.basename(fn)}: diagonal wire {w}')
        for q in ends | {pt for pt, _ in labels}:
            if inside(q, w): bad(f'{os.path.basename(fn)}: point {q} touches the inside of wire {w}')
    anon = {}
    def netof(pt):
        if pt not in par:
            if any(inside(pt, w) for w in wires): bad(f'{os.path.basename(fn)}: pin {pt} sits inside a wire, not on an end point')
            return None
        r = find(pt)
        if r in names: return sorted(names[r])[0]
        return anon.setdefault(r, '_n%d_%d' % (len(anon), sum(map(ord, os.path.basename(fn))) % 997))
    return netof, comps, ports
def pn(props, key):
    m = re.search(r'(?:^|\s)%s=(\S+)' % key, props); return m[1] if m else None

blocks = {}
for fn in sorted(os.listdir(SCH)):
    if fn.endswith('.sch'):
        name = fn[:-4]; w, c, p = read_sch(os.path.join(SCH, fn)); sp = [q for q, _ in read_sym(os.path.join(SCH, name + '.sym'))]
        if p != sp: bad(f'{name}: ports of .sch differ from pins of .sym')
        blocks[name] = (w, c, p, dict(read_sym(os.path.join(SCH, name + '.sym'))))
print('read', len(blocks), 'schematics')

def pin_nets(netof, name, pts):
    out = []
    for p in pts:
        n = netof(p)
        if n is None: bad(f'{name}: pin at {p} is not on a wire'); out.append('?')
        else: out.append(n)
    return out
def device_of(wires, name, sym, x, y, props):
    kind = os.path.basename(sym)[:-4]
    if kind in FETS:
        D, S = ((20, -30), (20, 30)) if kind.startswith('nfet') else ((20, 30), (20, -30))
        d, g, s, b = pin_nets(wires, name, [(x + D[0], y + D[1]), (x - 20, y), (x + S[0], y + S[1]), (x + 20, y)])
        return (kind, (round(float(pn(props, 'W')), 3), round(float(pn(props, 'L')), 3), pn(props, 'nf')), [('ds', d), ('g', g), ('ds', s), ('b', b)])
    if kind.startswith('res_xhigh_po'):
        pp, mm, bb = pin_nets(wires, name, [(x, y - 30), (x, y + 30), (x - 20, y)])
        return ('res', (round(float(pn(props, 'W')), 3), round(float(pn(props, 'L')), 3)), [('pm', pp), ('pm', mm), ('b', bb)])
    if kind.startswith('cap_mim'):
        a, b = pin_nets(wires, name, [(x, y - 30), (x, y + 30)])
        return ('cap', (), [('c', a), ('c', b)])
    return None

# ---------------- flatten ----------------
def flatten(bname, netmap, prefix, devs, caps):
    wires, comps, ports, sympins = blocks[bname]
    def resolve(n): return netmap[n] if n in netmap else prefix + n
    for sym, x, y, props in comps:
        d = device_of(wires, bname, sym, x, y, props)
        if d:
            kind, par, pins = d; devs.append((kind, par, [(r, resolve(n)) for r, n in pins]))
            if kind == 'cap': caps.append((prefix + pn(props, 'name'), float(pn(props, 'W')), float(pn(props, 'L'))))
        else:
            sub = os.path.basename(sym)[:-4]
            if sub not in blocks: bad(f'{bname}: unknown symbol {sym}'); continue
            sp = blocks[sub][3]; order = [q for q, _ in read_sym(os.path.join(SCH, sub + '.sym'))]
            conn = {}
            for q in order:
                px, py = sp[q]; conn[q] = resolve(pin_nets(wires, bname, [(x + px, y + py)])[0])
            flatten(sub, conn, prefix + pn(props, 'name') + '.', devs, caps)
def top_flat():
    wires, comps, ports, sympins = blocks[TOP]
    netmap = {p: ('x:' + RAILS[p] if p in RAILS else 'x:' + ALIAS[p]) for p in ports}
    devs = []; caps = []; flatten(TOP, netmap, '', devs, caps)
    return [(k, par, [(r, n[2:] if n.startswith('x:') else 'i:' + n) for r, n in pins]) for k, par, pins in devs], caps

# ---------------- reference: flat netlist simulated by ctlint.py ----------------
src = open(os.path.join(SIM, 'ctlint.py')).read()
CC = ast.literal_eval(re.search(r'CC=(\[.*?\])', src)[1]); CF = ast.literal_eval(re.search(r'CF=(\[.*?\])', src)[1])
SWN, SWP = ast.literal_eval(re.search(r'SWN,SWP=([\d.]+,[\d.]+)', src)[1]); FWN, FWP = ast.literal_eval(re.search(r'FWN,FWP=([\d.]+,[\d.]+)', src)[1])
import json; RIN = json.load(open(os.path.join(SIM, 'rin_design.json')))
def tgs(name, a, b, en, enb, wn, wp): return ctl.mos5(name + 'n', 'n', a, en, b, '0', wn) + ctl.mos5(name + 'p', 'p', a, enb, b, 'vdda', wp)
ref = v2.netlist(RIN, 0, vdd=3.3, cc=1e-6, lp=0, en=1)
ref = re.sub(r'^(V\S*|Rload|Cload|Cc in a) .*\n', '', ref, flags=re.M)
for k, c in enumerate(CC, 1): ref += f"Ccb{k} cm{k} a {c}\n" + tgs(f"xcb{k}", 'in', f"cm{k}", f"h{k}", f"hb{k}", SWN, SWP)
for k, c in enumerate(CF, 1): ref += f"Cfb{k} g fm{k} {c}\n" + tgs(f"xfb{k}", f"fm{k}", 'out', f"l{k}", f"lb{k}", FWN, FWP)
ref += ctl.control_block()
refdevs = []
for ln in ref.strip().split('\n'):
    t = ln.split()
    if t[0].startswith('C'): refdevs.append(('cap', (), [('c', t[1]), ('c', t[2])])); continue
    k = [j for j, w in enumerate(t) if w.startswith('sky130_fd_pr__')][0]; model = t[k][14:]; nodes = t[1:k]; par = dict(w.split('=') for w in t[k + 1:])
    if model in FETS:
        d, g, s, b = nodes; refdevs.append((model, (round(float(par['w']), 3), round(float(par['l']), 3), par.get('nf', '1')), [('ds', d), ('g', g), ('ds', s), ('b', b)]))
    elif model.startswith('res_xhigh_po'):
        refdevs.append(('res', (round(float(par['w']), 3), round(float(par['l']), 3)), [('pm', nodes[0]), ('pm', nodes[1]), ('b', nodes[2])]))
    else: bad('reference: unknown model ' + model)

# ---------------- graph comparison ----------------
FIXED = {'0', 'vdda', 'vddd', 'in', 'out', 'a', 'g', 'gn0', 'gn1', 'gn2', 'hp0', 'hp1', 'lp0', 'lp1', 'en_in'}
def signature(devs, rounds=10):
    nets = {}
    for i, (k, par, pins) in enumerate(devs):
        for r, n in pins: nets.setdefault(n, []).append((r, i))
    nl = {n: (n if n in FIXED else '') for n in nets}; dl = [(k, par) for k, par, _ in devs]
    for _ in range(rounds):
        nd = [hash((dl[i], tuple(sorted(((r, str(nl[n])) for r, n in pins))))) for i, (k, par, pins) in enumerate(devs)]
        nn = {n: hash((nl[n], tuple(sorted(((r, str(dl[i])) for r, i in inc))))) for n, inc in nets.items()}
        dl = nd; nl = {n: (n if n in FIXED else nn[n]) for n in nets}
    return sorted(map(str, dl)), sorted(str(nl[n]) for n in nets if n not in FIXED), sorted(n for n in nets if n in FIXED)
flat, caps = top_flat()
print('flattened schematic: %d devices (%d FETs, %d resistors, %d capacitors); reference netlist: %d devices' % (len(flat), sum(d[0] in FETS for d in flat), sum(d[0] == 'res' for d in flat), len(caps), len(refdevs)))
sa = signature(flat); sb = signature(refdevs)
same = sa == sb
print('schematic == simulation netlist:', 'MATCH' if same else 'MISMATCH')
if not same: bad('flattened schematic differs from the simulation netlist')

# ---------------- capacitor sizes ----------------
print('\nMIM capacitors (area-only estimate 2 fF/um^2, cap_mim_m3_1; refine with cap_size.py of the dsm_adc repository):')
tot = 0
for (nm, w, l), tgt in zip(sorted(caps), sorted([*CC, *CF], key=lambda c: c)) if False else []: pass
by = {}
for nm, w, l in caps: by[nm.split('.')[-1]] = (w, l)
for nm in sorted(by): w, l = by[nm]; tot += w * l; print('  %-6s %6.2f x %6.2f um  -> %6.2f pF' % (nm, w, l, w * l * 2e-3))
print('  total MIM area estimate %.0f um^2 = %.4f mm^2 (%.1f pF)' % (tot, tot * 1e-6, tot * 2e-3))

# ---------------- fault injection on the flattened schematic ----------------
print('\nfault injection (each must be rejected):')
rnd = random.Random(1)
def clone(d): return [(k, p, list(pins)) for k, p, pins in d]
tests = []
def t_width():
    d = clone(flat); i = next(i for i, x in enumerate(d) if x[0] == 'nfet_g5v0d10v5'); k, p, pins = d[i]; d[i] = (k, (p[0] * 1.5, p[1], p[2]), pins); return d
def t_drop():
    d = clone(flat); del d[len(d) // 2]; return d
def t_swap_gate_drain():
    d = clone(flat); i = next(i for i, x in enumerate(d) if x[0] == 'pfet_g5v0d10v5'); k, p, pins = d[i]; pins[0], pins[1] = ('ds', pins[1][1]), ('g', pins[0][1]); d[i] = (k, p, pins); return d
def t_bulk():
    d = clone(flat); i = next(i for i, x in enumerate(d) if x[0] == 'nfet_01v8'); k, p, pins = d[i]; pins[3] = ('b', 'vdda'); d[i] = (k, p, pins); return d
def t_res():
    d = clone(flat); i = next(i for i, x in enumerate(d) if x[0] == 'res'); k, p, pins = d[i]; d[i] = (k, (p[0], p[1] * 1.1), pins); return d
def t_short():
    d = clone(flat); i = next(i for i, x in enumerate(d) if x[0] == 'cap'); k, p, pins = d[i]; pins[1] = ('c', pins[0][1]); d[i] = (k, p, pins); return d
def t_switch_select():
    d = clone(flat)
    for i, (k, p, pins) in enumerate(d):
        if k == 'nfet_g5v0d10v5' and any(n == 'i:s3' for r, n in pins): pins = [(r, 'i:s4' if n == 'i:s3' else n) for r, n in pins]; d[i] = (k, p, pins); break
    return d
def t_extra():
    d = clone(flat); d.append(('nfet_01v8', (1.0, 0.15, '1'), [('ds', '0'), ('g', 'gn0'), ('ds', '0'), ('b', '0')])); return d
for nm, f in [('one nfet 1.5x wider', t_width), ('one device removed', t_drop), ('pfet gate and drain swapped', t_swap_gate_drain), ('nfet_01v8 bulk to vdda', t_bulk),
              ('one resistor 10 % longer', t_res), ('one MIM shorted', t_short), ('switch select s3 -> s4 on one nfet', t_switch_select), ('extra device', t_extra)]:
    ok = signature(f(), 10) != sb
    print('  %-38s %s' % (nm, 'rejected' if ok else 'NOT DETECTED'))
    if not ok: bad('fault not detected: ' + nm)
print('\nTOTAL:', 'ALL CHECKS PASS' if not fails else f'{len(fails)} FAILURES')
sys.exit(1 if fails else 0)
