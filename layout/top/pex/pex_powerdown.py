"""Power-down (EN = 0) operating point of the schematic and of the layout netlist with extracted C + wire R: VDD_A and VDD_D current and the parked output voltage, 9 corners in the required 0 to 110 C range, codes 0 and 7, external-capacitor mode, test bench of pex_tb.py (100 kohm load to mid-supply, 20 pF).
Limits: current at most 1 uA from each supply, output below 10 mV. The operating point uses .options rshunt=1e12 (pex_tb.py, op_only): without it ngspice settles on a non-physical state (v(tp_bias) above VDD_A, 0.3 mA) in some layout runs; 1e12 changes the supply current by a few nA at most.   usage: SKY130PR=<pdk clone> python3 pex_powerdown.py   -> layout/top/pex/pex_powerdown.txt"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', '..'); sys.path.insert(0, os.path.join(R, 'common')); import pex_tb
TOP = 'chipalooza_v2_amp'; NETS = {'schematic': os.path.join(R, '..', 'netlist', 'schematic', 'chipalooza_v2_amp.spice'), 'layout + C + wire R': os.path.join(HERE, 'wrapped_pex_wr.spice')}
CORNERS = [('tt', 27, 3.3, 1.8), ('ss', 110, 2.97, 1.62), ('ff', 110, 3.63, 1.98), ('sf', 110, 2.97, 1.62), ('fs', 110, 2.97, 1.62), ('ss', 0, 2.97, 1.62), ('ff', 0, 3.63, 1.98), ('sf', 0, 3.63, 1.98), ('fs', 0, 3.63, 1.98)]
out = ["Power-down (EN = 0), corners (process, T C, VDD_A, VDD_D): " + str(CORNERS), "Limits: I(VDD_A) and I(VDD_D) at most 1 uA, parked output below 10 mV", ""]
for name, net in NETS.items():
    w = {}
    for c in CORNERS:
        for code in (0, 7):
            try: w[(c, code)] = pex_tb.run(net, TOP, code, 0, 0, *c, en=0, op_only=True)
            except Exception as e: w[(c, code)] = None
    ok = [(k, v) for k, v in w.items() if v]
    ia = max(ok, key=lambda kv: abs(kv[1]['idda'])); idd = max(ok, key=lambda kv: abs(kv[1]['iddd'])); vo = max(ok, key=lambda kv: abs(kv[1]['vout']))
    out.append(f"{name}: {len(ok)} of {len(w)} runs; I(VDD_A) max {abs(ia[1]['idda'])*1e9:.2f} nA (code {ia[0][1]}, {ia[0][0][0]} {ia[0][0][1]}C); I(VDD_D) max {abs(idd[1]['iddd'])*1e9:.2f} nA (code {idd[0][1]}, {idd[0][0][0]} {idd[0][0][1]}C); output max {abs(vo[1]['vout'])*1e3:.2f} mV (code {vo[0][1]}, {vo[0][0][0]} {vo[0][0][1]}C)")
    out.append("  per run (code, corner, T C): " + "; ".join(f"{k[1]} {k[0][0]} {k[0][1]}C: {abs(v['vout'])*1e3:.2f} mV, {abs(v['idda'])*1e9:.1f} nA, {abs(v['iddd'])*1e9:.2f} nA" for k, v in ok))
    out.append("  runs with v(tp_bias) above 0.1 V (non-physical state): " + str(sum(1 for _, v in ok if v['vtp'] > 0.1)))
    out.append("  limits met: " + ('yes' if all(abs(v['idda']) <= 1e-6 and abs(v['iddd']) <= 1e-6 and abs(v['vout']) < 10e-3 for _, v in ok) and len(ok) == len(w) else 'NO'))
open(os.path.join(HERE, 'pex_powerdown.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
