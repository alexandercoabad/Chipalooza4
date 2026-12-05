"""Generate xschem schematics (.sch/.sym) of the Chipalooza #4 v2 inverter amplifier from the netlist generators in ../sim (v2.py, ctl.py).

Method (same as schem/gen_xschem.py of the dsm_adc repository): every device and instance pin carries a net label (lab_pin), so connectivity
is exactly the netlist; placement is a plain grid, not hand-arranged.  The blocks are built by calling the functions that the simulations use
(v2.mos, v2.res, v2.tg, ctl.inv18, ctl.nand18, ctl.shifter, ctl.mos5), so the schematic cannot drift from the simulated circuit.

usage: python3 gen_v2_xschem.py [SIM_DIR] [SCHEMATIC_DIR] [TESTBENCH_DIR]      (defaults: ../v2/sim, ../schematic/xschem, ../testbenches/xschem)
Needs numpy (imported by v2.py / ctl.py).  Does not need ngspice, xschem or the PDK."""
import os, re, sys, math, json
HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, '..', 'v2', 'sim')
OUT = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(HERE, '..', 'schematic', 'xschem')
TBOUT = os.path.abspath(sys.argv[3]) if len(sys.argv) > 3 else os.path.join(HERE, '..', 'testbenches', 'xschem')
sys.path.insert(0, SIM)
import v2, ctl                                              # noqa: E402
RIN = json.load(open(os.path.join(SIM, 'rin_design.json')))
os.makedirs(OUT, exist_ok=True); os.makedirs(TBOUT, exist_ok=True)

# ----- design data that is not in the simulation netlists -----------------------------------------------------------------------------
CC = [10e-12, 30e-12, 50e-12]            # coupling bank (HP code 1..3); matches ctlint.py
CF = [1e-12, 4e-12, 16e-12]              # feedback bank (LP code 1..3)
SWN, SWP = 32.0, 96.0                    # Cc bank switch (TG) widths, um (ctlint.py)
FWN, FWP = 2.0, 6.0                      # Cf bank switch (TG) widths, um (ctlint.py)
MIM_DENSITY = 2.0e-15                    # F/um^2, first estimate for cap_mim_m3_1 (area term only); refine with cap_size.py of the dsm_adc repo
def mim_side(C): return round(math.sqrt(C / MIM_DENSITY), 2)

HDR = 'v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {}\nV {}\nS {}\nE {}\n'
NEXPR = ('ad="expr(\'int((@nf + 1)/2) * @W / @nf * 0.29\')" pd="expr(\'2*int((@nf + 1)/2) * (@W / @nf + 0.29)\')" '
         'as="expr(\'int((@nf + 2)/2) * @W / @nf * 0.29\')" ps="expr(\'2*int((@nf + 2)/2) * (@W / @nf + 0.29)\')" '
         'nrd="expr(\'0.29 / @W \')" nrs="expr(\'0.29 / @W \')"')
FETS = ('nfet_g5v0d10v5', 'pfet_g5v0d10v5', 'nfet_01v8', 'pfet_01v8')

# ----- netlist text helpers -------------------------------------------------------------------------------------------------------------
def gnd2vss(text):
    """ground node '0' -> port name 'vss' in the node fields of device lines"""
    out = []
    for ln in text.strip('\n').split('\n'):
        t = ln.split(); k = [j for j, w in enumerate(t) if w.startswith('sky130_fd_pr__')][0]
        t[1:k] = ['vss' if n == '0' else n for n in t[1:k]]
        out.append(' '.join(t))
    return out
def mim(name, a, b, C): s = mim_side(C); return f"X{name} {a} {b} sky130_fd_pr__cap_mim_m3_1 w={s} l={s}"
def tg5(name, a, b, en, enb, wn, wp): return ctl.mos5(name + 'n', 'n', a, en, b, '0', wn) + ctl.mos5(name + 'p', 'p', a, enb, b, 'vdda', wp)

