"""Schematic vs layout without parasitics vs layout with extracted parasitics (C to substrate + coupling C; wire R not extracted).  usage: python3 pex_run.py -> layout/top/pex/pex_results.txt"""
import os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import pex_tb
R = os.path.join(HERE, '..', '..'); P = os.path.join(R, 'layout', 'top', 'pex'); TOP = 'chipalooza_v2_amp'
NET = [('schematic', os.path.join(R, 'netlist', 'schematic', TOP + '.spice')), ('layout, no parasitics', os.path.join(P, TOP + '_nopar.spice')), ('layout + parasitic C', os.path.join(P, 'wrapped_pex.spice')), ('layout + C + wire R', os.path.join(P, 'wrapped_pex_wr.spice'))]
CFG = [(k, 3, 0, 'tt', 27, 3.3, 1.8) for k in range(8)] + [(7, 1, 0, 'tt', 27, 3.3, 1.8), (7, 2, 0, 'tt', 27, 3.3, 1.8)] + [(7, 3, l, 'tt', 27, 3.3, 1.8) for l in (1, 2, 3)] \
      + [(7, 3, 0, 'ss', 110, 2.97, 1.62), (7, 3, 0, 'ff', -40, 3.63, 1.98), (0, 3, 0, 'ss', 110, 2.97, 1.62), (0, 3, 0, 'ff', -40, 3.63, 1.98)]
out = ["Post-layout AC test (same test bench as testbenches/xschem/chipalooza_v2_amp_tb_ac.sch: 100 kohm / 20 pF load, ideal controls)", "layout + parasitic C = Magic extraction of the final top GDS source, hierarchical, C to substrate and coupling C above 0.05 fF; wire resistance NOT extracted", ""]
out.append('config (code, HP, LP, corner, T, VDD_A, VDD_D) | netlist | peak dB | fL kHz | fH MHz | V(tp_bias) | I(VDD_A) mA | PSRR 100k / 1M dB')
worst = {'peak': 0, 'fL': 0, 'fH': 0}
for c in CFG:
    row = {}
    for n, f in NET:
        o = pex_tb.run(f, TOP, c[0], c[1], c[2], c[3], c[4], c[5], c[6]); row[n] = o
        out.append(f"{c} | {n} | {o['peak']:.2f} | {o['fL']/1e3:.0f} | {o['fH']/1e6:.2f} | {o['vtp']:.3f} | {o['idda']*1e3:.3f} | {o['psr'][1e5]:.1f} / {o['psr'][1e6]:.1f}" + (f" | PROBLEMS {o['bad']}" if o['bad'] else ''))
    s, p = row['schematic'], row['layout + parasitic C']
    worst['peak'] = max(worst['peak'], abs(p['peak'] - s['peak'])); worst['fL'] = max(worst['fL'], abs(p['fL'] / s['fL'] - 1)); worst['fH'] = max(worst['fH'], abs(p['fH'] / s['fH'] - 1))
    w = row['layout + C + wire R']; out.append(f"   wire R vs schematic: peak {w['peak']-s['peak']:+.2f} dB, fL {(w['fL']/s['fL']-1)*100:+.1f} %, fH {(w['fH']/s['fH']-1)*100:+.1f} %"); worst.setdefault('wr', [0, 0, 0]); worst['wr'] = [max(worst['wr'][0], abs(w['peak']-s['peak'])), max(worst['wr'][1], abs(w['fL']/s['fL']-1)), max(worst['wr'][2], abs(w['fH']/s['fH']-1))]
    print(out[-1], flush=True)
out += ['', f"worst difference layout + C + wire R vs schematic: peak gain {worst['wr'][0]:.2f} dB, fL {worst['wr'][1]*100:.1f} %, fH {worst['wr'][2]*100:.1f} %"]
out += ['', f"worst difference layout+parasitics vs schematic: peak gain {worst['peak']:.2f} dB, fL {worst['fL']*100:.1f} %, fH {worst['fH']*100:.1f} %"]
open(os.path.join(P, 'pex_results.txt'), 'w').write('\n'.join(out) + '\n'); print(out[-1])
