"""Generate xschem schematics (.sch/.sym) of the Chipalooza #4 v2 inverter amplifier from the netlist generators in ../sim (v2.py, ctl.py).

Method (same as schem/gen_xschem.py of the dsm_adc repository): the top cell, the core amplifier (v2_core), the three switch banks, the level shifters and the leaf cells (transmission gates, inverter, NANDs) are drawn with wires (signal nets, parallel unit devices, drain and gate pairs; supplies and control buses stay as labels);
the decoder and the control block carry a net label (lab_pin) on every pin, so connectivity is exactly the netlist; placement is generated, not hand-arranged.  The blocks are built by calling the functions that the simulations use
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
def sym_text(name, ports, layout=None):
    W = 160; pos = {}
    if layout:                                                   # (left pins, right pins, (anchor on the left, anchor on the right)): the anchors sit at y = 0
        left, right, (la, ra) = layout; assert sorted(left + right) == sorted(ports), name
        for i, p in enumerate(left): pos[p] = (-W - 20, 20 * (i - left.index(la)), 'l')
        for i, p in enumerate(right): pos[p] = (W + 20, 20 * (i - right.index(ra)), 'r')
        H = max(abs(v[1]) for v in pos.values()) + 40
    else:
        L = math.ceil(len(ports) / 2); R = len(ports) - L; rows = max(L, 1)
        top = -(rows - 1) * 10; H = (rows - 1) * 10 + 40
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
# signal path of the top cell drawn left to right with wires: in -> Cc bank -> cext -> Rin bank -> tp_bias -> core -> out, Cf bank across the core
LAYOUT = {'v2_cc_bank': (['h1', 'h2', 'h3', 'in', 'hb1', 'hb2', 'hb3'], ['vdda', 'a', 'vss'], ('in', 'a')),
          'v2_rin_bank': ([f's{k}' for k in range(4)] + ['a'] + [f's{k}' for k in range(4, 8)], ['vdda'] + [f'sb{k}' for k in range(4)] + ['g'] + [f'sb{k}' for k in range(4, 8)] + ['vss'], ('a', 'g')),
          'v2_core': (['vdda', 'en', 'g', 'enb'], ['out', 'vss'], ('g', 'out')),
          'v2_cf_bank': (['l1', 'l2', 'l3', 'g', 'lb1', 'lb2', 'lb3'], ['vdda', 'out', 'vss'], ('g', 'out'))}
SYM = {n: sym_text(n, p[0], LAYOUT.get(n)) for n, p in list(LEAF.items()) + list(HIER.items())}

class Sch:
    def __init__(self): self.b = []; self.n = 0
    def pin(self, x, y, side, net):
        dx = -30 if side == 'l' else 30
        self.b.append(f'N {x} {y} {x+dx} {y} {{lab={net}}}\n'); self.n += 1
        self.b.append('C {devices/lab_pin.sym} %g %g 0 %d {name=p%d sig_type=std_logic lab=%s}\n' % (x + dx, y, 0 if side == 'l' else 1, self.n, net))
    def wire(self, x1, y1, x2, y2): self.b.append(f'N {x1} {y1} {x2} {y2} {{}}\n')
    def chain(self, pts):                                        # wire through consecutive points, one segment each (so every junction is an end point)
        for a, b in zip(pts, pts[1:]): self.wire(*a, *b)
    def lpin(self, x, y, net, side):                             # net label at a wire end; side = direction the flag points
        self.n += 1; self.b.append('C {devices/lab_pin.sym} %g %g 0 %d {name=p%d sig_type=std_logic lab=%s}\n' % (x, y, 0 if side == 'l' else 1, self.n, net))
    def port(self, x, y, net, d='iopin'):
        self.n += 1; self.b.append('C {devices/%s.sym} %g %g 0 0 {name=p%d lab=%s}\n' % (d, x, y, self.n, net))
    def text(self): return HDR + ''.join(self.b)

def parse_dev(ln):
    t = ln.split(); k = [j for j, w in enumerate(t) if w.startswith('sky130_fd_pr__')][0]
    return t[0], t[k][len('sky130_fd_pr__'):], t[1:k], dict(w.split('=') for w in t[k + 1:])
def dev_comp(sc, ln, x, y):
    """the symbol only (no wires); pin points: FET D/S (x+20, y-30 / y+30), G (x-20, y), B (x+20, y); resistor P (x, y-30), M (x, y+30), B (x-20, y)"""
    place_dev(sc, ln, x, y, stubs=False)
def place_dev(sc, ln, x, y, stubs=True):
    inst, model, nodes, par = parse_dev(ln)
    if not stubs: _pin = sc.pin; sc.pin = lambda *a, **k: None
    try: _place_dev(sc, inst, model, nodes, par, x, y)
    finally:
        if not stubs: sc.pin = _pin
def _place_dev(sc, inst, model, nodes, par, x, y):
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
def place_inst(sc, iname, sub, nets, x, y, skip=()):
    pos, (W, H) = SYM[sub][1:]
    if not iname[0] in 'xX': iname = 'x' + iname              # SPICE: a subcircuit instance name must start with x
    sc.b.append('C {%s.sym} %g %g 0 0 {name=%s}\n' % (sub, x, y, iname))
    for p, net in zip(HIER_OR_LEAF_PORTS(sub), nets):
        px, py, side = pos[p]
        if p not in skip: sc.pin(x + px, y + py, side, net)
def HIER_OR_LEAF_PORTS(sub): return (LEAF[sub] if sub in LEAF else HIER[sub])[0]
def write(fn, txt): open(os.path.join(OUT, fn), 'w').write(txt)


# ----- wired schematics: the core amplifier and the top cell --------------------------------------------------------------------------------
def core_sch(ports, lines):
    """v2_core drawn with wires: four rows of parallel unit devices (header, p, n, footer), one bus per net, Rf from g to out, pull-down on out.
    Only the external nets and vcp / vcn / out / g carry labels; wires meet at end points only (the checker enforces this)."""
    sc = Sch(); sc.b.append('T {v2_core - generated from the simulation netlist generators; the parallel unit devices of each row share one bus per net} -300 -250 0 0 0.5 0.5 {}\n')
    for i, pt in enumerate(ports): sc.port(-700, i * 30, pt)
    grp = {}
    for ln in lines: grp.setdefault(ln.split()[0].rsplit('_', 1)[0] if '_' in ln.split()[0] else ln.split()[0], []).append(ln)
    PITCH, X0 = 80, 0; XL, XR, XRF, XO = -60, 700, 820, 1000
    def row(key, y, gate_dy, body):
        xs = [X0 + i * PITCH for i in range(len(grp[key]))]
        for ln, x in zip(grp[key], xs): dev_comp(sc, ln, x, y)
        typ = 'p' if 'pfet' in grp[key][0] else 'n'; top = [(x + 20, y - 30) for x in xs]; bot = [(x + 20, y + 30) for x in xs]
        gy = y + gate_dy; gate = [(x - 20, gy) for x in xs]
        for x in xs: sc.wire(x - 20, y, x - 20, gy)                                     # gate stubs
        sc.chain(top); sc.chain(bot); sc.chain(gate)
        if body == 'top':
            for x in xs: sc.wire(x + 20, y, x + 20, y - 30)
        elif body == 'bottom':
            for x in xs: sc.wire(x + 20, y, x + 20, y + 30)
        else:                                                                           # separate body bus (n row), 70 below the row
            by = y + 70; sc.chain([(x + 50, by) for x in xs])
            for x in xs: sc.wire(x + 20, y, x + 50, y); sc.wire(x + 50, y, x + 50, by)
        return xs, top, bot, gate
    # header pfet (vdda -> vcp), p (vcp -> out), n (out -> vcn), footer nfet (vcn -> vss); pfet: S on top, nfet: D on top
    xs, hp_t, hp_b, hp_g = row('Xhp', 0, 70, 'top')
    xs, p_t, p_b, p_g = row('Xp', 200, 70, 'top')
    xs, n_t, n_b, n_g = row('Xn', 400, -70, 'bus')
    xs, hn_t, hn_b, hn_g = row('Xhn', 600, 70, 'bottom')
    # links between rows at x = XL (vcp, out, vcn)
    sc.chain([(XL, 30), hp_b[0]]); sc.wire(XL, 30, XL, 170); sc.wire(XL, 170, *p_t[0]); sc.lpin(XL, 30, 'vcp', 'l')
    sc.wire(XL, 230, *p_b[0]); sc.wire(XL, 230, XL, 370); sc.wire(XL, 370, *n_t[0])
    sc.wire(XL, 430, *n_b[0]); sc.wire(XL, 430, XL, 570); sc.wire(XL, 570, *hn_t[0]); sc.lpin(XL, 430, 'vcn', 'l')
    # supplies and enables
    sc.wire(-120, -30, *hp_t[0]); sc.lpin(-120, -30, 'vdda', 'l')
    sc.wire(-120, 630, *hn_b[0]); sc.lpin(-120, 630, 'vss', 'l')
    sc.wire(*hp_g[-1], hp_g[-1][0] + 40, hp_g[-1][1]); sc.lpin(hp_g[-1][0] + 40, hp_g[-1][1], 'enb', 'r')
    sc.wire(*hn_g[-1], hn_g[-1][0] + 40, hn_g[-1][1]); sc.lpin(hn_g[-1][0] + 40, hn_g[-1][1], 'en', 'r')
    bb = [(x + 50, 470) for x in xs[:0]]
    nb = [(X0 + i * PITCH + 50, 470) for i in range(len(grp['Xn']))]
    sc.wire(*nb[-1], nb[-1][0] + 40, 470); sc.lpin(nb[-1][0] + 40, 470, 'vss', 'r')
    # gate net g: p row gate bus and n row gate bus joined at x = XR; Rf and the label hang on that link
    sc.wire(*p_g[-1], XR, p_g[-1][1]); sc.wire(*n_g[-1], XR, n_g[-1][1])
    sc.wire(XR, 270, XR, 300); sc.wire(XR, 300, XR, 330); sc.lpin(XR, 330, 'g', 'r')
    # Rf (vertical, P = g, M = out) and the out net on the right: p-row bottom bus -> XO -> down to the pull-down and Rf
    inst, model, nodes, par = parse_dev(grp['Xrf'][0]); dev_comp(sc, grp['Xrf'][0], XRF, 330)
    sc.wire(XR, 300, XRF, 300); sc.wire(XRF, 360, XO, 360); sc.wire(XRF - 20, 330, XRF - 60, 330); sc.lpin(XRF - 60, 330, 'vss', 'l')
    sc.wire(*p_b[-1], XO, 230); sc.wire(XO, 230, XO, 300); sc.wire(XO, 300, XO, 360); sc.lpin(XO, 230, 'out', 'r')
    xpd = XO + 150; dev_comp(sc, grp['Xpd'][0], xpd, 330)
    sc.wire(XO, 300, xpd + 20, 300)
    sc.wire(xpd - 20, 330, xpd - 60, 330); sc.lpin(xpd - 60, 330, 'enb', 'l')
    sc.wire(xpd + 20, 330, xpd + 20, 360); sc.wire(xpd + 20, 360, xpd + 60, 360); sc.lpin(xpd + 60, 360, 'vss', 'r')
    return sc

def top_sch(name, ports, rows):
    """top cell with the signal path drawn with wires, left to right: in -> Cc bank -> cext -> Rin bank -> tp_bias -> core -> out, Cf bank
    from tp_bias to out below the core; supplies and the control buses of the 1.8 V block stay labelled."""
    sc = Sch(); sc.b.append('T {%s - generated from the simulation netlist generators; signal path wired, supplies and control buses labelled} -500 -500 0 0 0.5 0.5 {}\n' % name)
    for i, pt in enumerate(ports): sc.port(-700, -450 + i * 30, pt, TOP_DIR[pt])
    inst = {r[0][1]: r[0] for r in rows}
    def put(iname, x, y, skip):
        it = inst[iname]; place_inst(sc, it[1], it[2], it[3], x, y, skip=skip); pos = SYM[it[2]][1]
        return {pn: (x + pos[pn][0], y + pos[pn][1]) for pn in pos}
    cc = put('xcc', 0, 0, ('in', 'a')); rin = put('xrin', 700, 0, ('a', 'g')); core = put('xcore', 1400, 0, ('g', 'out'))
    cf = put('xcf', 1400, 330, ('g', 'out')); put('xctl', 700, 800, ())
    # in
    sc.wire(-300, 0, *cc['in']); sc.lpin(-300, 0, 'in', 'l')
    # cext: Cc bank -> Rin bank, label on a stub
    jx = (cc['a'][0] + rin['a'][0]) // 2; sc.wire(*cc['a'], jx, 0); sc.wire(jx, 0, *rin['a']); sc.wire(jx, 0, jx, -40); sc.lpin(jx, -40, 'cext', 'r')
    # tp_bias: Rin bank -> core, a branch down to the Cf bank
    tx = (rin['g'][0] + core['g'][0]) // 2; sc.wire(*rin['g'], tx, 0); sc.wire(tx, 0, *core['g']); sc.wire(tx, 0, tx, -40); sc.lpin(tx, -40, 'tp_bias', 'r')
    sc.wire(tx, 0, tx, cf['g'][1]); sc.wire(tx, cf['g'][1], *cf['g'])
    # out: core -> label, branch down to the Cf bank
    ox = core['out'][0] + 170; sc.wire(*core['out'], ox, 0); sc.wire(ox, 0, ox + 100, 0); sc.lpin(ox + 100, 0, 'out', 'r')
    sc.wire(ox, 0, ox, cf['out'][1]); sc.wire(ox, cf['out'][1], *cf['out'])
    return sc

def bank_sch(name, ports, rows):
    """the three switch banks drawn with wires.  Per branch one passive and one transmission-gate cell; the signal nets (the shared buses and the
    node between passive and switch) are wires, the switch controls and the supplies are net labels.
      v2_rin_bank: bus a (right) -> Rin -> TG -> bus g (left);  v2_cc_bank: bus in (left) -> TG -> Cc -> bus a (right);
      v2_cf_bank:  bus g (right) -> Cf -> TG -> bus out (left)."""
    sc = Sch(); sc.b.append('T {%s - generated from the simulation netlist generators; signal nets wired, controls and supplies labelled} -400 -300 0 0 0.5 0.5 {}\n' % name)
    for i, p in enumerate(ports): sc.port(-700, i * 30, p)
    XR = 520
    br = [(r[0], r[1]) if r[0][0] == 'dev' else (r[1], r[0]) for r in rows]          # (device item, instance item) per branch
    def tg(it, x, y, skip):
        place_inst(sc, it[1], it[2], it[3], x, y, skip=skip); pos = SYM[it[2]][1]
        return {pn: (x + pos[pn][0], y + pos[pn][1]) for pn in pos}
    if name == 'v2_rin_bank':
        P = 200; ys = [k * P for k in range(len(br))]
        for (dv, it), y in zip(br, ys):
            dev_comp(sc, dv[1], 0, y); inst_, model, nodes, par = parse_dev(dv[1])
            sc.wire(-20, y, -60, y); sc.lpin(-60, y, nodes[2], 'l')                                  # body
            p = tg(it, 180, y + 80, ('a', 'b'))
            sc.wire(0, y + 30, *p['a']); sc.wire(*p['b'], -160, p['b'][1])
            sc.wire(0, y - 30, XR, y - 30)
        sc.chain([(XR, y - 30) for y in ys]); sc.lpin(XR, ys[0] - 30, 'a', 'r')
        sc.chain([(-160, y + 80) for y in ys]); sc.lpin(-160, ys[0] + 80, 'g', 'l')
    elif name == 'v2_cc_bank':
        P = 200; ys = [k * P for k in range(len(br))]
        for (dv, it), y in zip(br, ys):
            p = tg(it, 180, y, ('a', 'b')); dev_comp(sc, dv[1], -160, y + 60)
            sc.wire(*p['a'], -260, p['a'][1])
            sc.chain([p['b'], (-160, p['b'][1]), (-160, y + 30)])
            sc.wire(-160, y + 90, XR, y + 90)
        sc.chain([(-260, y - 20) for y in ys]); sc.lpin(-260, ys[0] - 20, 'in', 'l')
        sc.chain([(XR, y + 90) for y in ys]); sc.lpin(XR, ys[-1] + 90, 'a', 'r')
    else:                                                                                     # v2_cf_bank
        P = 240; ys = [k * P for k in range(len(br))]
        for (dv, it), y in zip(br, ys):
            p = tg(it, 180, y, ('a', 'b')); dev_comp(sc, dv[1], -120, y - 110)
            sc.chain([p['a'], (-60, y - 20), (-60, y - 80), (-120, y - 80)])
            sc.wire(*p['b'], -200, p['b'][1])
            sc.wire(-120, y - 140, XR, y - 140)
        sc.chain([(-200, y) for y in ys]); sc.lpin(-200, ys[0], 'out', 'l')
        sc.chain([(XR, y - 140) for y in ys]); sc.lpin(XR, ys[0] - 140, 'g', 'r')
    return sc

def shifter_sch(name, ports, lines):
    """level shifter drawn with wires: five columns of one pfet over one nfet (input inverter, the two latch halves, the two output buffers).
    Within a column the drain nets and the two gates of a buffer / inverter are wired, bodies are wired to their supply; nets that join columns
    (inp, x_ib, x_n, x_nb) and the supplies are labels."""
    sc = Sch(); sc.b.append('T {%s - generated from the simulation netlist generators; one column per stage, nets between columns labelled} -300 -250 0 0 0.5 0.5 {}\n' % name)
    for i, pt in enumerate(ports): sc.port(-300, i * 30, pt)
    ln = {l.split()[0]: l for l in lines}
    COLS = [('Xpxi', 'Xnxi', 'x_ib', 'inp', 'inp', 'vddd'), ('Xxmp1_0', 'Xxmn1_0', 'x_nb', 'x_n', 'inp', 'vdda'),
            ('Xxmp2_0', 'Xxmn2_0', 'x_n', 'x_nb', 'x_ib', 'vdda'), ('Xxbp1_0', 'Xxbn1_0', 'out', 'x_nb', 'x_nb', 'vdda'),
            ('Xxbp2_0', 'Xxbn2_0', 'outb', 'x_n', 'x_n', 'vdda')]
    assert len(ln) == 10 and all(c[0] in ln and c[1] in ln for c in COLS)
    for i, (pn, nn, mid, gp, gn, sup) in enumerate(COLS):
        x = i * 380
        dev_comp(sc, ln[pn], x, 0); dev_comp(sc, ln[nn], x, 200)
        pd, pg, ps, pb = parse_dev(ln[pn])[2][0], parse_dev(ln[pn])[2][1], parse_dev(ln[pn])[2][2], parse_dev(ln[pn])[2][3]
        nd, ng, nsrc, nb = parse_dev(ln[nn])[2]; assert (pd, nd) == (mid, mid) and (pg, ng) == (gp, gn), (pn, nn)
        sc.chain([(x + 20, 30), (x + 20, 100), (x + 20, 170)]); sc.wire(x + 20, 100, x + 50, 100); sc.lpin(x + 50, 100, mid, 'r')   # drains
        sc.wire(x + 20, 0, x + 20, -30); sc.wire(x + 20, -30, x + 20, -60); sc.lpin(x + 20, -60, ps, 'r')                          # p body + source
        sc.wire(x + 20, 200, x + 20, 230); sc.wire(x + 20, 230, x + 20, 260); sc.lpin(x + 20, 260, nsrc, 'r')                      # n body + source
        if gp == gn:
            sc.chain([(x - 20, 0), (x - 20, 100), (x - 20, 200)]); sc.wire(x - 20, 100, x - 50, 100); sc.lpin(x - 50, 100, gp, 'l')
        else:
            sc.wire(x - 20, 0, x - 50, 0); sc.lpin(x - 50, 0, gp, 'l'); sc.wire(x - 20, 200, x - 50, 200); sc.lpin(x - 50, 200, gn, 'l')
    return sc

def tg_sch(name, ports, lines):
    """transmission gate drawn with wires: pfet row over nfet row, parallel unit devices; a and b are joined by one link each, gates and bulks are buses."""
    sc = Sch(); sc.b.append('T {%s - generated from the simulation netlist generators; transmission gate, parallel unit devices on shared buses} -300 -200 0 0 0.5 0.5 {}\n' % name)
    for i, pt in enumerate(ports): sc.port(-700, i * 30, pt)
    pl = [l for l in lines if 'pfet' in l]; nl = [l for l in lines if 'nfet' in l]; PITCH = 200
    for l in pl: assert parse_dev(l)[2][0] == 'a' and parse_dev(l)[2][2] == 'b' and parse_dev(l)[2][1] == 'enb' and parse_dev(l)[2][3] == 'vdda'
    for l in nl: assert parse_dev(l)[2] == ['a', 'en', 'b', 'vss']
    def row(ls, y, gate, body, by, gdy):
        xs = [i * PITCH for i in range(len(ls))]
        for l, x in zip(ls, xs): dev_comp(sc, l, x, y)
        sc.chain([(x + 20, y - 30) for x in xs]); sc.chain([(x + 20, y + 30) for x in xs]); gy = y + gdy
        for x in xs: sc.wire(x - 20, y, x - 20, gy)
        sc.chain([(x - 20, gy) for x in xs]); sc.wire(xs[0] - 20, gy, xs[0] - 50, gy); sc.lpin(xs[0] - 50, gy, gate, 'l')
        sc.chain([(x + 50, by) for x in xs]); sc.wire(xs[-1] + 50, by, xs[-1] + 90, by); sc.lpin(xs[-1] + 90, by, body, 'r')
        for x in xs: sc.wire(x + 20, y, x + 50, y); sc.wire(x + 50, y, x + 50, by)
        return xs
    xp = row(pl, 0, 'enb', 'vdda', -70, 70); xn = row(nl, 200, 'en', 'vss', 300, -70)
    XL = -120; XR = max(xp[-1], xn[-1]) + 150
    sc.chain([(xp[0] + 20, 30), (XL, 30), (XL, 100), (XL, 170), (xn[0] + 20, 170)]); sc.wire(XL, 100, XL - 30, 100); sc.lpin(XL - 30, 100, 'a', 'l')
    sc.chain([(xp[-1] + 20, -30), (XR, -30), (XR, 100), (XR, 230), (xn[-1] + 20, 230)]); sc.wire(XR, 100, XR + 30, 100); sc.lpin(XR + 30, 100, 'b', 'r')
    return sc

def inv_sch(name, ports, lines):
    sc = Sch(); sc.b.append('T {%s - generated from the simulation netlist generators; inverter} -300 -200 0 0 0.5 0.5 {}\n' % name)
    for i, pt in enumerate(ports): sc.port(-700, i * 30, pt)
    ln = {l.split()[0]: l for l in lines}; pn, nn = ln['Xpx'], ln['Xnx']
    dev_comp(sc, pn, 0, 0); dev_comp(sc, nn, 0, 200)
    assert parse_dev(pn)[2] == ['y', 'a', 'vddd', 'vddd'] and parse_dev(nn)[2] == ['y', 'a', 'vss', 'vss']
    sc.chain([(20, 30), (20, 100), (20, 170)]); sc.wire(20, 100, 60, 100); sc.lpin(60, 100, 'y', 'r')
    sc.wire(20, 0, 20, -30); sc.wire(20, -30, 20, -60); sc.lpin(20, -60, 'vddd', 'r')
    sc.wire(20, 200, 20, 230); sc.wire(20, 230, 20, 260); sc.lpin(20, 260, 'vss', 'r')
    sc.chain([(-20, 0), (-20, 100), (-20, 200)]); sc.wire(-20, 100, -60, 100); sc.lpin(-60, 100, 'a', 'l')
    return sc

def nand_sch(name, ports, lines):
    """NAND: the parallel pfets side by side (sources and drains on buses), the series nfets stacked in the first column."""
    sc = Sch(); sc.b.append('T {%s - generated from the simulation netlist generators; NAND, nfets in series} -300 -200 0 0 0.5 0.5 {}\n' % name)
    for i, pt in enumerate(ports): sc.port(-700, i * 30, pt)
    ln = {l.split()[0]: l for l in lines}; N = len([k for k in ln if k.startswith('Xpx_')]); PX = 250
    gate = []
    for i in range(N):
        pd, pg, ps, pb = parse_dev(ln[f'Xpx_{i}'])[2]; nd, ng, nsrc, nb = parse_dev(ln[f'Xnx_{i}'])[2]
        assert (pd, ps, pb) == ('y', 'vddd', 'vddd') and nb == 'vss' and pg == ng; gate.append(pg)
        assert nd == ('y' if i == 0 else f'x_m{i-1}') and nsrc == ('vss' if i == N - 1 else f'x_m{i}')
        px = i * PX; ny = 200 * (i + 1)
        dev_comp(sc, ln[f'Xpx_{i}'], px, 0); dev_comp(sc, ln[f'Xnx_{i}'], 0, ny)
        sc.wire(px + 20, 0, px + 20, -30)                                              # p body to its source
        if i == 0:
            sc.chain([(-20, 0), (-20, 100), (-20, ny)]); sc.wire(-20, 100, -60, 100); sc.lpin(-60, 100, pg, 'l')
        else:
            sc.wire(px - 20, 0, px - 50, 0); sc.lpin(px - 50, 0, pg, 'l'); sc.wire(-20, ny, -60, ny); sc.lpin(-60, ny, pg, 'l')
        if i < N - 1: sc.wire(20, ny, 260, ny); sc.lpin(260, ny, 'vss', 'r')       # n body (the last one is tied to its source)
        if i < N - 1: sc.wire(20, ny + 30, 20, ny + 170)                              # series node to the next nfet
    sc.chain([(i * PX + 20, -30) for i in range(N)]); sc.wire(20, -30, 20, -60); sc.lpin(20, -60, 'vddd', 'r')
    sc.chain([(i * PX + 20, 30) for i in range(N)]); sc.chain([(20, 30), (20, 100), (20, 170)]); sc.wire(20, 100, 60, 100); sc.lpin(60, 100, 'y', 'r')
    last = 200 * N; sc.wire(20, last, 20, last + 30); sc.wire(20, last + 30, 20, last + 60); sc.lpin(20, last + 60, 'vss', 'r')
    return sc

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
    write(n + '.sch', (core_sch(ports, lines) if n == 'v2_core' else shifter_sch(n, ports, lines) if n.startswith('v2_lvlup') else tg_sch(n, ports, lines) if n.startswith('v2_tg') else inv_sch(n, ports, lines) if n == 'v2_inv18' else nand_sch(n, ports, lines) if n.startswith('v2_nand') else leaf_sch(n, ports, lines)).text()); write(n + '.sym', SYM[n][0])
for n, (ports, rows) in HIER.items():
    write(n + '.sch', (top_sch(n, ports, rows) if n == TOP else bank_sch(n, ports, rows) if n in ('v2_rin_bank', 'v2_cc_bank', 'v2_cf_bank') else hier_sch(n, ports, rows)).text()); write(n + '.sym', SYM[n][0])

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