# ----- leaf cells: name -> (ports, device lines) -----------------------------------------------------------------------------------------
LEAF = {}
LEAF['v2_tg_rin'] = (['a', 'b', 'en', 'enb', 'vdda', 'vss'], gnd2vss(v2.tg('x', 'a', 'b', 'en', 'enb')))
LEAF['v2_tg_rin2x'] = (['a', 'b', 'en', 'enb', 'vdda', 'vss'], gnd2vss(v2.tg('x', 'a', 'b', 'en', 'enb', scale=2)))
LEAF['v2_tg_cc'] = (['a', 'b', 'en', 'enb', 'vdda', 'vss'], gnd2vss(tg5('x', 'a', 'b', 'en', 'enb', SWN, SWP)))
LEAF['v2_tg_cf'] = (['a', 'b', 'en', 'enb', 'vdda', 'vss'], gnd2vss(tg5('x', 'a', 'b', 'en', 'enb', FWN, FWP)))
LEAF['v2_inv18'] = (['a', 'y', 'vddd', 'vss'], gnd2vss(ctl.inv18('x', 'a', 'y')))
LEAF['v2_nand2_18'] = (['a', 'b', 'y', 'vddd', 'vss'], gnd2vss(ctl.nand18('x', ['a', 'b'], 'y')))
LEAF['v2_nand3_18'] = (['a', 'b', 'c', 'y', 'vddd', 'vss'], gnd2vss(ctl.nand18('x', ['a', 'b', 'c'], 'y')))
LEAF['v2_lvlup'] = (['inp', 'out', 'outb', 'vddd', 'vdda', 'vss'], gnd2vss(ctl.shifter('x', 'inp', 'out', 'outb')))
LEAF['v2_lvlup_en'] = (['inp', 'out', 'outb', 'vddd', 'vdda', 'vss'], gnd2vss(ctl.shifter('x', 'inp', 'out', 'outb', wbuf_n=8.0, wbuf_p=16.0)))
core = (v2.mos('hp', 'p', 'vcp', 'enb', 'vdda', 'vdda', v2.HDR_W, 0.5) + v2.mos('p', 'p', 'out', 'g', 'vcp', 'vcp', v2.WP, v2.L)
        + v2.mos('n', 'n', 'out', 'g', 'vcn', '0', v2.WN, v2.L) + v2.mos('hn', 'n', 'vcn', 'en', '0', '0', v2.FTR_W, 0.5)
        + f"Xpd out enb 0 0 sky130_fd_pr__nfet_g5v0d10v5 w=5 l=0.5 nf=1\n" + v2.res('rf', 'g', 'out', v2.RF))
LEAF['v2_core'] = (['g', 'out', 'vdda', 'vss', 'en', 'enb'], gnd2vss(core))

# ----- hierarchical cells: name -> (ports, rows)  where row = list of items; item = ('dev', line) | ('inst', iname, subckt, [nets in symbol pin order]) -----
HIER = {}
# input-resistor bank: 8 x (resistor, TG)
rows = []
for k, R in enumerate(RIN):
    rows.append([('dev', gnd2vss(v2.res(f'rin{k}', 'a', f'b{k}', R))[0]),
                 ('inst', f'xg{k}', 'v2_tg_rin' if v2.TG_SCALE[k] == 1 else 'v2_tg_rin2x', [f'b{k}', 'g', f's{k}', f'sb{k}', 'vdda', 'vss'])])
HIER['v2_rin_bank'] = (['a', 'g'] + [f's{k}' for k in range(8)] + [f'sb{k}' for k in range(8)] + ['vdda', 'vss'], rows)
# coupling bank (input-side switches, as in ctlint.py): TG between 'in' and the capacitor, capacitor to 'a'
rows = []
for k, c in enumerate(CC, 1):
    rows.append([('inst', f'xcb{k}', 'v2_tg_cc', ['in', f'cm{k}', f'h{k}', f'hb{k}', 'vdda', 'vss']), ('dev', mim(f'Ccb{k}', f'cm{k}', 'a', c))])
HIER['v2_cc_bank'] = (['in', 'a'] + [f'h{k}' for k in (1, 2, 3)] + [f'hb{k}' for k in (1, 2, 3)] + ['vdda', 'vss'], rows)
# feedback-capacitor bank across Rf
rows = []
for k, c in enumerate(CF, 1):
    rows.append([('dev', mim(f'Cfb{k}', 'g', f'fm{k}', c)), ('inst', f'xfb{k}', 'v2_tg_cf', [f'fm{k}', 'out', f'l{k}', f'lb{k}', 'vdda', 'vss'])])
