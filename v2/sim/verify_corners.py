"""Spec-compliance check of the complete v2 amplifier (core + switched Cc/Cf banks + real decoder and level shifters) over 9 PVT corners.
Every row of the target-specification table that can be checked pre-layout is evaluated against the netlist that contains the real controls
(the earlier pvt.py runs used ideal controls and a 1 uF coupling capacitor).  Writes ../../results/verify_corners.json and .txt.
usage: python3 verify_corners.py [quick]      (about 4 minutes on 2 cores; 'quick' = tt corner only)"""
import sys, json, time, numpy as np
from multiprocessing import Pool
import verify_common as vc
CORNERS = [('tt', 27, 3.3, 1.8), ('ss', 110, 2.97, 1.62), ('ff', -40, 3.63, 1.98), ('ss', -40, 2.97, 1.62), ('ff', 110, 3.63, 1.98),
           ('sf', 110, 2.97, 1.62), ('fs', -40, 3.63, 1.98), ('sf', -40, 3.63, 1.98), ('fs', 110, 2.97, 1.62)]
if 'quick' in sys.argv: CORNERS = CORNERS[:1]
def jobs():
    J = []
    for c in CORNERS:
        J += [('ext', k, 0, 0, 1) + c for k in range(8)]                 # external-capacitor mode: gain, Zin, bias, supply current
        J += [('bank', k, hp, 0, 1) + c for hp in (1, 2, 3) for k in (0, 3, 7)]   # on-chip coupling bank: fL, peak gain
        J += [('lp', k, 0, lp, 1) + c for lp in (1, 2, 3) for k in (0, 7)]       # feedback-capacitor bank: fH
        J += [('pd', 0, 0, 0, 0) + c]                                    # EN = 0
    return J
def job(a):
    kind, code, hp, lp, en, corner, T, vdd, vddd = a
    r = vc.run_ac(code, hp, lp, corner, T, vdd, vddd, en)
    pk, fl, fh = vc.corners_3db(r['f'], r['g'])
    return dict(kind=kind, code=code, hp=hp, lp=lp, en=en, corner=corner, T=T, vdd=vdd, vddd=vddd, g100k=vc.at(r['f'], r['g'], 1e5), zin100k=vc.at(r['f'], r['zin'], 1e5),
                peak=pk, fL=fl, fH=fh, vg=r['vg'], vout=r['vout'], idda=r['idda'], iddd=r['iddd'])
def worst(rows, key, fn):
    v = [(r[key], r) for r in rows if r[key] == r[key]]
    x = fn(v, key=lambda t: t[0]); return x[0], x[1]
