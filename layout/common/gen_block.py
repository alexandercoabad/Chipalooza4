"""Generic leaf-cell layout generator: layout/<cell>/<cell>_sch.spice -> layout/<cell>/build/<cell>.mag, with the dsm_adc row/channel engine (autolay3.py).
NMOS in the bottom row, PMOS in the top row; one single-finger cell per instance of the reference netlist (gen_refs.py has already split wide devices into parallel instances).
usage: python3 gen_block.py <cell>    (run from layout/<cell>; needs magic and PDK_ROOT)"""
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import autolay3 as A
cell = sys.argv[1]; D = os.path.join(os.path.dirname(HERE), cell); B = os.path.join(D, 'build'); os.makedirs(B, exist_ok=True)
text = open(os.path.join(D, f'{cell}_sch.spice')).read()
ports = re.search(r'^\.subckt \S+ (.*)$', text, re.M).group(1).split()
specs = []
for ln in text.splitlines():
    t = ln.split()
    if not t or t[0].startswith(('*', '.')): continue
    g = lambda k: re.search(r'\b' + k + r'=(\S+)', ln).group(1)
    d, gt, s, b, model = t[1:6]; w = float(g('w')); l = float(g('l'))
    kind = 'n' if 'nfet' in model else 'p'; dev = model.split(kind + 'fet_')[1]
    specs.append(dict(name=f'{kind}_{t[0][1:]}', kind=kind, w=w, l=l, nf=1, dev=dev, strips=[d, s], gates=[gt], bulk=b))
env = dict(os.environ); env['PDK'] = 'sky130A'
magic = f"magic -dnull -noconsole -rcfile {env['PDK_ROOT']}/sky130A/libs.tech/magic/sky130A.magicrc"
plan = A.Plan(specs, B, magic, env)
on = [s['name'] for s in specs if s['kind'] == 'n']; op = [s['name'] for s in specs if s['kind'] == 'p']
vdd = [p for p in ports if p.startswith('vdd')]; power = tuple(vdd + ['vss'])
c, on, op = A.anneal(plan, on, op, 300, 760, iters=4000, power=power)
SEED = int(os.environ.get('SEED', 1)); ITERS = int(os.environ.get('ITERS', 4000))
res, nb = A.optimise(plan, on, op, 300, 760, tuple(ports), seed=SEED, iters=ITERS)
print(cell, 'seed', SEED, 'conflicts', nb, 'tracks', len(res['ytr']), 'width um', res['width'] * 0.005)
for bad in A.check(res): print('CONFLICT', bad)
A.write_mag(res, os.path.join(B, f'{cell}.mag'))