HIER['v2_cf_bank'] = (['g', 'out'] + [f'l{k}' for k in (1, 2, 3)] + [f'lb{k}' for k in (1, 2, 3)] + ['vdda', 'vss'], rows)
# decoder (1.8 V): mirrors ctl.decoder()
dec = []; g = ['gn0', 'gn1', 'gn2']; gb = [f'{x}_b' for x in g]
for x, xb in zip(g, gb): dec.append(('inst', f'dg_{x}', 'v2_inv18', [x, xb, 'vddd', 'vss']))
for k in range(8):
    lits = [(g[i] if (k >> i) & 1 else gb[i]) for i in range(3)]
    dec.append(('inst', f'dns{k}', 'v2_nand3_18', lits + [f'dn_s{k}', 'vddd', 'vss']))
    dec.append(('inst', f'dis{k}', 'v2_inv18', [f'dn_s{k}', f'd_s{k}', 'vddd', 'vss']))
for nm, bits in (('h', ('hp0', 'hp1')), ('l', ('lp0', 'lp1'))):
    b = list(bits); bb = [f'{x}_b' for x in b]
    for x, xb in zip(b, bb): dec.append(('inst', f'd{nm}_{x}', 'v2_inv18', [x, xb, 'vddd', 'vss']))
    for k in (1, 2, 3):
        lits = [(b[i] if (k >> i) & 1 else bb[i]) for i in range(2)]
        dec.append(('inst', f'dn{nm}{k}', 'v2_nand2_18', lits + [f'dn_{nm}{k}', 'vddd', 'vss']))
        dec.append(('inst', f'di{nm}{k}', 'v2_inv18', [f'dn_{nm}{k}', f'd_{nm}{k}', 'vddd', 'vss']))
HIER['v2_decoder'] = (['gn0', 'gn1', 'gn2', 'hp0', 'hp1', 'lp0', 'lp1'] + [f'd_s{k}' for k in range(8)] + [f'd_h{k}' for k in (1, 2, 3)] + [f'd_l{k}' for k in (1, 2, 3)] + ['vddd', 'vss'],
                      [[i] for i in dec])
# control block = decoder + 15 level shifters (mirrors ctl.control_block())
ctlrows = [[('inst', 'xdec', 'v2_decoder', ['gn0', 'gn1', 'gn2', 'hp0', 'hp1', 'lp0', 'lp1'] + [f'd_s{k}' for k in range(8)] + [f'd_h{k}' for k in (1, 2, 3)] + [f'd_l{k}' for k in (1, 2, 3)] + ['vddd', 'vss'])]]
for k in range(8): ctlrows.append([('inst', f'xsh_s{k}', 'v2_lvlup', [f'd_s{k}', f's{k}', f'sb{k}', 'vddd', 'vdda', 'vss'])])
for k in (1, 2, 3):
    ctlrows.append([('inst', f'xsh_h{k}', 'v2_lvlup', [f'd_h{k}', f'h{k}', f'hb{k}', 'vddd', 'vdda', 'vss'])])
    ctlrows.append([('inst', f'xsh_l{k}', 'v2_lvlup', [f'd_l{k}', f'l{k}', f'lb{k}', 'vddd', 'vdda', 'vss'])])
ctlrows.append([('inst', 'xsh_en', 'v2_lvlup_en', ['en_in', 'en', 'enb', 'vddd', 'vdda', 'vss'])])
HIER['v2_ctl'] = (['gn0', 'gn1', 'gn2', 'hp0', 'hp1', 'lp0', 'lp1', 'en_in'] + [f's{k}' for k in range(8)] + [f'sb{k}' for k in range(8)]
                  + [f'h{k}' for k in (1, 2, 3)] + [f'hb{k}' for k in (1, 2, 3)] + [f'l{k}' for k in (1, 2, 3)] + [f'lb{k}' for k in (1, 2, 3)] + ['en', 'enb', 'vddd', 'vdda', 'vss'], ctlrows)
