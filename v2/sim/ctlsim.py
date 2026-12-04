"""Control block (ctl.py) check over corners: (1) DC truth table of all 15 control patterns, logic levels and static supply currents;
(2) a short transient for input-to-output delay.  Usage: python3 ctlsim.py [quick]"""
import numpy as np, simlib, ctl, v2, pickle, time, sys, re
from multiprocessing import Pool
PATS=[(k,0,0,1) for k in range(8)]+[(0,h,0,1) for h in (1,2,3)]+[(0,0,l,1) for l in (1,2,3)]+[(0,0,0,0)]
def bitsof(p):
    g,h,l,e=p
    return {'gn0':g&1,'gn1':(g>>1)&1,'gn2':(g>>2)&1,'hp0':h&1,'hp1':(h>>1)&1,'lp0':l&1,'lp1':(l>>1)&1,'en_in':e}
def loads():
    s=''
    for k in range(8):
        sc=v2.TG_SCALE[k]   # real gate load of the branch TG (16/48 um on codes 6 and 7)
        s+=f"Xls{k} 0 s{k} 0 0 sky130_fd_pr__nfet_g5v0d10v5 w={8*sc} l=0.5 nf=1\nXlsb{k} vdda sb{k} vdda vdda sky130_fd_pr__pfet_g5v0d10v5 w={24*sc} l=0.5 nf=1\n"
    for k in (1,2,3):
        s+=f"Xlh{k} 0 h{k} 0 0 sky130_fd_pr__nfet_g5v0d10v5 w=4 l=0.5 nf=1\nXlhb{k} vdda hb{k} vdda vdda sky130_fd_pr__pfet_g5v0d10v5 w=12 l=0.5 nf=1\n"
        s+=f"Xll{k} 0 l{k} 0 0 sky130_fd_pr__nfet_g5v0d10v5 w=2 l=0.5 nf=1\nXllb{k} vdda lb{k} vdda vdda sky130_fd_pr__pfet_g5v0d10v5 w=6 l=0.5 nf=1\n"
    s+=ctl.mos5("len",'n','0','en','0','0',100.0)+ctl.mos5("lenb",'p','vdda','enb','vdda','vdda',300.0)
    s+="Xlpd 0 enb 0 0 sky130_fd_pr__nfet_g5v0d10v5 w=5 l=0.5 nf=1\n"
    return s
NODES=[f"s{k}" for k in range(8)]+[f"sb{k}" for k in range(8)]+[f"h{k}" for k in (1,2,3)]+[f"hb{k}" for k in (1,2,3)]+[f"l{k}" for k in (1,2,3)]+[f"lb{k}" for k in (1,2,3)]+["en","enb"]
def expected(p):
    g,h,l,e=p; d={}
    for k in range(8): d[f"s{k}"]=int(k==g); d[f"sb{k}"]=1-int(k==g)
    for k in (1,2,3):
        d[f"h{k}"]=int(k==h); d[f"hb{k}"]=1-int(k==h); d[f"l{k}"]=int(k==l); d[f"lb{k}"]=1-int(k==l)
    d["en"]=e; d["enb"]=1-e
    return d
def static(a):
    corner,temp,vddd,vdda=a
    b=f"Vddd vddd 0 {vddd}\nVdda vdda 0 {vdda}\n"
    for n,v in bitsof(PATS[0]).items(): b+=f"V{n} {n} 0 {vddd*v}\n"
    b+=ctl.control_block()+loads()
    c=".control\n"
    for i,p in enumerate(PATS):
        for n,v in bitsof(p).items(): c+=f"alter V{n} dc = {vddd*v}\n"
        c+="op\n"+f"echo PAT {i}\n"+"".join("print "+" ".join(f"v({n})" for n in NODES[j:j+8])+"\n" for j in range(0,len(NODES),8))+"let iddd=-i(Vddd)\nlet idda=-i(Vdda)\nprint iddd idda\n"
    c+="wrdata OUT v(s0)\n.endc\n"
    d,so=simlib.run(b+c,corner,temp,timeout=600)
    pats=so.split('PAT ')[1:]
    res=dict(a=a,fail=[],hi=[],lo=[],iddd=[],idda=[])
    for i,blk in enumerate(pats):
        vals={}
        for l in blk.splitlines():
            m=re.match(r'\s*(\S+)\s*=\s*(\S+)',l)
            if m:
                try: vals[m.group(1).lower()]=float(m.group(2))
                except: pass
        exp=expected(PATS[i])
        for n in NODES:
            v=vals.get(f"v({n})")
            if v is None: res['fail'].append((i,n,'missing')); continue
            if exp[n]==1:
                res['hi'].append(v)
                if v<0.99*vdda: res['fail'].append((i,n,v))
            else:
                res['lo'].append(v)
                if v>0.01*vdda: res['fail'].append((i,n,v))
        res['iddd'].append(vals.get('iddd',np.nan)); res['idda'].append(vals.get('idda',np.nan))
    return res