def tag(r): return f"code {r['code']}, hp {r['hp']}, lp {r['lp']}, {r['corner']} {r['T']} C {r['vdd']} V"
if __name__ == '__main__':
    t0 = time.time()
    with Pool(2) as p: R = p.map(job, jobs())
    json.dump(R, open('../../results/verify_corners.json', 'w'), indent=0)
    ext = [r for r in R if r['kind'] == 'ext']; bank = [r for r in R if r['kind'] == 'bank']; lpr = [r for r in R if r['kind'] == 'lp']; pd = [r for r in R if r['kind'] == 'pd']
    GN = vc.GN; out = []; res = []
    def check(name, ok, detail): res.append(ok); out.append(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    # gain range / error / steps (external-capacitor mode, 100 kHz = midband)
    g = lambda c, k: next(r for r in ext if (r['corner'], r['T'], r['vdd'], r['code']) == (c[0], c[1], c[2], k))['g100k']
    allg = [r['g100k'] for r in ext]
    check('midband gain range 10.5 to 27 dB', min(allg) >= 10.5 and max(allg) <= 27, f"{min(allg):.2f} to {max(allg):.2f} dB")
    err = [(r['g100k'] - GN[r['code']], r) for r in ext]; lo, hi = min(err, key=lambda t: t[0]), max(err, key=lambda t: t[0])
    check('gain error vs nominal -3 to +2 dB', lo[0] >= -3 and hi[0] <= 2, f"{lo[0]:+.2f} dB ({tag(lo[1])}) to {hi[0]:+.2f} dB ({tag(hi[1])})")
    steps = [(g(c, k + 1) - g(c, k), c, k) for c in CORNERS for k in range(7)]
    smin, smax = min(steps, key=lambda t: t[0]), max(steps, key=lambda t: t[0])
    check('gain step 1.6 to 2.2 dB, monotonic', smin[0] >= 1.6 and smax[0] <= 2.2, f"{smin[0]:.2f} dB (codes {smin[2]}->{smin[2]+1}, {smin[1][0]} {smin[1][1]} C) to {smax[0]:.2f} dB (codes {smax[2]}->{smax[2]+1}, {smax[1][0]} {smax[1][1]} C)")
    z = [r['zin100k'] for r in ext]
    check('input impedance 4 to 32 kohm (100 kHz)', min(z) >= 4e3 and max(z) <= 32e3, f"{min(z)/1e3:.2f} to {max(z)/1e3:.2f} kohm")
    bias = [r['vg'] / r['vdd'] for r in ext]
    check('bias point 0.44 to 0.55 of VDD_A', min(bias) >= 0.44 and max(bias) <= 0.55, f"{min(bias):.3f} to {max(bias):.3f} (V(g) {min(r['vg'] for r in ext):.3f} to {max(r['vg'] for r in ext):.3f} V)")
    idd = [r['idda'] + r['iddd'] for r in ext]
    check('supply current enabled <= 1.2 mA (VDD_A + VDD_D)', max(idd) <= 1.2e-3, f"{min(idd)*1e3:.3f} to {max(idd)*1e3:.3f} mA (core + decoder + level shifters)")
    # coupling bank: fL window, no worse than the stated ranges, peak gain inside 10.5..27
    fl = [r['fL'] for r in bank]
    nanfl = [r for r in bank if r['fL'] != r['fL']]
    check('on-chip high-pass corner 100 kHz to 1.5 MHz', not nanfl and min(fl) >= 1e5 and max(fl) <= 1.5e6, f"{np.nanmin(fl)/1e3:.0f} kHz to {np.nanmax(fl)/1e6:.2f} MHz" + (f"; no -3 dB point at {len(nanfl)} points" if nanfl else ''))
    pk = [r['peak'] for r in bank]
    check('peak gain with the on-chip bank inside 10.5 to 27 dB', min(pk) >= 10.5 and max(pk) <= 27, f"{min(pk):.2f} to {max(pk):.2f} dB")
    # upper corner
    f7 = [r['fH'] for r in ext if r['code'] == 7]
    check('upper corner, widest setting, code 7 >= 500 kHz', min(f7) >= 5e5, f"{min(f7)/1e6:.2f} to {max(f7)/1e6:.2f} MHz")
    mono = True
    for c in CORNERS:
        for k in (0, 7):
            fh = [next(r for r in ext if (r['corner'], r['T'], r['vdd'], r['code']) == (c[0], c[1], c[2], k))['fH']] + [next(r for r in lpr if (r['corner'], r['T'], r['vdd'], r['code'], r['lp']) == (c[0], c[1], c[2], k, lp))['fH'] for lp in (1, 2, 3)]
            mono &= all(fh[i] > fh[i + 1] for i in range(3))
    check('upper corner decreases with every low-pass setting (codes 0 and 7)', mono, 'all corners' if mono else 'violated')
    # power-down
    check('power-down current VDD_A <= 1 uA', max(r['idda'] for r in pd) <= 1e-6, f"{max(r['idda'] for r in pd)*1e9:.2f} nA max")
    check('power-down current VDD_D <= 1 uA', max(r['iddd'] for r in pd) <= 1e-6, f"{max(r['iddd'] for r in pd)*1e9:.1f} nA max ({tag(max(pd, key=lambda r: r['iddd']))}); 27 C and below: {max(r['iddd'] for r in pd if r['T']<=27)*1e9:.1f} nA")
    check('power-down output < 10 mV', max(abs(r['vout']) for r in pd) < 10e-3, f"{max(abs(r['vout']) for r in pd)*1e3:.2f} mV max")
    hdr = f"verify_corners.py: v2 amplifier with real decoder, level shifters and switched banks; {len(R)} runs, {len(CORNERS)} corners (process, T C, VDD_A, VDD_D): {CORNERS}\ntime {time.time()-t0:.0f} s; external-capacitor mode = 1 uF on CEXT, gain at 100 kHz\n"
    txt = hdr + '\n'.join(out) + f"\nTOTAL: {sum(res)}/{len(res)} checks pass\n"
    open('../../results/verify_corners.txt', 'w').write(txt); print(txt)