# top level.  External names follow the proposal (gain[2:0], hp[1:0], lp[1:0], en, cext, tp_bias); inside, nets keep the simulation names.
TOP = 'chipalooza_v2_amp'
TOP_PORTS = ['in', 'cext', 'out', 'tp_bias', 'vdda', 'vddd', 'vss', 'gain[0]', 'gain[1]', 'gain[2]', 'hp[0]', 'hp[1]', 'lp[0]', 'lp[1]', 'en']
TOP_DIR = {p: ('ipin' if p in ('in', 'gain[0]', 'gain[1]', 'gain[2]', 'hp[0]', 'hp[1]', 'lp[0]', 'lp[1]', 'en') else 'opin' if p in ('out', 'tp_bias') else 'iopin') for p in TOP_PORTS}
ctl_in = ['gain[0]', 'gain[1]', 'gain[2]', 'hp[0]', 'hp[1]', 'lp[0]', 'lp[1]', 'en']
top_rows = [
    [('inst', 'xcc', 'v2_cc_bank', ['in', 'cext'] + [f'h{k}' for k in (1, 2, 3)] + [f'hb{k}' for k in (1, 2, 3)] + ['vdda', 'vss'])],
    [('inst', 'xrin', 'v2_rin_bank', ['cext', 'tp_bias'] + [f's{k}' for k in range(8)] + [f'sb{k}' for k in range(8)] + ['vdda', 'vss'])],
    [('inst', 'xcore', 'v2_core', ['tp_bias', 'out', 'vdda', 'vss', 'en33', 'enb33'])],
    [('inst', 'xcf', 'v2_cf_bank', ['tp_bias', 'out'] + [f'l{k}' for k in (1, 2, 3)] + [f'lb{k}' for k in (1, 2, 3)] + ['vdda', 'vss'])],
    [('inst', 'xctl', 'v2_ctl', ctl_in + [f's{k}' for k in range(8)] + [f'sb{k}' for k in range(8)] + [f'h{k}' for k in (1, 2, 3)] + [f'hb{k}' for k in (1, 2, 3)]
                                  + [f'l{k}' for k in (1, 2, 3)] + [f'lb{k}' for k in (1, 2, 3)] + ['en33', 'enb33', 'vddd', 'vdda', 'vss'])],
]
HIER[TOP] = (TOP_PORTS, top_rows)

# ----- xschem text writers (symbol / schematic) ------------------------------------------------------------------------------------------
def sym_text(name, ports):
    L = math.ceil(len(ports) / 2); R = len(ports) - L; rows = max(L, 1)
    W = 160; top = -(rows - 1) * 10; H = (rows - 1) * 10 + 40
    pos = {}
    for i, p in enumerate(ports):
        if i < L: pos[p] = (-W - 20, top + 20 * i, 'l')
        else: pos[p] = (W + 20, top + 20 * (i - L), 'r')
    s = HDR.replace('K {}', 'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"\n}')
    s += f'L 4 {-W} {-H} {W} {-H} {{}}\nL 4 {-W} {H} {W} {H} {{}}\nL 4 {-W} {-H} {-W} {H} {{}}\nL 4 {W} {-H} {W} {H} {{}}\n'
    for p in ports:
        x, y, side = pos[p]; x0 = -W if side == 'l' else W
        s += f'L 4 {min(x, x0)} {y} {max(x, x0)} {y} {{}}\n'
    for p in ports:
        x, y, side = pos[p]; s += f'B 5 {x-2.5} {y-2.5} {x+2.5} {y+2.5} {{name={p} dir=inout}}\n'
    for p in ports:
        x, y, side = pos[p]
        s += f'T {{{p}}} {x+25 if side=="l" else x-25} {y-4} 0 {0 if side=="l" else 1} 0.2 0.2 {{}}\n'
    s += f'T {{{name}}} 0 {-H-10} 0 2 0.3 0.3 {{}}\nT {{@name}} {W} {-H-30} 0 1 0.2 0.2 {{}}\n'
    return s, pos, (W, H)
SYM = {n: sym_text(n, p[0]) for n, p in list(LEAF.items()) + list(HIER.items())}

class Sch:
    def __init__(self): self.b = []; self.n = 0
    def pin(self, x, y, side, net):
        dx = -30 if side == 'l' else 30
        self.b.append(f'N {x} {y} {x+dx} {y} {{lab={net}}}\n'); self.n += 1
        self.b.append('C {devices/lab_pin.sym} %g %g 0 %d {name=p%d sig_type=std_logic lab=%s}\n' % (x + dx, y, 0 if side == 'l' else 1, self.n, net))
    def port(self, x, y, net, d='iopin'):
        self.n += 1; self.b.append('C {devices/%s.sym} %g %g 0 0 {name=p%d lab=%s}\n' % (d, x, y, self.n, net))
    def text(self): return HDR + ''.join(self.b)

