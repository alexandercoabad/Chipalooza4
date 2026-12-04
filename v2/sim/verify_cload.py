"""Capacitive-load test of the complete v2 amplifier (real decoder, level shifters, switched banks; 100 kohm resistive load to mid-supply as in the spec).
The 20 pF of the specification is replaced by CL = 1 fF (pins only), 20, 47, 100, 220, 470 pF, 1 nF, 2.2 nF (a probe is 10 to 15 pF, a coax cable about 100 pF per metre).
Per CL, corner and code (external-capacitor mode, 1 uF on CEXT):
  A  small-signal: gain at 1 kHz and 100 kHz, peaking above the 1 kHz gain up to 100 MHz, upper -3 dB corner   (stability: no peaking)
  B  small-signal step response: overshoot of a 0.1 V output step                                             (stability in the time domain)
  C  large signal: THD of a 1 Vpp, 100 kHz output                                                             (drive capability)
  D  enable: time for V(out) to settle to +-10 mV after EN 0 -> 1                                             (supply/bias start-up with the load)
Limits used here for stability and drive: peaking <= 1 dB, overshoot <= 10 %, THD <= -40 dB (the specification), enable settling <= 50 us (the specification).
The output pole formed by the amplifier's output resistance and CL lowers the bandwidth as CL grows; that is reported (gain at 100 kHz, upper corner) but is not a limit.
usage: python3 verify_cload.py [quick|report]       (about 30 minutes on 2 cores; 'quick' = tt corner, codes 0 and 7).  Writes ../../results/verify_cload.txt and .json"""
import sys, re, json, time, numpy as np
from multiprocessing import Pool
import simlib, verify_common as vc
CL = [1e-15, 20e-12, 47e-12, 100e-12, 220e-12, 470e-12, 1e-9, 2.2e-9]
ACS = vc.AC.replace(f'{vc.AC_F0}', '1000.0')
CORNERS = [('tt', 27, 3.3, 1.8), ('ss', 110, 2.97, 1.62), ('ff', -40, 3.63, 1.98)]
CODES = (0, 7)
if 'quick' in sys.argv: CORNERS = CORNERS[:1]
def nl(code, cl, vdd, vddd):
    b = vc.netlist(code, 0, 0, vdd, vddd); assert 'Cload out 0 20p' in b
    return b.replace('Cload out 0 20p', f'Cload out 0 {cl}')
def jobA(a):
    code, cl, c = a; r = vc.run_ac(code, 0, 0, c[0], c[1], c[2], c[3], 1) if False else None
    b = nl(code, cl, c[2], c[3]) + ACS
    d, so = simlib.run(b, c[0], c[1], timeout=900); f, g = d[:, 0], d[:, 1]
    g100 = vc.at(f, g, 1e5); g1k = vc.at(f, g, 1e3)
    return dict(code=code, cl=cl, corner=c, g1k=g1k, g100k=g100, peaking=float(g.max() - g1k), fH=vc.corners_3db(f, g)[2])
def jobB(a):
    code, cl, c = a; gl = 10 ** (vc.GN[code] / 20); A = 0.1 / gl; t0, t1 = 30e-6, 58e-6
    b = nl(code, cl, c[2], c[3]); b = re.sub(r'^Vin in 0 .*$', f'Vin in 0 dc 0 pwl(0 0 {t0} 0 {t0+20e-9} {A})', b, flags=re.M)
    b += f".control\ntran 20n {t1}\nwrdata OUT v(out)\n.endc\n"
    d, so = simlib.run(b, c[0], c[1], timeout=900); t, y = d[:, 0], d[:, 1]
    base = y[(t > t0 - 2e-6) & (t < t0)].mean(); fin = y[(t > t1 - 3e-6)].mean(); st = fin - base
    seg = y[(t > t0) & (t < t1)] - base; pk = (seg.max() if st > 0 else seg.min()); ov = max(0.0, (pk - st) / abs(st)) if st > 0 else max(0.0, (st - pk) / abs(st))
    return dict(code=code, cl=cl, corner=c, step_mv=st * 1e3, overshoot=ov)
def jobC(a):
    code, cl, c = a; gl = 10 ** (vc.GN[code] / 20); f0 = 1e5; T = 1 / f0; ncyc = 14
    b = nl(code, cl, c[2], c[3]); b = re.sub(r'^Vin in 0 .*$', f'Vin in 0 dc 0 sin(0 {0.5 / gl} {f0}) ac 1', b, flags=re.M)
    b += f".control\ntran 20n {ncyc*T}\nwrdata OUT v(out)\n.endc\n"
    d, so = simlib.run(b, c[0], c[1], timeout=1800); t, v = d[:, 0], d[:, 1]
    tt = np.linspace(4 * T, ncyc * T, 10 * 2 ** 9, endpoint=False); y = np.interp(tt, t, v); y -= y.mean()
    F = np.abs(np.fft.rfft(y * np.hanning(len(y)))); k = 10; h = lambda n: F[n * k - 1:n * k + 2].max()
    thd = np.sqrt(sum(h(n) ** 2 for n in range(2, 8))) / h(1); m = t > 4 * T
    return dict(code=code, cl=cl, corner=c, thd=20 * np.log10(thd), vpp=float(v[m].max() - v[m].min()))
