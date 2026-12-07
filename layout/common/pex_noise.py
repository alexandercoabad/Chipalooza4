"""Post-layout noise: input-referred noise of the schematic netlist, the layout without parasitics and the layout with the extracted parasitic capacitance, in the test bench of pex_tb.py
(100 kohm / 20 pF load, controls hard-wired through the real decoder and level shifters, 1 uF on CEXT = external-capacitor mode, ideal resistors because the ngspice poly-resistor model has no
thermal noise).  The poly resistors of the netlists (sky130_fd_pr__res_xhigh_po_5p73, w = 5.73 um, 2 kohm/sq as in v2/sim/v2.py) are replaced by ideal resistors of the same value.
Wire resistance is not in the extracted netlist; its thermal noise is added as an estimate from top/pex/wire_r.txt (series resistance of CEXT and the selected input-resistor branch).
usage: SKY130PR=<pdk clone> python3 pex_noise.py   -> layout/top/pex/pex_noise_results.txt   (about 10 minutes on 2 cores)"""
import os, re, sys, subprocess, tempfile, time, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', '..'); P = os.path.join(R, 'layout', 'top', 'pex'); TOP = 'chipalooza_v2_amp'
SIM = os.path.join(R, 'v2', 'sim'); os.chdir(SIM); sys.path.insert(0, SIM)
import mylib, verify_noise as vn
NET = [('schematic', os.path.join(R, 'netlist', 'schematic', TOP + '.spice')), ('layout, no parasitics', os.path.join(P, TOP + '_nopar.spice')), ('layout + parasitic C', os.path.join(P, 'wrapped_pex.spice')), ('layout + C + wire R', os.path.join(P, 'wrapped_pex_wr.spice'))]
CFG = [(0, 0, 'tt', 27, 3.3, 1.8), (3, 0, 'tt', 27, 3.3, 1.8), (7, 0, 'tt', 27, 3.3, 1.8), (0, 0, 'ss', 110, 2.97, 1.62),      # external-capacitor mode (HP = 0), CEXT = 1 uF
       (0, 3, 'tt', 27, 3.3, 1.8), (7, 3, 'tt', 27, 3.3, 1.8), (7, 1, 'tt', 27, 3.3, 1.8),
       (0, 3, 'ss', 110, 2.97, 1.62), (0, 2, 'ss', 110, 2.97, 1.62), (7, 3, 'ss', 110, 2.97, 1.62)]               # on-chip coupling bank 50 pF / 10 pF
KB = 1.380649e-23
def ideal_resistors(body):
    def rep(m): return f"R{m.group(1)} {m.group(2)} {m.group(3)} {2000.0 * float(m.group(5)) / 5.73:.6g}"
    body, n = re.subn(r'^(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+sky130_fd_pr__res_xhigh_po_5p73\s+[lL]=([0-9.]+)[^\n]*$', rep, body, flags=re.M)
    return body, n
def run(a):
    name, net, (code, hp, corner, T, vdda, vddd) = a; work = tempfile.mkdtemp(dir=os.environ.get('SIMTMP') or None); body = open(net).read()
    body = re.sub(r'(\*\*\.subckt[^\n]*)\n\*\+', r'\1\n+', body).replace('**.subckt', '.subckt').replace('**.ends', '.ends'); body = re.sub(r"\b(ad|as|pd|ps|nrd|nrs)=expr\('[^']*'\)", '', body)
    body, nres = ideal_resistors(body)
    assert nres, 'no resistors replaced'
    ports = re.search(r'^\.subckt ' + TOP + r' (.*?)(?=\n[^+])', body, re.M | re.S).group(1).replace('\n+', ' ').split(); nm = lambda p: re.sub(r'\W', '_', p)
    bit = lambda v, k: vddd * ((v >> k) & 1)
    ctl = {'gain[0]': bit(code, 0), 'gain[1]': bit(code, 1), 'gain[2]': bit(code, 2), 'hp[0]': bit(hp, 0), 'hp[1]': bit(hp, 1), 'lp[0]': 0, 'lp[1]': 0, 'en': vddd}
    tb = f"* tb\n.options rshunt=1e9\n{mylib.lib(corner)}\n.temp {T}\n" + body + '\nXdut ' + ' '.join('0' if p == 'vss' else nm(p) for p in ports) + ' ' + TOP + '\n'
    tb += f"Vdda vdda 0 {vdda}\nVddd vddd 0 {vddd}\nVin in 0 dc 0 ac 1\n" + ("Cext in cext 1e-06\n" if hp == 0 else "") + f"Vmid vmid 0 {vdda/2}\nRload out vmid 100k\nCload out 0 20p\n"
    for p, v in ctl.items(): tb += f"V{nm(p)} {nm(p)} 0 {v}\n"
    tb += ".control\nop\nnoise v(out) Vin dec 20 10 1e8 1\nsetplot noise1\nwrdata ni.txt inoise_spectrum onoise_spectrum\n.endc\n.end\n"
    open(work + '/run.cir', 'w').write(tb); open(work + '/.spiceinit', 'w').write('set ngbehavior=hsa\nset skywaterpdk\noption noinit\n')
    t = time.time(); r = subprocess.run(['ngspice', '-b', 'run.cir'], cwd=work, capture_output=True, text=True, timeout=3000)
    x = np.loadtxt(work + '/ni.txt'); m = vn.metrics(dict(f=x[:, 0], ni=x[:, 1], no=x[:, 3]))
    return dict(name=name, cfg=a[2], nres=nres, secs=time.time() - t, **m)
