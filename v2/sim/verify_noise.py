"""Noise of the complete v2 amplifier (real decoder, level shifters and switched banks; 100 kohm resistive load and 20 pF as in the specification).
ngspice small-signal noise analysis (.noise, 10 Hz to 100 MHz, 20 points per decade).  The Sky130 poly-resistor model carries no thermal noise in ngspice, so every resistor is an ideal
resistor (v2.IDEAL_RES, as in sims2.py); all transistors keep their thermal and flicker noise models, including the transmission gates of the gain and capacitor banks and the control logic.
  A  input-referred noise density at 100 kHz (specification: 13 to 26 nV/rtHz target, 35 nV/rtHz limit) for all 8 gain codes at 9 PVT corners, plus 1 kHz and 10 kHz densities, the 1/f corner,
     the integrated input-referred noise over 20 Hz to 20 kHz (audio) and over 10 kHz to 1 MHz, and the SNR of a 1 Vpp output over 20 Hz to 20 kHz
  B  who makes the noise: contribution of every device group to the input-referred density at 100 kHz (codes 0, 3, 7 at tt, code 0 at ss 110 C); the power sum must equal the total, and the
     resistor contributions are compared with the closed forms sqrt(4kT*Rin) and sqrt(4kT*Rin^2/Rf)
  C  the switched capacitor banks (typical corner; C2 is the compact table; C3 repeats the three coupling banks at all 8 codes and 9 corners): noise with the on-chip 10 pF / 50 pF coupling capacitors and the 16 pF feedback capacitor against the external-capacitor mode
usage: python3 verify_noise.py [quick]       (about 6 minutes on 2 cores; 'quick' = tt corner only).  Writes ../../results/verify_noise.txt and .json"""
import sys, re, os, json, time, tempfile, subprocess, numpy as np
from multiprocessing import Pool
import mylib, v2, ctlint, verify_common as vc
RIN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rin_design.json')))
v2.IDEAL_RES = True
CORNERS = [('tt', 27, 3.3, 1.8), ('ss', 110, 2.97, 1.62), ('ff', -40, 3.63, 1.98), ('ss', -40, 2.97, 1.62), ('ff', 110, 3.63, 1.98),
           ('sf', 110, 2.97, 1.62), ('fs', -40, 3.63, 1.98), ('sf', -40, 3.63, 1.98), ('fs', 110, 2.97, 1.62)]
if 'quick' in sys.argv: CORNERS = CORNERS[:1]
LIMIT, TARGET_LO, TARGET_HI = 35.0, 13.0, 26.0          # nV/rtHz at 100 kHz (specification)
KB = 1.380649e-23
TRAPZ = getattr(np, "trapezoid", None) or np.trapz    # numpy 2 renamed trapz
def ngspice(body, corner, temp, timeout=900):
    d = tempfile.mkdtemp(dir=os.environ.get('SIMTMP') or None)
    open(os.path.join(d, 't.cir'), 'w').write("* noise\n" + mylib.lib(corner, None) + f".temp {temp}\n" + body.replace('OUT', os.path.join(d, 'out')) + "\n.end\n")
    r = subprocess.run(['ngspice', '-b', os.path.join(d, 't.cir')], capture_output=True, text=True, timeout=timeout)
    return d, r.stdout
def nnet(code, hp, lp, vdd):
    """cross-check netlist: all switch transistors (gain branches, Cc and Cf banks, header, footer) are the real devices, but the decoder and level shifters are replaced by ideal sources at the DC
    levels (0 or VDD_A) they produce."""
    b = v2.netlist(RIN, code, vdd=vdd, cc=1e-6, lp=0, en=1)
    b = re.sub(r"^Cc in a .*\n", '', b, flags=re.M)
    for k, c in enumerate(ctlint.CC, 1): b += f"Ccb{k} cm{k} a {c}\n" + ctlint.tgs(f"xcb{k}", 'in', f"cm{k}", f"h{k}", f"hb{k}", ctlint.SWN, ctlint.SWP)
    for k, c in enumerate(ctlint.CF, 1): b += f"Cfb{k} g fm{k} {c}\n" + ctlint.tgs(f"xfb{k}", f"fm{k}", 'out', f"l{k}", f"lb{k}", ctlint.FWN, ctlint.FWP)
    for k in (1, 2, 3):
        b += f"Vh{k} h{k} 0 {vdd if hp == k else 0}\nVhb{k} hb{k} 0 {0 if hp == k else vdd}\nVl{k} l{k} 0 {vdd if lp == k else 0}\nVlb{k} lb{k} 0 {0 if lp == k else vdd}\n"
    if hp == 0: b += "Cext in a 1e-06\n"
    return b
