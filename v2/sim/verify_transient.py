"""Functional transient test of the complete v2 amplifier with the real decoder and level shifters: the GAIN code is stepped 0 -> 7 -> 0 while a sine
is applied through the on-chip 50 pF coupling bank (HP = 3, LP = 0, enabled).  Per segment the output amplitude (lock-in at the test frequency) is compared
with the AC gain at that frequency, the bias node is checked for disturbance, and the number of cycles to settle after each code change and the supply-current
peak at the switching instants are reported.  Writes ../../results/verify_transient.txt.
usage: python3 verify_transient.py [quick]       (3 corners, about 3 minutes; 'quick' = tt only)"""
import re, sys, time, numpy as np
from multiprocessing import Pool
import simlib, ctlint, v2, verify_common as vc
F0 = 800e3; T0 = 1 / F0; VIN = 0.010; SEG = 16e-6; T_START = 30e-6
CORNERS = [('tt', 27, 3.3, 1.8), ('ss', 110, 2.97, 1.62), ('ff', -40, 3.63, 1.98)]
if 'quick' in sys.argv: CORNERS = CORNERS[:1]
SEQ = list(range(8)) + list(range(7, -1, -1))           # 0..7 then 7..0
def run(c):
    corner, T, vdd, vddd = c
    b = vc.netlist(0, 3, 0, vdd, vddd)
    b = re.sub(r'^Vin in 0 .*$', f'Vin in 0 dc 0 sin(0 {VIN} {F0}) ac 1', b, flags=re.M)
    tr = 100e-9
    for i in range(3):                                   # replace the DC code bits by PWL waves that step the code every SEG
        pts = [(0, 0)]; prev = 0
        for n, k in enumerate(SEQ):
            bit = vddd * ((k >> i) & 1); t = T_START + n * SEG
            if n == 0: pts = [(0, bit)]; prev = bit; continue
            if bit != prev: pts += [(t, prev), (t + tr, bit)]; prev = bit
        pwl = ' '.join(f'{t:.9g} {v}' for t, v in pts)
        b = re.sub(rf'^Vgn{i} gn{i} 0 .*$', f'Vgn{i} gn{i} 0 pwl({pwl})', b, flags=re.M)
    tend = T_START + len(SEQ) * SEG
    net = b + f""".control
tran 10n {tend}
wrdata OUT v(out) v(g) i(vdda)
.endc
"""
    d, so = simlib.run(net, corner, T, timeout=1800)
    t, vo, vg, ia = d[:, 0], d[:, 1], d[:, 3], d[:, 5]
    ac = {k: vc.at(*(lambda r: (r['f'], r['g']))(vc.run_ac(k, 3, 0, corner, T, vdd, vddd)), F0) for k in range(8)}
    tt = np.arange(0, tend, T0 / 32); y = np.interp(tt, t, vo); yg = np.interp(tt, t, vg); n32 = 32
    cyc = len(tt) // n32; ph = np.exp(-2j * np.pi * np.arange(n32) / n32)
    amp = np.array([abs(np.dot(y[i * n32:(i + 1) * n32] - y[i * n32:(i + 1) * n32].mean(), ph)) * 2 / n32 for i in range(cyc)])   # per-cycle output amplitude
    cyc_per_seg = int(round(SEG / T0)); lines = []; ok = True; worstdev = 0; maxsettle = 0
    for n, k in enumerate(SEQ):
        c0 = int((T_START + n * SEG) / T0)
        seg = amp[c0 + cyc_per_seg - 4: c0 + cyc_per_seg]       # last 4 cycles of the segment (settled)
        gm = 20 * np.log10(seg.mean() / VIN); dev = gm - ac[k]; worstdev = max(worstdev, abs(dev))
        tgt = seg.mean(); settle = next((i for i in range(cyc_per_seg) if np.all(np.abs(20 * np.log10(amp[c0 + i: c0 + cyc_per_seg - 1] / tgt)) < 0.5)), cyc_per_seg) if n > 0 else 0
        maxsettle = max(maxsettle, settle)
        vgs = yg[(c0 + cyc_per_seg - 4) * n32:(c0 + cyc_per_seg) * n32].mean()
        lines.append(f"  segment {n:2d} code {k}: transient {gm:6.2f} dB, AC {ac[k]:6.2f} dB, difference {dev:+.2f} dB, settled after {settle} cycles ({settle*T0*1e6:.1f} us), V(g) {vgs:.3f} V")
    sw = [(T_START + n * SEG, T_START + n * SEG + 1e-6) for n in range(1, len(SEQ))]
    ipk = max(np.max(np.abs(ia[(t > a) & (t < b2)])) for a, b2 in sw); iss = np.mean(np.abs(ia[(t > T_START - 5e-6) & (t < T_START)]))
    vgrange = (yg[int(T_START / T0 * n32) - n32 * 3:].min(), yg[int(T_START / T0 * n32) - n32 * 3:].max())
    res = dict(corner=c, ok=worstdev < 0.5, worstdev=worstdev, maxsettle=maxsettle, ipk=ipk, iss=iss, vgrange=vgrange, lines=lines)
    return res
if __name__ == '__main__':
    t0 = time.time()
    with Pool(min(2, len(CORNERS))) as p: R = p.map(run, CORNERS)
    out = [f"verify_transient.py: code staircase 0 -> 7 -> 0, {F0/1e3:.0f} kHz sine {VIN*1e3:.0f} mV peak, 50 pF coupling bank, LP 0, real decoder + level shifters; segment {SEG*1e6:.0f} us; time {time.time()-t0:.0f} s"]
    allok = True
    for r in R:
        out.append(f"corner {r['corner']}: " + ('PASS' if r['ok'] else 'FAIL') + f" (transient amplitude within {r['worstdev']:.2f} dB of the AC gain in every segment; limit 0.5 dB)")
        out += r['lines']
        out.append(f"  longest settling after a code change {r['maxsettle']} cycles ({r['maxsettle']*T0*1e6:.1f} us); supply current {r['iss']*1e3:.3f} mA steady, {r['ipk']*1e3:.3f} mA peak within 1 us of a code change; V(g) over the run {r['vgrange'][0]:.3f} to {r['vgrange'][1]:.3f} V")
        allok &= r['ok']
    out.append('TOTAL: ' + ('PASS' if allok else 'FAIL'))
    txt = '\n'.join(out) + '\n'; open('../../results/verify_transient.txt', 'w').write(txt); print(txt)
