"""Post-layout AC sweep of the on-chip coupling banks at 0 C (ss, ff, sf, fs): layout + C + wire R, 8 codes x 3 banks x 4 corners, low-pass off, two processes.  usage: SKY130PR=<pdk> python3 pex_sweep_0c.py <repo root> <0|1>  (the two halves of the job list); writes <repo root>/zero_<part>.json"""
import os, sys, json, time
R = sys.argv[1]; part = int(sys.argv[2]); sys.path.insert(0, R + '/layout/common'); import pex_tb
P = R + '/layout/top/pex'; TOP = 'chipalooza_v2_amp'; NETF = P + '/wrapped_pex_wr.spice'
# the proposal's required range is 0 to 110 C (-40 C only extra): process x supply x 0/27/110 C
CORNERS = [('tt', 27, 3.3, 1.8), ('ss', 110, 2.97, 1.62), ('ff', 0, 3.63, 1.98), ('ss', 0, 2.97, 1.62), ('ff', 110, 3.63, 1.98), ('sf', 110, 2.97, 1.62), ('fs', 0, 3.63, 1.98), ('sf', 0, 3.63, 1.98), ('fs', 110, 2.97, 1.62)]
out = f'{R}/zero_{part}.json'; res = {}
jobs = []
for ci, cor in enumerate(CORNERS):
    for code in range(8):
        for hp in ((0, 1, 2, 3) if cor[1] == 0 else (0,)):
            jobs.append((ci, code, hp))
jobs = jobs[part::2]
for ci, code, hp in jobs:
    try:
        o = pex_tb.run(NETF, TOP, code, hp, 0, *CORNERS[ci]); res[f'{ci}|{code}|{hp}'] = dict(peak=o['peak'], fL=o['fL'], fH=o['fH'], vtp=o['vtp'], idda=o['idda'])
    except Exception as e: res[f'{ci}|{code}|{hp}'] = None
    json.dump(res, open(out, 'w'))
print('done', len(res))
