"""Netlist testbenches/xschem/chipalooza_v2_amp_tb_ac.sch with xschem and simulate it with ngspice (needs xschem, xvfb-run, ngspice 42, numpy, and the Sky130 symbols).
usage: SKY130PR=/path/to/skywater-pdk-libs-sky130_fd_pr XSCHEM_SKY130=/path/to/xschem_sky130 python3 run_xschem_sim.py [WORKDIR]
XSCHEM_SKY130 = clone of github.com/StefanSchippers/xschem_sky130 (provides sky130_fd_pr/*.sym).  Prints peak gain and -3 dB corners of the
testbench (code 7, HP 3, LP 0); compare with results/ctl_integration.txt (tt row: peak 25.04 dB, fL 0.45 MHz, fH 1.26 MHz, coarse 20 pts/decade grid)."""
import os, re, sys, subprocess, shutil, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, '_xrun')
XS = os.environ['XSCHEM_SKY130']; sys.path.insert(0, os.path.join(HERE, '..', 'v2', 'sim')); import mylib
shutil.rmtree(W, ignore_errors=True); os.makedirs(W + '/net')
for d in ('schematic', 'testbenches'):
    for f in os.listdir(os.path.join(HERE, '..', d, 'xschem')):
        if f.endswith(('.sch', '.sym')): shutil.copy(os.path.join(HERE, '..', d, 'xschem', f), W)
open(W + '/xschemrc', 'w').write(f"set XSCHEM_LIBRARY_PATH /usr/share/xschem/xschem_library:{W}:{XS}\nset netlist_dir {W}/net\n")
open(W + '/.spiceinit', 'w').write('set ngbehavior=hsa\nset skywaterpdk\noption noinit\n')
subprocess.run(['xvfb-run', '-a', 'xschem', '--rcfile', W + '/xschemrc', '-n', '-s', '-q', '--no_x', W + '/chipalooza_v2_amp_tb_ac.sch'], cwd=W, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
t = open(W + '/net/chipalooza_v2_amp_tb_ac.spice').read()
assert '\n?' not in t, 'unresolved source in netlist'
t = re.sub(r"\b(ad|as|pd|ps|nrd|nrs)=expr\('[^']*'\)", '', t)       # xschem 3.4.4 leaves the area/perimeter expr() unevaluated; the PDK model defaults are used, as in the sim netlists
t = t.replace('.lib $::SKY130_MODELS/sky130.lib.spice tt', mylib.lib('tt'))
t = t.replace('write chipalooza_v2_amp_tb_ac.raw', '').replace('set appendwrite', '').replace('meas ac gpk MAX vdb(out)', 'wrdata ac.txt vdb(out)')
t = t.replace('op\nremzerovec\n', 'op\n').replace('remzerovec\n', '')
names = re.findall(r'^\.subckt (\S+)', t, re.M); blk = {n: m.group(0) for n, m in zip(names, re.finditer(r'^\.subckt (\S+).*?^\.ends[^\n]*\n', t, re.M | re.S))}
rest = t
for b in blk.values(): rest = rest.replace(b, '')
order = []
def visit(n):
    if n in order: return
    for k in blk:
        if k != n and re.search(r'\s' + k + r'\s', blk[n].split('\n', 1)[1]): visit(k)
    order.append(n)
for n in blk: visit(n)
open(W + '/run.cir', 'w').write('* tb\n' + ''.join(blk[n] for n in order) + rest.split('\n', 1)[1])
r = subprocess.run(['ngspice', '-b', 'run.cir'], cwd=W, capture_output=True, text=True, timeout=600)
bad = [l for l in (r.stdout + r.stderr).split('\n') if re.search(r"can't find|fatal|error", l, re.I)]
print('ngspice problems:', bad[:5] or 'none')
d = np.loadtxt(W + '/ac.txt'); f, g = d[:, 0], d[:, 1]; pk = g.max(); i = g.argmax(); lo = np.where(g[:i] < pk - 3)[0]; hi = np.where(g[i:] < pk - 3)[0]
fl = f[lo[-1] + 1] if len(lo) else float('nan'); fh = f[i + hi[0]] if len(hi) else float('nan')
print('peak gain %.2f dB at %.3g Hz; fL %.3g Hz; fH %.3g Hz' % (pk, f[i], fl, fh))
ok = not bad and abs(pk - 25.04) < 0.10 and 0.40e6 < fl < 0.50e6 and 1.3e6 < fh < 1.5e6      # tt row of results/ctl_integration.txt (grid step 12 %)
print('xschem netlist simulation:', 'PASS' if ok else 'FAIL (expected 25.04 dB, fL 0.45 MHz, fH 1.4 MHz)')
sys.exit(0 if ok else 1)