def parse_dev(ln):
    t = ln.split(); k = [j for j, w in enumerate(t) if w.startswith('sky130_fd_pr__')][0]
    return t[0], t[k][len('sky130_fd_pr__'):], t[1:k], dict(w.split('=') for w in t[k + 1:])
def place_dev(sc, ln, x, y):
    inst, model, nodes, par = parse_dev(ln)
    if model.startswith('cap_mim'):
        assert len(nodes) == 2, ln
        sc.b.append('C {sky130_fd_pr/%s.sym} %g %g 0 0 {name=%s model=%s W=%s L=%s MF=1 spiceprefix=X}\n' % (model, x, y, inst[1:], model, par['w'], par['l']))
        sc.pin(x, y - 30, 'l', nodes[0]); sc.pin(x, y + 30, 'l', nodes[1])
    elif model.startswith('res_xhigh_po'):
        assert len(nodes) == 3, ln                                        # P M B
        sc.b.append('C {sky130_fd_pr/%s.sym} %g %g 0 0 {name=%s\nW=%s\nL=%s\nmodel=%s\nspiceprefix=X\nmult=1}\n' % (model, x, y, inst[1:], par['w'], par['l'], model))
        sc.pin(x, y - 30, 'l', nodes[0]); sc.pin(x, y + 30, 'l', nodes[1]); sc.pin(x - 20, y, 'l', nodes[2])
    else:
        assert len(nodes) == 4 and model in FETS, ln
        sc.b.append('C {sky130_fd_pr/%s.sym} %g %g 0 0 {name=%s L=%s W=%s nf=%s mult=1 %s sa=0 sb=0 sd=0 model=%s spiceprefix=X}\n'
                    % (model, x, y, inst[1:], par['l'], par['w'], par.get('nf', '1'), NEXPR, model))
        D, G, S, B = nodes                                                # spice order D G S B; nfet: D top; pfet: D bottom
        top, bot = (D, S) if model.startswith('nfet') else (S, D)
        sc.pin(x + 20, y - 30, 'r', top); sc.pin(x + 20, y + 30, 'r', bot); sc.pin(x - 20, y, 'l', G); sc.pin(x + 20, y, 'r', B)
def place_inst(sc, iname, sub, nets, x, y):
    pos, (W, H) = SYM[sub][1:]
    if not iname[0] in 'xX': iname = 'x' + iname              # SPICE: a subcircuit instance name must start with x
    sc.b.append('C {%s.sym} %g %g 0 0 {name=%s}\n' % (sub, x, y, iname))
    for p, net in zip(HIER_OR_LEAF_PORTS(sub), nets):
        px, py, side = pos[p]; sc.pin(x + px, y + py, side, net)
def HIER_OR_LEAF_PORTS(sub): return (LEAF[sub] if sub in LEAF else HIER[sub])[0]
def write(fn, txt): open(os.path.join(OUT, fn), 'w').write(txt)

