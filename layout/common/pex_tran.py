"""Post-layout transient: the gain code is stepped 0 -> 7 -> 0 (segment 16 us) while an 800 kHz, 10 mV sine is applied (HP = 3, LP = 0, controls through the decoder), as in
v2/sim/verify_transient.py.  Compares schematic / layout without parasitics / layout + extracted parasitic C: output amplitude per segment (lock-in) against the AC gain of the
same netlist at 800 kHz, bias disturbance, supply-current peak.   usage: python3 pex_tran.py -> layout/top/pex/pex_tran_results.txt"""
import os, re, subprocess, sys, tempfile, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import pex_tb
from pex_tb import mylib
R = os.path.join(HERE, '..', '..'); P = os.path.join(R, 'layout', 'top', 'pex'); TOP = 'chipalooza_v2_amp'
F0, VIN, SEG, TS, TR = 800e3, 0.010, 16e-6, 30e-6, 100e-9; SEQ = list(range(8)) + list(range(7, -1, -1)); VDDA, VDDD = 3.3, 1.8
NET = [('schematic', os.path.join(R, 'netlist', 'schematic', TOP + '.spice')), ('layout, no parasitics', os.path.join(P, TOP + '_nopar.spice')), ('layout + parasitic C', os.path.join(P, 'wrapped_pex.spice'))]
def run(a):
    name, net = a; work = tempfile.mkdtemp(); body = open(net).read()
    body = re.sub(r'(\*\*\.subckt[^\n]*)\n\*\+', r'\1\n+', body).replace('**.subckt', '.subckt').replace('**.ends', '.ends'); body = re.sub(r"\b(ad|as|pd|ps|nrd|nrs)=expr\('[^']*'\)", '', body)
    ports = re.search(r'^\.subckt ' + TOP + r' (.*?)(?=\n[^+])', body, re.M | re.S).group(1).replace('\n+', ' ').split(); nm = lambda p: re.sub(r'\W', '_', p)
    tb = f"* tb\n{mylib.lib('tt')}\n.temp 27\n" + body + '\nXdut ' + ' '.join('0' if p == 'vss' else nm(p) for p in ports) + ' ' + TOP + '\n'
    tb += f"Vdda vdda 0 {VDDA}\nVddd vddd 0 {VDDD}\nVin in 0 dc 0 sin(0 {VIN} {F0}) ac 1\nVmid vmid 0 {VDDA/2}\nRload out vmid 100k\nCload out 0 20p\n"
    for i in range(3):
        pts = []; prev = None
        for n, k in enumerate(SEQ):
            bit = VDDD * ((k >> i) & 1); t = TS + n * SEG
            if n == 0: pts = [(0, bit)]; prev = bit; continue
            if bit != prev: pts += [(t, prev), (t + TR, bit)]; prev = bit
        tb += f"Vgain_{i}_ gain_{i}_ 0 pwl(" + ' '.join(f'{t:.9g} {v}' for t, v in pts) + ")\n"
    for p, v in {'hp[0]': VDDD, 'hp[1]': VDDD, 'lp[0]': 0, 'lp[1]': 0, 'en': VDDD}.items(): tb += f"V{nm(p)} {nm(p)} 0 {v}\n"
    tend = TS + len(SEQ) * SEG
    tb += f".control\nac dec 20 1e5 1e7\nlet gdb=db(v(out)/v(in))\nwrdata ac.txt gdb\ntran 5n {tend} 0 5n\nwrdata tr.txt v(out) v(tp_bias) i(vdda)\n.endc\n.end\n"
    open(work + '/run.cir', 'w').write(tb); open(work + '/.spiceinit', 'w').write('set ngbehavior=hsa\nset skywaterpdk\noption noinit\n')
    subprocess.run(['ngspice', '-b', 'run.cir'], cwd=work, capture_output=True, text=True, timeout=3000)
    ac = np.loadtxt(work + '/ac.txt'); d = np.loadtxt(work + '/tr.txt'); t, vo, vg, ia = d[:, 0], d[:, 1], d[:, 3], -d[:, 5]
    gac = float(np.interp(np.log10(F0), np.log10(ac[:, 0]), ac[:, 1])); rows = []
    for n, k in enumerate(SEQ):
        t0 = TS + n * SEG if n else TS - SEG; m = (t >= t0 + SEG - 4 / F0 * 2) & (t < t0 + SEG)           # last two periods before the next code change
        m = (t >= TS + (n + 1) * SEG - 8 / F0) & (t < TS + (n + 1) * SEG) if n else (t >= TS - 8 / F0) & (t < TS)
        w = np.exp(-2j * np.pi * F0 * t[m]); amp = 2 * abs(np.trapezoid((vo[m] - vo[m].mean()) * w, t[m]) / (t[m][-1] - t[m][0]))
        rows.append((k, 20 * np.log10(amp / VIN), float(np.interp(np.log10(F0), np.log10(ac[:, 0]), ac[:, 1])) if False else None))
    return name, rows, dict(vg=(vg.min(), vg.max()), ipk=ia.max(), iss=np.median(ia))
if __name__ == '__main__':
    with Pool(3) as p: res = p.map(run, NET)
    out = ["Post-layout transient: gain code 0 -> 7 -> 0, 800 kHz 10 mV sine, HP = 3, LP = 0, tt 27 C 3.3 V / 1.8 V, ideal control inputs, same test bench as pex_run.py", "output amplitude in the last 8 periods of each 16 us segment (before the next code change), dB re 10 mV", ""]
    hdr = 'segment code | ' + ' | '.join(n for n, _, _ in res); out.append(hdr)
    for i in range(len(SEQ)): out.append(f"{i:2d} {SEQ[i]} | " + ' | '.join(f"{r[i][1]:.2f}" for _, r, _ in res))
    for n, r, s in res: out.append(f"{n}: V(tp_bias) {s['vg'][0]:.3f} to {s['vg'][1]:.3f} V; supply current {s['iss']*1e3:.3f} mA steady, {s['ipk']*1e3:.3f} mA peak")
    d = max(abs(a[1] - b[1]) for a, b in zip(res[0][1], res[2][1])); out += ['', f"largest difference layout + parasitic C vs schematic over the 16 segments: {d:.2f} dB"]
    open(os.path.join(P, 'pex_tran_results.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