def delay(a):
    """gain code 0 -> 7 at 0.1 us, EN 1 -> 0 at 0.6 us, then EN 0 -> 1 and HP 0 -> 3 at 1.1 us"""
    corner,temp,vddd,vdda=a
    TR=1e-9
    def pw(vals,t0s): 
        pts=f"0 {vals[0]*vddd}"
        for v0,v1,t in zip(vals[:-1],vals[1:],t0s): pts+=f" {t} {v0*vddd} {t+TR} {v1*vddd}"
        return f"pwl({pts})"
    b=f"Vddd vddd 0 {vddd}\nVdda vdda 0 {vdda}\n"
    for n in ('gn0','gn1','gn2'): b+=f"V{n} {n} 0 {pw([0,1],[0.1e-6])}\n"
    b+=f"Ven_in en_in 0 {pw([1,0,1],[0.6e-6,1.1e-6])}\n"
    b+=f"Vhp0 hp0 0 {pw([0,1],[1.1e-6])}\nVhp1 hp1 0 {pw([0,1],[1.1e-6])}\nVlp0 lp0 0 0\nVlp1 lp1 0 0\n"
    b+=ctl.control_block()+loads()
    watch=['s0','s7','sb0','sb7','en','enb','h3','hb3']
    b+=f".control\ntran 1n 1.5u\nwrdata OUT {' '.join('v('+n+')' for n in watch)}\n.endc\n"
    d,so=simlib.run(b,corner,temp,timeout=600)
    t=d[:,0]; V=d[:,1::2]
    ev={'s7':(0.1e-6,1),'s0':(0.1e-6,0),'sb7':(0.1e-6,0),'sb0':(0.1e-6,1),'en':(0.6e-6,0),'enb':(0.6e-6,1),'h3':(1.1e-6,1),'hb3':(1.1e-6,0)}
    out={}
    for j,n in enumerate(watch):
        t0,tgt=ev[n]; i0=np.searchsorted(t,t0); i1=np.searchsorted(t,t0+0.45e-6)
        seg=V[i0:i1,j]; tt=t[i0:i1]
        cr=np.where((seg>0.5*vdda) if tgt==1 else (seg<0.5*vdda))[0]
        out[n]=tt[cr[0]]-t0 if len(cr) else np.inf
    # glitch check on the signals that should stay put: s0 must not pulse high while gain code is 0 -> 7 etc. report min/max of sb0.. skip
    return (a,out)
def conds_list():
    cs=[]
    for c in ('tt','ss','ff','sf','fs'):
        for T in (-40,27,110):
            for vd,va in ((1.62,3.63),(1.8,3.3),(1.98,2.97)):
                cs.append((c,T,vd,va))
    for c in ('ss','ff'):
        for T in (-40,110):
            for vd,va in ((1.62,2.97),(1.98,3.63)): cs.append((c,T,vd,va))
    return cs
if __name__=='__main__':
    t0=time.time(); conds=conds_list()
    if len(sys.argv)>1 and sys.argv[1]=='quick': conds=[('ss',-40,1.62,3.63),('tt',27,1.8,3.3),('ff',110,1.98,3.63)]
    with Pool(2) as p:
        st=p.map(static,conds); print('static done',time.time()-t0,flush=True)
        dconds=[c for c in conds if c[0] in ('tt','ss','ff') and (c[2],c[3]) in ((1.62,3.63),(1.98,2.97),(1.8,3.3))]
        de=p.map(delay,dconds)
    pickle.dump((st,de),open('ctl_res.pkl','wb'))
    nf=[r for r in st if r['fail']]
    print('conditions',len(st),'with logic failures',len(nf),'time',round(time.time()-t0))
    for r in nf: print(r['a'],r['fail'][:3])
    print('min logic-high %.4f x VDD_A worst'%min(min(r['hi'])/r['a'][3] for r in st),' max logic-low %.4f V'%max(max(r['lo']) for r in st))
    print('static Iddd max nA %.1f  Idda max nA %.1f'%(max(max(r['iddd']) for r in st)*1e9,max(max(r['idda']) for r in st)*1e9))
    dl=[max(o.values()) for a,o in de]; dm=[min(o.values()) for a,o in de]
    print('delay (50%% VDD_A, input edge to output) min %.2f ns max %.2f ns'%(min(dm)*1e9,max(dl)*1e9))
