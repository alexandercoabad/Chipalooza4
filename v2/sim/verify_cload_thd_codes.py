"""THD-vs-load for the middle gain codes 1 to 6 (typical corner), same test as verify_cload.py section C (100 kHz sine sized for
1 Vpp without load).  CL = 20, 47, 100, 220, 470 pF, 1 and 2.2 nF.  Run from v2/sim (make verify-cload-thd-codes, about 45 minutes on 2 cores);
writes results/verify_cload_thd_codes.json.  Codes 0 and 7 are in verify_cload.json and verify_cload_thd.json."""
import json, sys
sys.path.insert(0, '.')
import verify_cload as v
if __name__ == '__main__':
    cls = (20e-12, 47e-12, 100e-12, 220e-12, 470e-12, 1e-9, 2.2e-9)
    tt = v.CORNERS[0]
    R = v.run(v.jobC, [(k, cl, tt) for k in range(1, 7) for cl in cls])
    for r in R: r['thd'] = float(r['thd']); r['corner'] = list(r['corner'])
    json.dump(R, open('../../results/verify_cload_thd_codes.json', 'w'))
    for r in sorted(R, key=lambda r: (r['code'], r['cl'])): print(f"{r['corner'][0]} code {r['code']} {r['cl']*1e12:6.0f} pF  THD {r['thd']:6.1f} dB  {r['vpp']:.3f} Vpp")
