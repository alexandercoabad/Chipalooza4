"""Supply rejection of the v2 amplifier (pre-layout, ideal supply, no board decoupling).
Supply-to-output gain Gsup(f) = v(out)/v(VDD_A) with the input AC grounded; signal gain Gsig(f) = v(out)/v(in);
PSRR(f) = Gsig - Gsup in dB (positive = the supply ripple is attenuated relative to the signal; 0 dB = ripple appears at the output like a signal).
The control lines that are at VDD_A (TG gates of the selected branch, enable) follow the ripple as they do behind the level shifters.
Usage: python3 psrr.py     writes psrr_res.pkl, prints a table"""
import json, re, numpy as np, simlib, v2, pickle, time, sys
from multiprocessing import Pool
RIN=json.load(open('rin_design.json'))
FREQS=[100,1e3,1e4,1e5,1e6,1e7]
def follow(b):
    b=re.sub(r"^(Vs\d+) (s\d+) 0 [0-9.]+$",lambda m: f"{m.group(1)} {m.group(2)} vdda 0" if False else m.group(0),b,flags=re.M)
    out=[]
    for l in b.splitlines():
        m=re.match(r"^(Vs|Vsb|Ven|Venb)(\d*) (\S+) 0 ([0-9.]+)$",l)
        if m and float(m.group(4))>1.0: l=f"{m.group(1)}{m.group(2)} {m.group(3)} vdda 0"   # high level = VDD_A
        out.append(l)
    return "\n".join(out)+"\n"
def job(a):
    code,corner,T,vdd=a
    out={}
    for kind in ('sig','sup'):
        b=v2.netlist(RIN,code,vdd=vdd,cc=1e-6,lp=0,en=1,ain=('dc 0 ac 1' if kind=='sig' else 'dc 0 ac 0'))
        b=follow(b)
        if kind=='sup': b=b.replace(f"Vdda vdda 0 {vdd}",f"Vdda vdda 0 dc {vdd} ac 1")
        b+=""".control
op
ac dec 20 10 1e8
let m=db(v(out))
wrdata OUT m
.endc
"""
        d,so=simlib.run(b,corner,T)
        out[kind]=(d[:,0],d[:,1])
    f=out['sig'][0]
    res=[]
    for fx in FREQS:
        i=np.argmin(abs(f-fx)); res.append((fx,out['sig'][1][i],out['sup'][1][i]))
    return (a,res)
def tran_check(a):
    code,corner,T,vdd,fr,amp=a
    b=v2.netlist(RIN,code,vdd=vdd,cc=1e-6,lp=0,en=1,ain='dc 0')
    b=follow(b); b=b.replace(f"Vdda vdda 0 {vdd}",f"Vdda vdda 0 sin({vdd} {amp} {fr})")
    per=1/fr
    b+=f""".control
tran {per/100} {40*per}
wrdata OUT v(out)
.endc
"""
    d,so=simlib.run(b,corner,T,timeout=900)
    t=d[:,0]; v=d[:,1]; sel=t>30*per
    return (a,(v[sel].max()-v[sel].min())/2)
if __name__=='__main__':
    t0=time.time()
    conds=[('tt',27,3.3),('ss',110,2.97),('ff',-40,3.63),('tt',110,3.3),('sf',110,2.97),('fs',-40,3.63)]
    jobs=[(c,)+x for x in conds for c in (0,3,7)]
    with Pool(2) as p: out=p.map(job,jobs)
    pickle.dump(out,open('psrr_res.pkl','wb'))
    print('time',round(time.time()-t0),'s')
    print('(code, corner, T, VDD_A): freq Hz: signal gain dB | supply-to-output dB | PSRR dB')
    for a,res in out:
        print(a); print('   '+'  '.join(f"{fx:>7.0f}: {s:6.2f} {u:7.2f} {s-u:6.2f}" for fx,s,u in res))
    worst=min((s-u,a,fx) for a,res in out for fx,s,u in res)
    print('lowest PSRR %.2f dB at'%worst[0],worst[1],'%g Hz'%worst[2])