def leaf_sch(name, ports, lines):
    sc = Sch(); sc.b.append('T {%s - generated from the simulation netlist generators (nets connected by labels)} -300 -150 0 0 0.4 0.4 {}\n' % name)
    for i, p in enumerate(ports): sc.port(-300, i * 30, p)
    DX, DY, PER = 300, 140, 7
    for i, ln in enumerate(lines): place_dev(sc, ln, (i // PER) * DX, (i % PER) * DY)
    return sc
def hier_sch(name, ports, rows):
    sc = Sch(); sc.b.append('T {%s - generated from the simulation netlist generators (nets connected by labels)} -400 -300 0 0 0.5 0.5 {}\n' % name)
    if name == TOP:
        for i, p in enumerate(ports): sc.port(-400, i * 30, p, TOP_DIR[p])
    else:
        for i, p in enumerate(ports): sc.port(-400, i * 30, p)
    flat_insts = len(rows) > 6 and all(len(r) == 1 and r[0][0] == 'inst' for r in rows)       # decoder / control: column packing; banks: one row per branch
    y = -100; col = 0
    for r in rows:
        if flat_insts:
            it = r[0]; sub = it[2]; H = SYM[sub][2][1]
            if y + 2 * H > 1800 and y > -100: col += 1; y = -100
            cy = y + H; x = 600 + col * 1100
            place_inst(sc, it[1], sub, it[3], x, cy); y = cy + H + 120
        else:
            x = 600; rowh = 0
            for it in r:
                if it[0] == 'dev':
                    place_dev(sc, it[1], x, y + 60); x += 300; rowh = max(rowh, 140)
                else:
                    H = SYM[it[2]][2][1]; place_inst(sc, it[1], it[2], it[3], x + 200, y + H); x += 700; rowh = max(rowh, 2 * H + 40)
            y += rowh + 100
    return sc

for n, (ports, lines) in LEAF.items():
    write(n + '.sch', leaf_sch(n, ports, lines).text()); write(n + '.sym', SYM[n][0])
for n, (ports, rows) in HIER.items():
    write(n + '.sch', hier_sch(n, ports, rows).text()); write(n + '.sym', SYM[n][0])

# ----- testbench (not netlisted by the checker): AC gain of code 7, HP 3 (50 pF), LP 0, enabled, 3.3 V / 1.8 V, tt, 27 C -------------------
def tb():
    sc = Sch(); sc.b.append('T {chipalooza_v2_amp_tb_ac - AC gain, code 7, 50 pF coupling bank, enabled; same conditions as v2/sim/ctlint.py (generated, xschem not run)} -300 -400 0 0 0.5 0.5 {}\n')
    xdut, ydut = 800, 400
    pos, (W, H) = SYM[TOP][1:]
    sc.b.append('C {%s.sym} %g %g 0 0 {name=x1}\n' % (TOP, xdut, ydut))
    for p in TOP_PORTS:
        px, py, side = pos[p]; net = 'GND' if p == 'vss' else p.replace('[', '').replace(']', '')     # bit-select labels on source pins netlist as '?' in xschem
        sc.pin(xdut + px, ydut + py, side, net)
    # sources
    sv = [('Vdda', 'vdda', '3.3'), ('Vddd', 'vddd', '1.8'), ('Vin', 'in', 'dc 0 ac 1')] + \
         [(f'Vg{i}', f'gain{i}', '1.8') for i in range(3)] + [('Vhp0', 'hp0', '1.8'), ('Vhp1', 'hp1', '1.8'), ('Vlp0', 'lp0', '0'), ('Vlp1', 'lp1', '0'), ('Ven', 'en', '1.8'), ('Vmid', 'vmid', '1.65')]
    for i, (nm, net, val) in enumerate(sv):
        x = -300 + i * 160; y = 600
        sc.b.append('C {devices/vsource.sym} %g %g 0 0 {name=%s value="%s"}\n' % (x, y, nm, val))
        sc.pin(x, y - 30, 'l', net); sc.pin(x, y + 30, 'l', 'GND')
    sc.b.append('C {devices/res.sym} 1500 700 0 0 {name=Rload value=100k m=1}\n'); sc.pin(1500, 670, 'l', 'out'); sc.pin(1500, 730, 'l', 'vmid')
    sc.b.append('C {devices/capa.sym} 1700 700 0 0 {name=Cload value=20p m=1}\n'); sc.pin(1700, 670, 'l', 'out'); sc.pin(1700, 730, 'l', 'GND')
    code = ('.lib $::SKY130_MODELS/sky130.lib.spice tt\n.temp 27\n.option savecurrents\n.control\nsave all\nop\nremzerovec\nwrite chipalooza_v2_amp_tb_ac.raw\nset appendwrite\n'
            'ac dec 20 1k 1G\nremzerovec\nwrite chipalooza_v2_amp_tb_ac.raw\nmeas ac gpk MAX vdb(out)\nquit 0\n.endc\n')
    sc.b.append('C {devices/code_shown.sym} 1200 -100 0 0 {name=SPICE only_toplevel=false value="%s"}\n' % code)
    return sc.text()
open(os.path.join(TBOUT, 'chipalooza_v2_amp_tb_ac.sch'), 'w').write(tb())
print('leaf cells', len(LEAF), 'hierarchical cells', len(HIER), '->', OUT, '; testbench ->', TBOUT)
