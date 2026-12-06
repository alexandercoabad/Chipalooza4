"""Write one clean, flat reference netlist per cell, layout/<cell>/<cell>_sch.spice, from the xschem-generated netlist/schematic/chipalooza_v2_amp.spice.
Hierarchy (lowercase x instances) is flattened; internal nets are prefixed with the instance path.  The xschem lines carry expr() area/perimeter parameters;
here they are dropped and only w, l, nf are kept (the LVS reference).  A MOSFET wider than MAXW is written as ceil(W/MAXW) equal parallel instances (single-finger cells).
Pseudo cells (the engine has no poly-resistor cell): v2_core_fets = v2_core without the 100 k feedback resistor Xrf; v2_rf = that resistor alone;
v2_rin_sw = v2_rin_bank without its 8 resistors (their switch-side ends b0..b7 become ports); v2_rin_res = those 8 resistors alone;
v2_lvlsh = v2_ctl without its decoder (the level shifters, 15 cells; decoder outputs d_* become ports).
usage: python3 gen_refs.py cell [cell ...]"""
import os, re, sys, math
MAXW = 8.0
MAXCAP = 899.0   # um2 per unit capacitor (pcell side limit 30 um)
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
NET = os.path.join(ROOT, '..', 'netlist', 'schematic', 'chipalooza_v2_amp.spice')
def subckts():
    txt = open(NET).read().replace('\n+', ' ')
    out = {}
    for m in re.finditer(r'^\.subckt (\S+) ?(.*?)^\.ends', txt, re.M | re.S):
        body = m.group(2).split('\n'); first = body[0].split()
        # first line of the body = rest of the .subckt line (ports); the xschem netlist puts all ports on that line
        out[m.group(1)] = (first, [l for l in body[1:] if l.strip() and not l.startswith(('*', '.'))])
    # the amplifier itself is the top level of the file (instances, no .subckt line): make it a pseudo subckt so that it can be flattened like the others
    head = txt.split('\n.subckt', 1)[0]; hd = re.search(r'\*\*\.subckt chipalooza_v2_amp (.*?)\n\*\.', head + '\n*.', re.S).group(1).replace('\n*+', ' ').split()
    out['chipalooza_v2_amp'] = (hd, [l for l in head.split('\n') if l.startswith('x')])
    return out
def flat(S, cell, nets=None, prefix=''):
    ports, lines = S[cell]; mp = dict(zip(ports, nets)) if nets else {p: p for p in ports}
    f = lambda n: mp[n] if n in mp else prefix + n
    out = []
    for ln in lines:
        t = ln.split()
        if t[0][0] == 'x':
            out += flat(S, t[-1], [f(n) for n in t[1:-1]], prefix + t[0] + '_')
        else:
            kind = 'fet' if 'fet_' in ln else 'res' if 'res_' in ln else 'cap' if 'cap_' in ln else None
            assert kind, ln
            nn = {'fet': 4, 'res': 3, 'cap': 2}[kind]
            out.append((kind, prefix + t[0], [f(n) for n in t[1:1 + nn]], t[1 + nn], ln))
    return out
def fmt(kind, name, nets, model, ln, drop=()):
    g = lambda k: re.search(r'\b' + k + r'=(\S+)', ln, re.I)
    nm = name[1:] if name[0] == 'X' else name
    if kind == 'fet':
        w = float(g('w').group(1)); l = float(g('l').group(1)); k = max(1, math.ceil(w / MAXW - 1e-9)); r = []
        for i in range(k):
            r.append(f'X{nm}{"_%d" % i if k > 1 else ""} {" ".join([nets[0], nets[1], nets[2], nets[3]])} {model} w={round(w / k, 4)} l={l} nf=1')
        return r
    if kind == 'res':
        return [f'X{nm} {nets[0]} {nets[1]} {nets[2]} {model} l={float(g("l").group(1))}']       # the model fixes W (5.73 um): extraction does not report it
    w, l = float(g("w").group(1)), float(g("l").group(1)); k = max(1, math.ceil(w * l / MAXCAP - 1e-9)); ws = math.floor(math.sqrt(w * l / k) * 100) / 100   # the Sky130 MiM pcell is limited to 30 um: a bigger capacitor is k equal parallel unit capacitors of the same total area
    return [f'X{nm}{"_%d" % i if k > 1 else ""} {nets[0]} {nets[1]} {model} w={ws if k > 1 else w} l={ws if k > 1 else l}' for i in range(k)]
def write(cell, S):
    src = {'v2_core_fets': 'v2_core', 'v2_rf': 'v2_core', 'v2_rin_sw': 'v2_rin_bank', 'v2_rin_res': 'v2_rin_bank', 'v2_lvlsh': 'v2_ctl', 'v2_cc_sw': 'v2_cc_bank', 'v2_cc_caps': 'v2_cc_bank', 'v2_cf_sw': 'v2_cf_bank', 'v2_cf_caps': 'v2_cf_bank', 'chipalooza_v2_amp': 'chipalooza_v2_amp'}.get(cell, cell)
    ports = S[src][0]; devs = flat(S, src)
    if cell == 'v2_core_fets': devs = [d for d in devs if d[0] != 'res']
    if cell == 'v2_rf': devs = [d for d in devs if d[0] == 'res']; ports = ['out', 'g', 'vss']
    if cell == 'v2_lvlsh':          # the control block without its decoder: the decoder outputs d_* become inputs
        devs = [d for d in devs if not d[1].startswith('xdec_')]
        used = {n for d in devs for n in d[2]}; ports = [p for p in ports if p in used] + sorted(n for n in used if n.startswith('d_'))
    if cell in ('v2_cc_sw', 'v2_cf_sw'):          # the bank without its capacitors: the nets that join switches and capacitors become ports
        caps = [d for d in devs if d[0] == 'cap']; devs = [d for d in devs if d[0] != 'cap']; used = {n for d in devs for n in d[2]}
        ports = [p for p in ports if p in used] + sorted(n for d in caps for n in d[2] if n in used and n not in ports)
    if cell in ('v2_cc_caps', 'v2_cf_caps'):      # the capacitors alone: top-plate nets and the common bottom plate are ports
        devs = [d for d in devs if d[0] == 'cap']; ports = sorted({d[2][0] for d in devs}) + sorted({d[2][1] for d in devs})
    if cell == 'v2_rin_sw': devs = [d for d in devs if d[0] != 'res']; ports = [p for p in ports if p != 'a'] + [f'b{i}' for i in range(8)]       # the resistors' switch-side ends become ports
    if cell == 'v2_rin_res': devs = [d for d in devs if d[0] == 'res']; ports = ['a'] + [f'b{i}' for i in range(8)] + ['vss']
    res = [f'* {cell}: flat reference netlist for LVS, generated from netlist/schematic/chipalooza_v2_amp.spice by layout/common/gen_refs.py (do not edit); wide MOSFETs are split into equal parallel instances of w <= 8 um',
           f'.subckt {cell} ' + ' '.join(ports)]
    for d in devs: res += fmt(*d)
    res.append('.ends')
    dd = os.path.join(ROOT, cell); os.makedirs(dd, exist_ok=True)
    open(os.path.join(dd, f'{cell}_sch.spice'), 'w').write('\n'.join(res) + '\n')
    return len(res) - 3
if __name__ == '__main__':
    S = subckts()
    for c in sys.argv[1:]: print(c, write(c, S), 'devices')
