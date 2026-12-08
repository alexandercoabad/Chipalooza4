"""Schematic (pre-layout) AC sweep of the four low-pass (feedback capacitor) settings: xschem netlist netlist/schematic/chipalooza_v2_amp.spice, 8 gain codes x LP 0..3 x 9 corners in the required 0 to 110 C range, external-capacitor mode (HP = 0, 1 uF on CEXT), real decoder and level shifters, test bench of pex_tb.py.
usage: SKY130PR=<pdk clone> python3 schem_lp.py <0|1> ; two processes, writes results/schematic_lp_<part>.json (resumable); schem_lp_report.py makes the text."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', '..'); sys.path.insert(0, HERE); import pex_tb
NET = os.path.join(R, 'netlist', 'schematic', 'chipalooza_v2_amp.spice')
CORNERS = [('tt', 27, 3.3, 1.8), ('ss', 110, 2.97, 1.62), ('ff', 110, 3.63, 1.98), ('sf', 110, 2.97, 1.62), ('fs', 110, 2.97, 1.62), ('ss', 0, 2.97, 1.62), ('ff', 0, 3.63, 1.98), ('sf', 0, 3.63, 1.98), ('fs', 0, 3.63, 1.98)]
part = int(sys.argv[1]); out = os.path.join(R, 'results', f'schematic_lp_{part}.json'); res = json.load(open(out)) if os.path.exists(out) else {}
jobs = [(ci, code, lp) for ci in range(len(CORNERS)) for code in range(8) for lp in range(4)][part::2]
for ci, code, lp in jobs:
    k = f'{ci}|{code}|{lp}'
    if k in res: continue
    try: o = pex_tb.run(NET, 'chipalooza_v2_amp', code, 0, lp, *CORNERS[ci]); res[k] = dict(peak=o['peak'], fL=o['fL'], fH=o['fH'], vtp=o['vtp'], idda=o['idda'])
    except Exception: res[k] = None
    json.dump(res, open(out, 'w'))
print('done', len(res))
