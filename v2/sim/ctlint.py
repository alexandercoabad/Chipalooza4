"""Full v2 amplifier driven by the real decoder + level shifters + switched Cc/Cf banks (AC).  Compares with the ideal-control, ideal-capacitor netlist of v2.py.
Usage: python3 ctlint.py"""
import re, json, numpy as np, simlib, v2, ctl, sims2, pickle, time
from multiprocessing import Pool
RIN=json.load(open('rin_design.json'))
CC=[10e-12,30e-12,50e-12]; CF=[1e-12,4e-12,16e-12]
SWN,SWP=32.0,96.0    # Cc bank switch (TG), um. Cap-side placement with 4/12 cost 1.5 dB on the top code (Ron adds to the 3 kohm branch) and with 64/192 still 0.5 dB at 10 pF (off-switch junction capacitance on the virtual ground); input-side 32/96: worst -0.18 dB
FWN,FWP=2.0,6.0      # Cf bank switch (TG)
SW_INPUT_SIDE=True   # Cc switches between 'in' and the capacitor (off-state junction capacitance then sits on the low-impedance input node, not on the virtual ground)
def tgs(name,a,b,en,enb,wn,wp):
    return (ctl.mos5(name+'n','n',a,en,b,'0',wn)+ctl.mos5(name+'p','p',a,enb,b,'vdda',wp))
def amp_with_ctl(code,hp,lp,vdd,vddd,corner_note=''):
    b=v2.netlist(RIN,code,vdd=vdd,cc=1e-6,lp=0,en=1)
    for pat in (r"^Vs\d+ .*\n",r"^Vsb\d+ .*\n",r"^Ven .*\n",r"^Venb .*\n",r"^Cc in a .*\n"):
        b=re.sub(pat,'',b,flags=re.M)
    # coupling bank: each cap in series with a TG, bank output node 'a'
    for k,c in enumerate(CC,1):
        if SW_INPUT_SIDE: b+=f"Ccb{k} cm{k} a {c}\n"+tgs(f"xcb{k}",'in',f"cm{k}",f"h{k}",f"hb{k}",SWN,SWP)
        else: b+=f"Ccb{k} in cm{k} {c}\n"+tgs(f"xcb{k}",f"cm{k}",'a',f"h{k}",f"hb{k}",SWN,SWP)
    # feedback-cap bank across Rf
    for k,c in enumerate(CF,1):
        b+=f"Cfb{k} g fm{k} {c}\n"+tgs(f"xfb{k}",f"fm{k}",'out',f"l{k}",f"lb{k}",FWN,FWP)
    b+=f"Vddd vddd 0 {vddd}\n"
    bits={'gn0':code&1,'gn1':(code>>1)&1,'gn2':(code>>2)&1,'hp0':hp&1,'hp1':(hp>>1)&1,'lp0':lp&1,'lp1':(lp>>1)&1,'en_in':1}
    for n,v in bits.items(): b+=f"V{n} {n} 0 {vddd*v}\n"
    b+=ctl.control_block()
    return b
def job(a):
    code,hp,lp,corner,temp,vdd,vddd=a
    b=amp_with_ctl(code,hp,lp,vdd,vddd)+sims2.AC.format(f0=1e3,f1=1e9)
    d,so=simlib.run(b,corner,temp,timeout=600)
    f=d[:,0]; g=d[:,1]
    # ideal-control reference with ideal caps
    cc=CC[hp-1] if hp else 1e-6; lpi=lp
    r=v2.netlist(RIN,code,vdd=vdd,cc=cc,lp=lpi)+sims2.AC.format(f0=1e3,f1=1e9)
    dr,_=simlib.run(r,corner,temp)
    return (a,f,g,dr[:,1])
def metrics(f,g,ref_mid=None):
    """peak gain and -3 dB points relative to the curve's own peak"""
    pk=g.max(); ok=np.where(g>pk-3)[0]
    return (pk, f[ok[0]] if len(ok) else np.nan, f[ok[-1]] if len(ok) else np.nan)
if __name__=='__main__':
    t0=time.time()
    jobs=[(k,3,0,c,T,va,vd) for (c,T,va,vd) in (('tt',27,3.3,1.8),('ss',110,2.97,1.62),('ff',-40,3.63,1.98),('ss',-40,2.97,1.62),('ff',110,3.63,1.98)) for k in range(8)]
    jobs+=[(k,hp,0,'tt',27,3.3,1.8) for hp in (1,2) for k in (0,7)]+[(k,3,lp,'tt',27,3.3,1.8) for lp in (1,2,3) for k in (0,7)]
    with Pool(2) as p: out=p.map(job,jobs)
    pickle.dump(out,open('ctlint.pkl','wb'))
    print('time',time.time()-t0)
    for (a,f,g,gr) in out:
        code,hp,lp=a[:3]
        m=metrics(f,g,v2.GAIN_TARGETS_DB[code]); mr=metrics(f,gr,v2.GAIN_TARGETS_DB[code])
        print(a,'peak gain %.2f (ideal %.2f) dB | fL %.3g (ideal %.3g) Hz | fH %.3g (ideal %.3g) Hz'%(m[0],mr[0],m[1],mr[1],m[2],mr[2]))
