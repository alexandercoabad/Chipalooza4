"""Schematic (pre-layout) AC sweep of the on-chip coupling banks: xschem netlist netlist/schematic/chipalooza_v2_amp.spice, 8 codes x 3 banks (10, 30, 50 pF) x 13 corners, low-pass off, real decoder and level shifters, 100 kohm / 20 pF load (test bench of pex_tb.py).
Corners: the 9 of the spec table (tt 27 C, ss 110, ff -40, ss -40, ff 110, sf 110, fs -40, sf -40, fs 110 C) and ss / ff / sf / fs at 0 C (the proposal's required range is 0 to 110 C).
usage: SKY130PR=<pdk clone> python3 schem_banks.py <0|1> ; two processes, writes results/schematic_banks_<part>.json (resumable); schem_banks_report.py makes the text."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', '..'); sys.path.insert(0, HERE); import pex_tb
NET = os.path.join(R, 'netlist', 'schematic', 'chipalooza_v2_amp.spice')
CORNERS = [('tt', 27, 3.3, 1.8), ('ss', 110, 2.97, 1.62), ('ff', -40, 3.63, 1.98), ('ss', -40, 2.97, 1.62), ('ff', 110, 3.63, 1.98), ('sf', 110, 2.97, 1.62), ('fs', -40, 3.63, 1.98), ('sf', -40, 3.63, 1.98), ('fs', 110, 2.97, 1.62),
           ('ss', 0, 2.97, 1.62), ('ff', 0, 3.63, 1.98), ('sf', 0, 3.63, 1.98), ('fs', 0, 3.63, 1.98)]
part = int(sys.argv[1]); out = os.path.join(R, 'results', f'schematic_banks_{part}.json'); res = json.load(open(out)) if os.path.exists(out) else {}
jobs = [(ci, code, hp) for ci in range(len(CORNERS)) for code in range(8) for hp in (1, 2, 3)][part::2]
for ci, code, hp in jobs:
    k = f'{ci}|{code}|{hp}'
    if k in res: continue
    try: o = pex_tb.run(NET, 'chipalooza_v2_amp', code, hp, 0, *CORNERS[ci]); res[k] = dict(peak=o['peak'], fL=o['fL'], fH=o['fH'], vtp=o['vtp'], idda=o['idda'])
    except Exception: res[k] = None
    json.dump(res, open(out, 'w'))
print('done', len(res))
