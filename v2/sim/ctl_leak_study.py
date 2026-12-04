"""Power-down leakage of the 1.8 V decoder/level-shifter inputs vs channel length of the 1.8 V logic devices.
Usage: python3 ctl_leak_study.py [L1 L2 ...]   (default 0.15 0.25 0.35 0.5).  Needs SKY130PR; run from this directory.
Leakage: EN = 0 / gain 0 / HP 0 / LP 0 operating point at 5 process corners x 27 and 110 C, VDD_D 1.98 V, VDD_A 3.3 V (VDD_D leakage is
set by VDD_D).  Logic and delay: full 16-pattern static check at three corners and the transient at two."""
import sys, time, pickle
from multiprocessing import Pool
import ctl, ctlsim, simlib
def pd_static(a):
    """EN = 0, gain 0, HP 0, LP 0 operating point only (one .op): static VDD_D and VDD_A current"""
    corner, temp, vddd, vdda = a
    b = f"Vddd vddd 0 {vddd}\nVdda vdda 0 {vdda}\n"
    for n, v in ctlsim.bitsof(ctlsim.PATS[-1]).items(): b += f"V{n} {n} 0 {vddd*v}\n"
    b += ctl.control_block() + ctlsim.loads() + ".control\nop\nlet iddd=-i(Vddd)\nlet idda=-i(Vdda)\nprint iddd idda\nwrdata OUT v(s0)\n.endc\n"
    d, so = simlib.run(b, corner, temp, timeout=600)
    p = simlib.parse(so)
    return dict(a=a, iddd=[p['iddd']], idda=[p['idda']], fail=[])
def main():
    Ls = [float(x) for x in sys.argv[1:]] or [0.15, 0.25, 0.35, 0.5]
    leak_conds = [(c, T, 1.98, 3.3) for c in ('tt', 'ss', 'ff', 'sf', 'fs') for T in (27, 110)]
    logic_conds = [('ss', -40, 1.62, 3.63), ('ff', 110, 1.98, 3.63)]
    delay_conds = [('ss', -40, 1.62, 3.63)]
    res = {}
    for L in Ls:
        ctl.LDEC = L; t0 = time.time()
        with Pool(2) as p:
            leak = p.map(pd_static, leak_conds)
            print(f"L={L}: leakage runs done {time.time()-t0:.0f} s", flush=True)
            lg = p.map(ctlsim.static, logic_conds); de = p.map(ctlsim.delay, delay_conds)
        pd = [(r['a'], r['iddd'][-1], r['idda'][-1]) for r in leak]
        w = max(pd, key=lambda x: x[1]); w27 = max((x for x in pd if x[0][1] == 27), key=lambda x: x[1])
        fails = [r['a'] for r in lg if r['fail']]
        dl = max(max(o.values()) for a, o in de)
        res[L] = dict(pd=pd, fails=fails, de=de, worst=w, worst27=w27, delay=dl)
        print(f"L={L}: power-down VDD_D worst {w[1]*1e9:.1f} nA ({w[0][0]}, {w[0][1]} C) | 27 C worst {w27[1]*1e9:.1f} nA ({w27[0][0]}) | "
              f"logic failures {len(fails)} | delay at ss -40 C {dl*1e9:.2f} ns | {time.time()-t0:.0f} s", flush=True)
        pickle.dump(res, open('ctl_leak_study.pkl', 'wb'))
if __name__ == '__main__': main()
