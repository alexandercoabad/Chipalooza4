"""Text report of schem_lp.py -> results/schematic_lp_all_corners.txt"""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', '..')
res = {}
for p in (0, 1): res.update(json.load(open(os.path.join(R, 'results', f'schematic_lp_{p}.json'))))
C = [('tt', 27), ('ss', 110), ('ff', 110), ('sf', 110), ('fs', 110), ('ss', 0), ('ff', 0), ('sf', 0), ('fs', 0)]
o = [f"Schematic AC sweep of the low-pass settings (xschem netlist, external-capacitor mode, real controls): 8 codes x 4 LP x {len(C)} corners = {len(res)} runs ({sum(1 for v in res.values() if v is None)} without result). Corners: " + ', '.join(f"{c[0]} {c[1]}C" for c in C) + ".", "Limits: peak gain 10.5 to 27 dB; upper corner at least 0.5 MHz for the widest setting (LP 0); the other settings are programmable and have no minimum.", ""]
bad = []
for lp in range(4):
    rs = [(ci, k, res.get(f'{ci}|{k}|{lp}')) for ci in range(len(C)) for k in range(8)]; rs = [r for r in rs if r[2]]
    lo = min(rs, key=lambda r: r[2]['fH']); hi = max(rs, key=lambda r: r[2]['fH']); pk = min(rs, key=lambda r: r[2]['peak']); pm = max(rs, key=lambda r: r[2]['peak'])
    o.append(f"LP {lp}: fH {lo[2]['fH']/1e6:.3f} MHz (code {lo[1]}, {C[lo[0]][0]} {C[lo[0]][1]}C) to {hi[2]['fH']/1e6:.2f} MHz (code {hi[1]}, {C[hi[0]][0]} {C[hi[0]][1]}C); peak gain {pk[2]['peak']:.2f} to {pm[2]['peak']:.2f} dB")
    for ci, k, v in rs:
        if v['peak'] < 10.5 or v['peak'] > 27: bad.append(f"  outside: LP {lp} code {k} {C[ci][0]} {C[ci][1]}C: peak {v['peak']:.2f} dB")
        if lp == 0 and v['fH'] < 5e5: bad.append(f"  outside: LP 0 code {k} {C[ci][0]} {C[ci][1]}C: fH {v['fH']/1e6:.3f} MHz < 0.5")
mono = 0
for ci in range(len(C)):
    for k in range(8):
        f = [res.get(f'{ci}|{k}|{lp}') for lp in range(4)]
        if all(f) and not all(f[i]['fH'] > f[i + 1]['fH'] for i in range(3)): mono += 1; bad.append(f"  not monotonic: code {k} {C[ci][0]} {C[ci][1]}C: fH " + ' / '.join(f"{x['fH']/1e6:.3f}" for x in f))
o += ["", f"fH falls with LP at every code and corner: {'yes' if not mono else 'NO'}", f"runs outside the limits or not monotonic: {len(bad)}"] + bad
open(os.path.join(R, 'results', 'schematic_lp_all_corners.txt'), 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
