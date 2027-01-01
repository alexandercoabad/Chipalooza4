"""More load points for the THD-vs-load plot: THD of a 100 kHz sine sized for 1 Vpp without load (as verify_cload.py section C),
codes 0 and 7, 3 corners, CL = 47, 100, 220 and 1000 pF.  Run from v2/sim (make verify-cload-thd, about 25 minutes on 2 cores); writes results/verify_cload_thd.json."""
import json, sys
sys.path.insert(0, '.')
import verify_cload as v
if __name__ == '__main__':
    cls = (47e-12, 100e-12, 220e-12, 1e-9)
    R = v.run(v.jobC, [(k, cl, c) for c in v.CORNERS for k in v.CODES for cl in cls])
    for r in R: r['thd'] = float(r['thd']); r['corner'] = list(r['corner'])
    json.dump(R, open('../../results/verify_cload_thd.json', 'w'))
    for r in sorted(R, key=lambda r: (r['corner'][0], r['code'], r['cl'])): print(f"{r['corner'][0]} {r['corner'][1]:4d}C code {r['code']} {r['cl']*1e12:6.0f} pF  THD {r['thd']:6.1f} dB  {r['vpp']:.3f} Vpp")
