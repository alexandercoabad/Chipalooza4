"""Monte Carlo of local device mismatch on the complete v2 amplifier (core, transmission gates, decoder and level shifters; real controls).
Every thick-oxide device gets its own random draws of the PDK mismatch parameters (toxe, vth0, voff, nfactor), using mismatch.py (same method as the dsm_adc repository).
Per sample, external-capacitor mode (1 uF), tt, 27 C, 3.3 V / 1.8 V: bias V(g), supply current, gain at 100 kHz for codes 0, 3 and 7 (code 7 also proves that the shifters
and the decoder still select the right branch).  Pass: every sample inside the spec windows (gain error -3..+2 dB, bias 0.44..0.55 VDD_A, current <= 1.2 mA).
Not covered: resistor and capacitor mismatch (the ngspice poly-resistor and MiM models carry no local mismatch), 1.8 V-device mismatch.
usage: python3 verify_mc.py [N]     (default N = 50 samples; about 6 minutes on 2 cores).  Writes ../../results/verify_mc.txt"""
import os, sys, json, time, numpy as np
N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 50
CORNER, TEMP, VA, VD = (sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else ('tt', 27, 3.3, 1.8)   # optional: N corner T VDD_A VDD_D, e.g. 50 ss 110 2.97 1.62 -> results/verify_mc_ss_110.txt
SUFFIX = '' if CORNER == 'tt' and TEMP == 27 else f'_{CORNER}_{TEMP:g}'
import mismatch
MM = mismatch.make_pr_mm(os.environ['SKY130PR'], os.environ.get('MM_PR', os.path.join(os.environ.get('SIMTMP', '/tmp'), 'pr_mm')))
os.environ['SKY130PR'] = MM                                     # mylib reads it at import: the model tree with per-instance mismatch parameters
from multiprocessing import Pool
import simlib, verify_common as vc
def job(a):
    seed, code = a
    rng = np.random.default_rng(1000 + seed)                   # the same draws for every code of one sample
    b = mismatch.inject(vc.netlist(code, 0, 0, VA, VD), rng)
    b += f".nodeset v(a)={VA / 2}\n"                          # the node between CEXT and the branches has only capacitors and leakage at DC: without this, 3 of 150 samples at ss 110 C settled on a non-physical DC point (v(a) = -3e10 V)
    b += """.control
op
print v(g) i(vdda) i(vddd)
ac lin 1 1e5 1e5
let gdb=db(v(out)/v(in))
wrdata OUT gdb
.endc
"""
    d, so = simlib.run(b, CORNER, TEMP, timeout=600); p = simlib.parse(so)
    return seed, code, float(np.atleast_2d(d)[0, 1]), p['v(g)'], -p['i(vdda)'] - p['i(vddd)']
if __name__ == '__main__':
    t0 = time.time(); codes = (0, 3, 7)
    with Pool(2) as p: R = p.map(job, [(s, k) for s in range(N) for k in codes])
    out = [f"verify_mc.py: {N} samples of per-instance mismatch (all thick-oxide devices), {CORNER} {TEMP:g} C {VA} V; external-capacitor mode; time {time.time()-t0:.0f} s"]
    ok = True
    for k in codes:
        g = np.array([r[2] for r in R if r[1] == k]); e = g - vc.GN[k]
        out.append(f"code {k}: gain {g.mean():.3f} dB, sigma {g.std():.3f} dB, min {g.min():.3f}, max {g.max():.3f}; error vs nominal {e.min():+.3f} to {e.max():+.3f} dB")
        ok &= bool(e.min() >= -3 and e.max() <= 2)
    vg = np.array([r[3] for r in R if r[1] == 0]); idd = np.array([r[4] for r in R if r[1] == 0])
    out.append(f"bias V(g): {vg.mean():.4f} V, sigma {vg.std()*1e3:.1f} mV, range {vg.min():.3f} to {vg.max():.3f} V ({vg.min()/VA:.3f} to {vg.max()/VA:.3f} of VDD_A)")
    out.append(f"supply current (VDD_A + VDD_D): {idd.mean()*1e3:.3f} mA, sigma {idd.std()*1e6:.1f} uA, max {idd.max()*1e3:.3f} mA")
    ok &= bool(vg.min() / VA >= 0.44 and vg.max() / VA <= 0.55 and idd.max() <= 1.2e-3)
    out.append('TOTAL: ' + ('PASS' if ok else 'FAIL'))
    txt = '\n'.join(out) + '\n'; open(f'../../results/verify_mc{SUFFIX}.txt', 'w').write(txt); json.dump(R, open(f'../../results/verify_mc{SUFFIX}.json', 'w')); print(txt)