def jobD(a):
    code, cl, c = a; ton = 5e-6; tend = 80e-6
    b = nl(code, cl, c[2], c[3]); b = re.sub(r'^Ven_in en_in 0 .*$', f'Ven_in en_in 0 pwl(0 0 {ton} 0 {ton+10e-9} {c[3]})', b, flags=re.M)
    b += f".control\ntran 20n {tend}\nwrdata OUT v(out)\n.endc\n"
    d, so = simlib.run(b, c[0], c[1], timeout=1800); t, y = d[:, 0], d[:, 1]
    fin = y[t > tend - 5e-6].mean(); bad = np.where(np.abs(y - fin) > 10e-3)[0]
    ts = (t[bad[-1]] - ton) if len(bad) else 0.0
    return dict(code=code, cl=cl, corner=c, settle_us=ts * 1e6, final=fin)
def run(fn, jobs):
    with Pool(2) as p: return p.map(fn, jobs)
if __name__ == '__main__':
    t0 = time.time(); R = {}
    cls = CL
    if 'report' in sys.argv: R = json.load(open('../../results/verify_cload.json'))
    else: R['A'] = run(jobA, [(k, cl, c) for c in CORNERS for k in CODES for cl in cls])
    if 'report' not in sys.argv: R['B'] = run(jobB, [(k, cl, c) for c in CORNERS for k in CODES for cl in cls])
    if 'report' not in sys.argv: R['C'] = run(jobC, [(k, cl, c) for c in CORNERS for k in CODES for cl in (CL[1], CL[5], CL[7])])
    if 'report' not in sys.argv: R['D'] = run(jobD, [(0, cl, c) for c in CORNERS for cl in (CL[1], CL[5], CL[7])])
    if 'report' not in sys.argv: json.dump(R, open('../../results/verify_cload.json', 'w'), indent=0)
    R = json.load(open('../../results/verify_cload.json'))        # lists, as stored
    out = [f"verify_cload.py: capacitive load sweep, 100 kohm || CL, external-capacitor mode, real controls; corners (process, T C, VDD_A, VDD_D): {CORNERS}; time {time.time()-t0:.0f} s", '']
    lab = lambda cl: '1 fF' if cl < 1e-12 else (f'{cl*1e12:g} pF' if cl < 1e-9 else f'{cl*1e9:g} nF')
    ok_cl = {}
    for c in CORNERS:
        out.append(f"== corner {c[0]} {c[1]} C, {c[2]} V ==")
        out.append(f"{'CL':>7} | " + ' | '.join(f"code {k}: gain@1k  gain@100k  peak  fH(MHz)  overshoot" for k in CODES) + ' | THD dB (code 0 / code 7) | enable settle us')
        for cl in cls:
            row = [f"{lab(cl):>7}"]; good = True
            for k in CODES:
                a = next(r for r in R['A'] if r['corner'] == list(c) and r['code'] == k and r['cl'] == cl); bb = next(r for r in R['B'] if r['corner'] == list(c) and r['code'] == k and r['cl'] == cl)
                row.append(f"code {k}: {a['g1k']:6.2f}  {a['g100k']:6.2f}    {a['peaking']:5.2f}  {a['fH']/1e6:6.2f}   {bb['overshoot']*100:6.1f} %")
                good &= a['peaking'] <= 1 and bb['overshoot'] <= 0.10
            th = [next((r['thd'] for r in R['C'] if r['corner'] == list(c) and r['code'] == k and r['cl'] == cl), None) for k in CODES]
            for t_ in th:
                if t_ is not None: good &= t_ <= -40
            d_ = next((r for r in R['D'] if r['corner'] == list(c) and r['cl'] == cl), None); good &= d_ is None or d_['settle_us'] <= 50
            row.append(' / '.join('   -  ' if t_ is None else f'{t_:6.1f}' for t_ in th)); row.append('   -  ' if d_ is None else f"{d_['settle_us']:6.1f}")
            out.append(' | '.join(row) + ('' if good else '   <- limit exceeded')); ok_cl.setdefault(cl, []).append(good)
        out.append('')
    ok = [cl for cl in cls if all(ok_cl[cl])]
    out.append(f"All limits met at every simulated corner and code for CL up to {lab(max(c for c in cls if all(all(ok_cl[x]) for x in cls if x <= c)))}" + ('' if len(ok) == len(cls) else '; first failing CL: ' + lab(next(cl for cl in cls if not all(ok_cl[cl])))))
    out.append('TOTAL: ' + ('PASS (20 pF specification load and all tested loads)' if all(ok_cl[CL[1]]) and len(ok) == len(cls) else ('PASS at the 20 pF specification load; see the rows marked above for larger loads' if all(ok_cl[CL[1]]) else 'FAIL at the 20 pF specification load')))
    txt = '\n'.join(out) + '\n'; open('../../results/verify_cload.txt', 'w').write(txt); print(txt)
