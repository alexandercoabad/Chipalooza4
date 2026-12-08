"""Text report of schem_banks.py -> results/schematic_banks_all_corners.txt"""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', '..')
res = {}
for p in (0, 1): res.update(json.load(open(os.path.join(R, 'results', f'schematic_banks_{p}.json'))))
C = [('tt', 27, 3.3), ('ss', 110, 2.97), ('ff', -40, 3.63), ('ss', -40, 2.97), ('ff', 110, 3.63), ('sf', 110, 2.97), ('fs', -40, 3.63), ('sf', -40, 3.63), ('fs', 110, 2.97), ('ss', 0, 2.97), ('ff', 0, 3.63), ('sf', 0, 3.63), ('fs', 0, 3.63)]
B = {1: '10 pF', 2: '30 pF', 3: '50 pF'}
g = lambda ci, k, hp: res.get(f'{ci}|{k}|{hp}')
o = [f"Schematic AC sweep of the on-chip coupling banks (xschem netlist, real controls, low-pass off, 100 kohm / 20 pF load): 8 codes x 3 banks x {len(C)} corners = {len(res)} runs ({sum(1 for v in res.values() if v is None)} without result).",
     "Corners: " + ', '.join(f"{c[0]} {c[1]}C {c[2]}V" for c in C) + ".  Limits (proposal): peak gain 10.5 to 27 dB, fL 100 kHz to 1.5 MHz, upper corner at least 0.5 MHz (code 7).  The required temperature range is 0 to 110 C; -40 C is only an extra.", ""]
out = []
for hp in (1, 2, 3):
    rs = [(ci, k, g(ci, k, hp)) for ci in range(len(C)) for k in range(8) if g(ci, k, hp)]
    pk = min(rs, key=lambda r: r[2]['peak']); pm = max(rs, key=lambda r: r[2]['peak']); fl = min(rs, key=lambda r: r[2]['fL']); fm = max(rs, key=lambda r: r[2]['fL']); fh = min((r for r in rs if r[1] == 7), key=lambda r: r[2]['fH'])
    o.append(f"{B[hp]}: peak gain {pk[2]['peak']:.2f} dB (code {pk[1]}, {C[pk[0]][0]} {C[pk[0]][1]}C) to {pm[2]['peak']:.2f} dB (code {pm[1]}, {C[pm[0]][0]} {C[pm[0]][1]}C); fL {fl[2]['fL']/1e3:.1f} kHz (code {fl[1]}, {C[fl[0]][0]} {C[fl[0]][1]}C) to {fm[2]['fL']/1e3:.0f} kHz; fH at code 7 at least {fh[2]['fH']/1e6:.2f} MHz")
    for ci, k, v in rs:
        bad = []
        if v['peak'] < 10.5: bad.append(f"peak {v['peak']:.2f} dB < 10.5")
        if v['peak'] > 27: bad.append(f"peak {v['peak']:.2f} dB > 27")
        if v['fL'] < 1e5: bad.append(f"fL {v['fL']/1e3:.1f} kHz < 100")
        if v['fL'] > 1.5e6: bad.append(f"fL {v['fL']/1e6:.2f} MHz > 1.5")
        if k == 7 and v['fH'] < 5e5: bad.append(f"fH {v['fH']/1e6:.2f} MHz < 0.5")
        if bad: out.append(f"  outside: {B[hp]} code {k} {C[ci][0]} {C[ci][1]}C {C[ci][2]}V: " + ', '.join(bad))
o += ["", f"runs outside the limits: {len(out)}"] + out
open(os.path.join(R, 'results', 'schematic_banks_all_corners.txt'), 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