RSHUNT = ".options rshunt=1e9\n"      # without it ngspice's .noise is wrong (output noise 50 dB too low, AC fine) as soon as the cross-coupled level-shifter latches are in the netlist
def net(code, hp, lp, vdd, vddd, ideal=False):
    return nnet(code, hp, lp, vdd) if ideal else RSHUNT + vc.netlist(code, hp, lp, vdd, vddd)
def spectrum(a):
    code, hp, lp, c = a[:4]; corner, T, vdd, vddd = c
    b = net(code, hp, lp, vdd, vddd, len(a) > 4) + ".control\nop\nnoise v(out) Vin dec 20 10 1e8 1\nsetplot noise1\nwrdata OUT inoise_spectrum onoise_spectrum\n.endc\n"
    d, so = ngspice(b, corner, T)
    x = np.loadtxt(os.path.join(d, 'out')); return dict(a=a, f=x[:, 0], ni=x[:, 1], no=x[:, 3])
def contrib(a):
    """output-referred contribution of every noise source at 100 kHz (two-point noise analysis, raw file parsed)"""
    code, hp, lp, c = a; corner, T, vdd, vddd = c
    b = net(code, hp, lp, vdd, vddd) + ".control\nop\nnoise v(out) Vin lin 2 1e5 1.0001e5 1\nsetplot noise1\nset filetype=ascii\nwrite OUT.raw all\n.endc\n"
    d, so = ngspice(b, corner, T)
    txt = open(os.path.join(d, 'out.raw')).read()
    names = re.findall(r'^\t\d+\t(\S+)\t', txt.split('\nVariables:')[1].split('Values:')[0], re.M)
    vals = txt.split('Values:')[1].split(); n = len(names)
    # ascii raw: for each point the point index, then one line per variable (value, or "re,im" for complex)
    tok = vals; first = [float(t.split(',')[0]) for t in tok[1:1 + n]]
    return dict(a=a, names=names, v=first)
def at(f, y, f0): return float(np.interp(np.log10(f0), np.log10(f), y))
def rms(f, y, f0, f1):
    m = (f >= f0) & (f <= f1); ff = np.concatenate(([f0], f[m], [f1])); yy = np.concatenate(([at(f, y, f0)], y[m], [at(f, y, f1)]))
    return float(np.sqrt(TRAPZ(yy ** 2, ff)))
def fcorner(f, ni):
    floor = at(f, ni, 1e5); i = np.where((f < 1e5) & (ni ** 2 > 2 * floor ** 2))[0]
    return float(f[i[-1]]) if len(i) else float(f[0])
def metrics(r):
    f, ni, no = r['f'], r['ni'], r['no']; g = no / ni; gd = 20 * np.log10(g)
    pk = gd.max(); ok = np.where(gd > pk - 3)[0]
    vin_audio = rms(f, ni, 20, 2e4); vin_mid = rms(f, ni, 1e4, 1e6)
    ipk = int(np.argmax(gd)); fl, fh = float(f[ok[0]]), float(f[ok[-1]])
    vout_audio = rms(f, no, 20, 2e4)
    return dict(gpk=float(pk), n100k=at(f, ni, 1e5) * 1e9, n10k=at(f, ni, 1e4) * 1e9, n1k=at(f, ni, 1e3) * 1e9, g100k=at(f, gd, 1e5), fc=fcorner(f, ni), fH=fh, fL=fl, fpk=float(f[ipk]), npk=float(ni[ipk]) * 1e9, vin_band_uV=rms(f, ni, fl, fh) * 1e6,
                vin_audio_uV=vin_audio * 1e6, vin_mid_uV=vin_mid * 1e6, vout_total_uV=rms(f, no, 10, 1e8) * 1e6, vout_audio_uV=vout_audio * 1e6,
                snr_audio_db=float(20 * np.log10((0.5 / np.sqrt(2)) / vout_audio)))
