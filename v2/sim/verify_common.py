"""Shared helpers of the verify_*.py scripts: the complete v2 amplifier (core, switched Cc/Cf banks, real 1.8 V decoder and 1.8 V -> 3.3 V level shifters),
one ngspice run per configuration, and the -3 dB corner extraction.  Run the scripts from this directory (needs .spiceinit and SKY130PR)."""
import re, numpy as np, simlib, ctlint, v2
GN = v2.GAIN_TARGETS_DB
AC_F0, AC_F1, AC_PTS = 1e4, 1e8, 40            # AC grid: 10 kHz to 100 MHz, 40 points per decade

def netlist(code, hp, lp, vdd, vddd, en=1, cext=1e-6):
    """hp = 0: on-chip coupling bank off, the external capacitor on CEXT is modelled by cext (default 1 uF); hp = 1..3: 10/30/50 pF on-chip."""
    b = ctlint.amp_with_ctl(code, hp, lp, vdd, vddd)
    if not en: b = re.sub(r'^Ven_in en_in 0 .*$', 'Ven_in en_in 0 0', b, flags=re.M)
    if hp == 0: b += f"Cext in a {cext}\n"
    return b

AC = f""".control
op
print v(g) v(out) i(vdda) i(vddd)
ac dec {AC_PTS} {AC_F0} {AC_F1}
let gdb=db(v(out)/v(in))
let zin=mag(v(in)/i(vin))
wrdata OUT gdb zin
.endc
"""
def run_ac(code, hp, lp, corner, temp, vdd, vddd, en=1):
    """-> dict(f, g_db, zin, vg, vout, idda, iddd)"""
    d, so = simlib.run(netlist(code, hp, lp, vdd, vddd, en) + AC, corner, temp, timeout=900)
    p = simlib.parse(so)
    return dict(f=d[:, 0], g=d[:, 1], zin=d[:, 3], vg=p.get('v(g)'), vout=p.get('v(out)'), idda=-p.get('i(vdda)', np.nan), iddd=-p.get('i(vddd)', np.nan))

def at(f, y, f0):
    return float(np.interp(np.log10(f0), np.log10(f), y))
def corners_3db(f, g):
    """-3 dB points relative to the curve's own peak, log-frequency interpolation; nan if the curve does not fall 3 dB on that side"""
    i = int(np.argmax(g)); pk = g[i]; lf = np.log10(f)
    fl = fh = np.nan
    lo = np.where(g[:i] < pk - 3)[0]
    if len(lo): j = lo[-1]; fl = 10 ** np.interp(pk - 3, [g[j], g[j + 1]], [lf[j], lf[j + 1]])
    hi = np.where(g[i:] < pk - 3)[0]
    if len(hi): j = i + hi[0]; fh = 10 ** np.interp(pk - 3, [g[j], g[j - 1]], [lf[j], lf[j - 1]])
    return pk, fl, fh
