"""Post-layout AC test bench: wraps a netlist of the whole amplifier (schematic or Magic extraction of the final layout) in the same test bench as
testbenches/xschem/chipalooza_v2_amp_tb_ac.sch (VDD_A 3.3 V, VDD_D 1.8 V, 100 kOhm / 20 pF load on mid-supply, controls hard-wired) and prints peak gain and the -3 dB corners.
usage: SKY130PR=<pdk clone> python3 pex_tb.py <netlist.spice> <top subckt> <code 0-7> <hp 0-3> <lp 0-3> [corner T vdda vddd]   netlist = file with all .subckt definitions"""
import os, re, subprocess, sys, tempfile, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'v2', 'sim')); import mylib
def run(net, top, code, hp, lp, corner='tt', T=27, vdda=3.3, vddd=1.8, en=1, work=None, nodeset=False, op_only=False):
    work = work or tempfile.mkdtemp(); body = open(net).read()
    body = re.sub(r'(\*\*\.subckt[^\n]*)\n\*\+', r'\1\n+', body)
    body = body.replace('**.subckt', '.subckt').replace('**.ends', '.ends')                  # the xschem netlist has the top level as a commented subckt
    body = re.sub(r"\b(ad|as|pd|ps|nrd|nrs)=expr\('[^']*'\)", '', body)
    ports = re.search(r'^\.subckt ' + top + r' (.*?)(?=\n[^+])', body, re.M | re.S).group(1).replace('\n+', ' ').split()
    bit = lambda v, k: vddd * ((v >> k) & 1); node = {}
    for k in range(3): node[f'gain[{k}]'] = f'g{k}'; 
    ctl = {'gain[0]': bit(code, 0), 'gain[1]': bit(code, 1), 'gain[2]': bit(code, 2), 'hp[0]': bit(hp, 0), 'hp[1]': bit(hp, 1), 'lp[0]': bit(lp, 0), 'lp[1]': bit(lp, 1), 'en': vddd * en}
    nm = lambda p: re.sub(r'\W', '_', p)
    inst = 'Xdut ' + ' '.join('0' if p == 'vss' else nm(p) for p in ports) + ' ' + top + '\n'
    tb = f"* tb\n{mylib.lib(corner)}\n.temp {T}\n.option savecurrents\n" + body + '\n' + inst
    if nodeset: tb += f".nodeset v(tp_bias)={vdda/2}\n"          # only as a fallback: ngspice sometimes settles on a wrong (non-biased) operating point
    tb += f"Vdda vdda 0 {vdda}\nVddd vddd 0 {vddd}\nVin in 0 dc 0 ac 1\n" + ("Cext in cext 1e-06\n" if hp == 0 else "") + f"Vmid vmid 0 {vdda/2}\nRload out vmid 100k\nCload out 0 20p\n"
    for p, v in ctl.items(): tb += f"V{nm(p)} {nm(p)} 0 {v}\n"
    tb += ".control\nop\nprint v(tp_bias) v(out) i(vdda) i(vddd)\nac dec 40 1e4 1e9\nlet gdb=db(v(out)/v(in))\nwrdata ac.txt gdb\nalter Vin ac = 0\nalter Vdda ac = 1\nac dec 40 1e4 1e9\nlet sdb=db(v(out))\nwrdata sup.txt sdb\n.endc\n.end\n"
    if op_only: tb = tb.split('.control')[0] + ('.options rshunt=1e12\n.nodeset v(tp_bias)=0\n' if not en else '') + '.control\nop\nprint v(tp_bias) v(out) i(vdda) i(vddd)\n.endc\n.end\n'      # operating point only (power-down checks); rshunt=1e12 (a few nA in all, negligible) keeps ngspice off a non-physical state with v(tp_bias) above VDD_A
    open(work + '/run.cir', 'w').write(tb); open(work + '/.spiceinit', 'w').write('set ngbehavior=hsa\nset skywaterpdk\noption noinit\n')
    r = subprocess.run(['ngspice', '-b', 'run.cir'], cwd=work, capture_output=True, text=True, timeout=1800)
    bad = [l for l in (r.stdout + r.stderr).split('\n') if re.search(r"can't find|fatal|unknown subckt|no such|singular", l, re.I)]
    if op_only:
        sv = lambda k: float(re.search(k + r'\s*=\s*([-0-9.e+]+)', r.stdout).group(1)) if re.search(k + r'\s*=\s*([-0-9.e+]+)', r.stdout) else np.nan
        return dict(vout=sv(r'v\(out\)'), idda=-sv(r'i\(vdda\)'), iddd=-sv(r'i\(vddd\)'), vtp=sv(r'v\(tp_bias\)'), bad=bad[:3])
    d = np.loadtxt(work + '/ac.txt'); f, g = d[:, 0], d[:, 1]; pk = g.max(); i = g.argmax()
    lo = np.where(g[:i] < pk - 3)[0]; hi = np.where(g[i:] < pk - 3)[0]
    lf = np.log10(f); fl = 10 ** np.interp(pk - 3, [g[lo[-1]], g[lo[-1] + 1]], [lf[lo[-1]], lf[lo[-1] + 1]]) if len(lo) else np.nan
    fh = 10 ** np.interp(pk - 3, [g[i + hi[0]], g[i + hi[0] - 1]], [lf[i + hi[0]], lf[i + hi[0] - 1]]) if len(hi) else np.nan
    ds = np.loadtxt(work + '/sup.txt'); psr = {fx: float(np.interp(np.log10(fx), lf, g - ds[:, 1])) for fx in (1e5, 1e6)}      # PSRR = signal gain - gain from VDD_A to OUT
    sv = lambda k: float(re.search(k + r'\s*=\s*([-0-9.e+]+)', r.stdout).group(1)) if re.search(k + r'\s*=\s*([-0-9.e+]+)', r.stdout) else np.nan
    o = dict(peak=pk, fpk=f[i], fL=fl, fH=fh, vtp=sv(r'v\(tp_bias\)'), idda=-sv(r'i\(vdda\)'), iddd=-sv(r'i\(vddd\)'), bad=bad[:3], psr=psr, f=f, g=g)
    if abs(o['vtp'] - vdda / 2) > 0.5 and not nodeset: return run(net, top, code, hp, lp, corner, T, vdda, vddd, en, None, True)      # wrong operating point: repeat with a nodeset on tp_bias
    o['nodeset'] = nodeset; return o
if __name__ == '__main__':
    net, top = sys.argv[1:3]; code, hp, lp = map(int, sys.argv[3:6]); extra = sys.argv[6:]
    o = run(net, top, code, hp, lp, *(extra[:1] + [float(x) for x in extra[1:]])) if extra else run(net, top, code, hp, lp)
    print('peak %.2f dB at %.3g Hz; fL %.3g Hz; fH %.3g Hz; V(tp_bias) %.3f V; I(vdda) %.3g A; I(vddd) %.3g A; problems %s' % (o['peak'], o['fpk'], o['fL'], o['fH'], o['vtp'], o['idda'], o['iddd'], o['bad'] or 'none'))