def group(name, code):
    """device group of a noise vector, or None (not a leaf or a spectrum)"""
    m = re.match(r'onoise_(rrin(\d)|rrf|rload)(_thermal|_1overf)?$', name)
    if m:
        if m.group(3): return None
        if m.group(2) is not None: return 'Rin, selected branch' if int(m.group(2)) == code else 'Rin, other branches'
        return 'Rf' if m.group(1) == 'rrf' else 'load resistor'
    m = re.match(r'onoise\.m\.(x[^.]+)\.[^.]+\.(\w+)$', name)
    if not m or m.group(2) not in ('id', '1overf', 'rd', 'rs', 'rg', 'rbdb', 'rbpb', 'rbpd', 'rbps', 'rbsb', 'igb', 'igd', 'igs', 'ig', 'is', 'ib'): return None
    i = m.group(1)
    if re.match(r'xn_\d+$', i): return 'inverter NMOS'
    if re.match(r'xp_\d+$', i): return 'inverter PMOS'
    t = re.match(r'xt[np]g(\d)$', i)
    if t: return 'gain switch, selected' if int(t.group(1)) == code else 'gain switches, others'
    if re.match(r'xxcb\d[np]_\d+$', i) or re.match(r'xxfb\d[np]_\d+$', i): return 'Cc / Cf bank switches'
    if re.match(r'x(hn|hp)_\d+$', i) or i.startswith('xpd'): return 'enable header, footer, pull-down'
    return 'decoder and level shifters'
def groups(r):
    code = r['a'][0]; v = dict(zip(r['names'], r['v'])); tot = v['onoise_spectrum']; gain = tot / v['inoise_spectrum']
    acc = {}
    for n, x in v.items():
        g = group(n, code)
        if g and x == x: acc[g] = acc.get(g, 0.0) + x ** 2          # a few device terms come out as nan (open terminals); they carry no noise
    s = float(np.sqrt(sum(acc.values())))
    return dict(total=tot / gain * 1e9, gain=gain, sum_check=s / tot, parts={k: float(np.sqrt(x)) / gain * 1e9 for k, x in acc.items()})
def analytic(code, T):
    rin = json.load(open('rin_design.json'))[code]; rf = 100e3; k4 = 4 * KB * (T + 273.15)
    return np.sqrt(k4 * rin) * 1e9, np.sqrt(k4 * rin ** 2 / rf) * 1e9