def wire_r():
    d = {}
    for l in open(os.path.join(P, 'wire_r.txt')).read().splitlines()[1:]:
        t = l.split()
        try: d[t[0]] = float(t[-1])
        except (ValueError, IndexError): pass          # header or comment lines
    return d
if __name__ == '__main__':
    t0 = time.time(); jobs = [(n, f, c) for c in CFG for n, f in NET]
    with Pool(2) as p: res = p.map(run, jobs)
    wr = wire_r(); out = ["Post-layout noise (test bench of pex_tb.py, external-capacitor mode, ideal resistors replacing the poly-resistor models, rshunt 1e9, real decoder and level shifters)",
                          "layout + parasitic C = Magic extraction of the final top (C to substrate and coupling C); layout + C + wire R = the same with the routing's wire resistance as series resistors at the block pins (wire_netlist.py; metal inside the blocks not included); the estimate of the earlier version is kept below for comparison", "",
                          "config (code, HP, corner, T, VDD_A, VDD_D) | netlist | peak gain dB | n@100k nV/rtHz | n@peak (at kHz) | n@1k | Vin 20 Hz-20 kHz uV | Vin over -3 dB band uV | fL kHz | fH MHz   (HP = 0: the gain is flat from 10 Hz, no meaningful peak; HP > 0: 100 kHz is on the high-pass slope)"]
    for r in res:
        out.append(f"{r['cfg']} | {r['name']} | {r['gpk']:.2f} | {r['n100k']:.2f} | {('%.2f (%.0f kHz)' % (r['npk'], r['fpk'] / 1e3)) if r['cfg'][1] else '-'} | {r['n1k']:.2f} | {r['vin_audio_uV']:.2f} | {r['vin_band_uV']:.2f} | {r['fL']/1e3:.1f} | {r['fH']/1e6:.2f}")
    out += ["", "wire resistance: netlist result (layout + C + wire R) against the schematic, and the earlier estimate (thermal noise of the series resistance of CEXT and the selected input branch added in quadrature at the input)"]
    wn = 0
    for c in CFG:
        row = {r['name']: r for r in res if r['cfg'] == c}; k = 'n100k' if c[1] == 0 else 'npk'; d = row['layout + C + wire R'][k] / row['schematic'][k] - 1; wn = max(wn, d)
        out.append(f"{c}: layout + C + wire R {row['layout + C + wire R'][k]:.2f} nV/rtHz = {d*100:+.1f} % against the schematic ({row['schematic'][k]:.2f}); gain peak {row['layout + C + wire R']['gpk']:.2f} dB against {row['schematic']['gpk']:.2f} (compared at {'100 kHz' if c[1] == 0 else 'the gain peak'})")
    out += [f"worst, netlist with wire R: {wn*100:+.1f} %", "", "earlier estimate: thermal noise of the series resistance of CEXT (HP = 0) and the selected input branch added in quadrature at the input"]
    worst = 0
    for c in CFG:
        row = {r['name']: r for r in res if r['cfg'] == c}; s = row['layout + parasitic C']; rw = (wr.get('cext', 0) if c[1] == 0 else 0) + wr.get(f'xrin_b{c[0]}', 0)
        add = np.sqrt(4 * KB * (c[3] + 273.15) * rw) * 1e9; k = 'n100k' if c[1] == 0 else 'npk'; tot = float(np.hypot(s[k], add)); dsch = tot / row['schematic'][k] - 1; worst = max(worst, dsch)
        out.append(f"{c}: Rw = {rw:.0f} ohm -> {add:.2f} nV/rtHz; layout + C + wire R estimate {tot:.2f} nV/rtHz = {dsch*100:+.1f} % against the schematic ({row['schematic'][k]:.2f}); layout + C alone {(s[k]/row['schematic'][k]-1)*100:+.1f} % (compared at {'100 kHz' if c[1] == 0 else 'the gain peak'})")
    out += ["", f"worst: layout + parasitic C + wire R estimate against the schematic {worst*100:+.1f} %", f"time {time.time()-t0:.0f} s"]
    open(os.path.join(P, 'pex_noise_results.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