if __name__ == '__main__':
    t0 = time.time(); os.chdir(os.path.dirname(os.path.abspath(__file__)))
    JA = [(k, 0, 0, c) for c in CORNERS for k in range(8)]
    JB = [(k, 0, 0, CORNERS[0]) for k in (0, 3, 7)] + ([] if 'quick' in sys.argv else [(0, 0, 0, CORNERS[1])])
    JE = [(k, hp, 0, c) for c in (CORNERS[:1] if 'quick' in sys.argv else CORNERS) for hp in (1, 2, 3) for k in range(8)]
    JD = [(k, hp, 0, CORNERS[0], 'ideal') for k, hp in ((0, 0), (7, 0), (0, 3), (7, 3))]
    JC = [(k, hp, lp, CORNERS[0]) for k in (0, 3, 7) for hp, lp in ((0, 0), (1, 0), (2, 0), (3, 0))] + [(k, 0, 3, CORNERS[0]) for k in (0, 7)]
    with Pool(2) as p:
        A = p.map(spectrum, JA); print('A done', round(time.time() - t0), flush=True)
        B = p.map(contrib, JB); print('B done', round(time.time() - t0), flush=True)
        C = p.map(spectrum, JC); print('C done', round(time.time() - t0), flush=True)
        D = p.map(spectrum, JD)
        E = p.map(spectrum, JE); print('E done', round(time.time() - t0), flush=True)
    MA = [dict(a=r['a'], **metrics(r)) for r in A]; MC = [dict(a=r['a'], **metrics(r)) for r in C]; MD = [dict(a=r['a'], **metrics(r)) for r in D]; ME = [dict(a=r['a'], **metrics(r)) for r in E]; GB = [dict(a=r['a'], **groups(r)) for r in B]
    json.dump(dict(A=MA, B=GB, C=MC, D=MD, E=ME), open('../../results/verify_noise.json', 'w'), indent=0, default=float)
    out = ["Noise of the complete v2 amplifier, ngspice .noise, real controls and switches, ideal resistors, 100 kohm / 20 pF load, external-capacitor mode (1 uF), 10 Hz to 100 MHz.", ""]
    out.append("A  input-referred noise, all codes, 9 corners (nV/rtHz; spec target 13 to 26, limit 35 at 100 kHz)")
    out.append("corner | code | gain@100k dB | n@100k | n@10k | n@1k | 1/f corner Hz | fH -3dB MHz | Vin 20Hz-20kHz uV | Vin 10k-1MHz uV | Vout total uVrms | SNR(1 Vpp out, 20Hz-20kHz) dB")
    for m in MA:
        c = m['a'][3]
        out.append(f"{c[0]} {c[1]} C {c[2]} V | {m['a'][0]} | {m['g100k']:.2f} | {m['n100k']:.2f} | {m['n10k']:.2f} | {m['n1k']:.2f} | {m['fc']:.0f} | {m['fH']/1e6:.2f} | {m['vin_audio_uV']:.2f} | {m['vin_mid_uV']:.1f} | {m['vout_total_uV']:.0f} | {m['snr_audio_db']:.1f}")
    nmin = min(MA, key=lambda m: m['n100k']); nmax = max(MA, key=lambda m: m['n100k'])
    out += ["", f"n@100k range {nmin['n100k']:.2f} (code {nmin['a'][0]}, {nmin['a'][3][0]} {nmin['a'][3][1]} C) to {nmax['n100k']:.2f} nV/rtHz (code {nmax['a'][0]}, {nmax['a'][3][0]} {nmax['a'][3][1]} C {nmax['a'][3][2]} V)"]
    tt = [m for m in MA if m['a'][3] == CORNERS[0]]
    out.append("tt, 27 C by code (n@100k): " + ", ".join(f"{m['n100k']:.1f}" for m in sorted(tt, key=lambda m: m['a'][0])) + " nV/rtHz for codes 0..7")
    out.append(f"worst 1/f corner {max(m['fc'] for m in MA):.0f} Hz; worst integrated input-referred noise 20 Hz-20 kHz {max(m['vin_audio_uV'] for m in MA):.2f} uVrms; lowest SNR for 1 Vpp output over 20 Hz-20 kHz {min(m['snr_audio_db'] for m in MA):.1f} dB")
    out += ["", "B  contributions to the input-referred density at 100 kHz (nV/rtHz); power sum / total from ngspice in the last column"]
    for r in GB:
        c = r['a'][3]; code = r['a'][0]; ra, rb = analytic(code, c[1])
        out.append(f"code {code}, {c[0]} {c[1]} C, gain {20*np.log10(r['gain']):.2f} dB: total {r['total']:.2f} | " + ", ".join(f"{k} {v:.2f}" for k, v in sorted(r['parts'].items(), key=lambda t: -t[1])) + f" | sum/total {r['sum_check']:.4f}")
        out.append(f"      closed forms: sqrt(4kT Rin) = {ra:.2f}, Rf referred to the input sqrt(4kT Rin^2/Rf) = {rb:.2f}; ngspice: Rin {r['parts'].get('Rin, selected branch', np.nan):.2f}, Rf {r['parts'].get('Rf', np.nan):.2f}")
    out += ["", "C  switched banks against the external-capacitor mode (tt, 27 C)"]
    out.append("(the 10 pF, 30 pF and 50 pF coupling capacitors put the high-pass corner at or above 100 kHz, so the comparison is made at the frequency of peak gain and over the -3 dB band, not at 100 kHz)")
    out.append("code | HP | LP | peak gain dB | at kHz | n@peak nV/rtHz (HP > 0) | n@100k | fL kHz | fH MHz | Vin over -3 dB band uVrms")
    for m in MC:
        a = m['a']; out.append(f"{a[0]} | {a[1]} | {a[2]} | {m['gpk']:.2f} | {('%.0f' % (m['fpk'] / 1e3)) if a[1] else '-'} | {('%.2f' % m['npk']) if a[1] else '-'} | {m['n100k']:.2f} | {m['fL']/1e3:.1f} | {m['fH']/1e6:.2f} | {m['vin_band_uV']:.1f}")
    out += ["", "C2 input-referred noise versus on-chip coupling bank (tt, 27 C, 3.3 V, low-pass off; HP 0 = bank off, external-capacitor mode with 1 uF; HP 1/2/3 = 10/30/50 pF)",
            "code | bank | gain at 100 kHz dB | n@100k nV/rtHz | peak gain dB | at kHz | n@peak nV/rtHz | fL kHz | fH MHz"]
    BANK = {0: 'off', 1: '10 pF', 2: '30 pF', 3: '50 pF'}
    for m in sorted([x for x in MC if x['a'][2] == 0], key=lambda x: (x['a'][0], x['a'][1])):
        a = m['a']
        if a[1] == 0: out.append(f"{a[0]} | {BANK[a[1]]} | {m['g100k']:.2f} | {m['n100k']:.2f} | {m['gpk']:.2f} | flat | = n@100k (flat band; the highest point of the flat top, {m['fpk']/1e3:.0f} kHz, is in the flicker region: {m['npk']:.1f}) | {m['fL']/1e3:.1f} | {m['fH']/1e6:.2f}")
        else: out.append(f"{a[0]} | {BANK[a[1]]} | {m['g100k']:.2f} | {m['n100k']:.2f} | {m['gpk']:.2f} | {m['fpk']/1e3:.0f} | {m['npk']:.2f} | {m['fL']/1e3:.1f} | {m['fH']/1e6:.2f}")
    out.append("(bank off: external-capacitor mode, the response is flat from the audio band up to fH, so 100 kHz is an in-band point and the 'peak' of a flat top has no meaning; with a bank capacitor 100 kHz can lie on the high-pass slope, so the noise at the gain peak is the like-for-like comparison. The 100 kHz specification applies at the in-band point)")
    out += ["", "C3 coupling banks at all 8 codes and all corners (low-pass off): worst case over the corners of the noise at 100 kHz and at the frequency of peak gain (nV/rtHz; limit 35 at 100 kHz)",
            "bank | code | worst n@100k (corner) | worst n@gain peak (corner) | gain at 100 kHz dB (typical)"]
    for hp in (1, 2, 3):
        for k in range(8):
            S = [m for m in ME if m['a'][1] == hp and m['a'][0] == k]; w = max(S, key=lambda m: m['n100k']); wp = max(S, key=lambda m: m['npk']); t = next(m for m in S if m['a'][3] == CORNERS[0])
            out.append(f"{BANK[hp]} | {k} | {w['n100k']:.1f} ({w['a'][3][0]} {w['a'][3][1]} C {w['a'][3][2]} V) | {wp['npk']:.1f} ({wp['a'][3][0]} {wp['a'][3][1]} C) | {t['g100k']:.2f}")
    for hp in (1, 2, 3):
        S = [m for m in ME if m['a'][1] == hp]; over = [m for m in S if m['n100k'] > LIMIT]
        out.append(f"INFO  {BANK[hp]}: noise at 100 kHz above {LIMIT:.0f} nV/rtHz in {len(over)} of {len(S)} runs" + (f" (codes {sorted({m['a'][0] for m in over})}, worst {max(m['n100k'] for m in S):.1f})" if over else f" (worst {max(m['n100k'] for m in S):.1f})") + f"; noise at the gain peak {min(m['npk'] for m in S):.1f} to {max(m['npk'] for m in S):.1f}, {sum(1 for m in S if m['npk'] > LIMIT)} runs above {LIMIT:.0f}")
    out.append("(INFO lines do not enter the verdict below: 100 kHz lies below the high-pass corner of the on-chip settings, where the gain is low and the input-referred density is correspondingly high; whether the 100 kHz specification applies in the passband for those settings is not decided here)")
    out += ["", "D  cross-check: decoder and level shifters replaced by ideal DC sources (tt, 27 C) against the real ones"]
    out.append("code | HP | n@peak real | n@peak ideal gates | n@100k real | n@100k ideal gates")
    dmax = 0
    for m in MD:
        a = m['a']; r = next(x for x in MC + MA if x['a'][:4] == a[:4] and len(x['a']) == 4) if True else None
        dmax = max(dmax, abs(m['npk'] / r['npk'] - 1)); out.append(f"{a[0]} | {a[1]} | {r['npk']:.3f} | {m['npk']:.3f} | {r['n100k']:.3f} | {m['n100k']:.3f}")
    # verdicts
    ok_ctl = dmax < 0.01; ok_lim = nmax['n100k'] <= LIMIT; ok_sum = all(abs(r['sum_check'] - 1) < 0.02 for r in GB)
    ok_an = all(abs(r['parts']['Rin, selected branch'] / analytic(r['a'][0], r['a'][3][1])[0] - 1) < 0.03 for r in GB)
    ok_rf = all(abs(r['parts']['Rf'] / analytic(r['a'][0], r['a'][3][1])[1] - 1) < 0.25 for r in GB)
    out += ["", f"{'PASS' if ok_lim else 'FAIL'}  input-referred noise at 100 kHz <= {LIMIT:.0f} nV/rtHz at every code and corner (worst {nmax['n100k']:.2f})",
            f"{'PASS' if ok_sum else 'FAIL'}  sum of the contributions equals the ngspice total within 2 %",
            f"{'PASS' if ok_an else 'FAIL'}  Rin contribution equals sqrt(4kT Rin) within 3 %",
            f"{'PASS' if ok_ctl else 'FAIL'}  real decoder and level shifters change the noise by less than 1 % against ideal gate levels (worst {dmax*100:.3f} %)",
            f"{'PASS' if ok_rf else 'FAIL'}  Rf contribution equals sqrt(4kT Rin^2/Rf) within 25 % (closed form assumes infinite loop gain; the deviation grows as the loop gain falls at the high codes)",
            f"time {time.time()-t0:.0f} s", f"TOTAL: {'PASS' if ok_lim and ok_sum and ok_an and ok_rf and ok_ctl else 'FAIL'}"]
    open('../../results/verify_noise.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
