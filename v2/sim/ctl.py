"""Chipalooza #4 v2: control decoder (1.8 V domain) and 1.8 V -> 3.3 V level shifters, transistor-level, ngspice.

Decoder: GAIN[2:0] -> 8 one-hot branch selects, HP[1:0] -> 3 one-hot Cc selects (00 = bank off), LP[1:0] -> 3 one-hot Cf selects (00 = none),
EN passes straight through.  Every decoded signal goes through one up-shifter that gives true and complement outputs in the 3.3 V domain.
1.8 V logic uses nfet_01v8/pfet_01v8 (VDD_D only); the shifters use thick-oxide g5v0d10v5 devices, VDD_D for the input inverter and VDD_A for the latch.
"""
import numpy as np, os
LDEC = float(os.environ.get('CTL_L', '0.25'))   # channel length of the 1.8 V logic devices (um): 0.25 limits power-down leakage (0.15 = minimum length: 7.6 uA at 110 C); see results/ctl_leak_study.txt
LS_WN, LS_WP = 4.0, 1.0           # latch pull-down nfet / pull-up pfet (um, L = 0.5)
def inv18(name,a,y,wn=1.0,wp=2.0):
    return (f"Xn{name} {y} {a} 0 0 sky130_fd_pr__nfet_01v8 w={wn} l={LDEC} nf=1\n"
            f"Xp{name} {y} {a} vddd vddd sky130_fd_pr__pfet_01v8 w={wp} l={LDEC} nf=1\n")
def nand18(name,ins,y):
    n=len(ins); s=''
    prev=y
    for i,a in enumerate(ins):
        nxt='0' if i==n-1 else f"{name}_m{i}"
        s+=f"Xn{name}_{i} {prev} {a} {nxt} 0 sky130_fd_pr__nfet_01v8 w={1.0*n} l={LDEC} nf=1\n"
        prev=nxt
    for i,a in enumerate(ins):
        s+=f"Xp{name}_{i} {y} {a} vddd vddd sky130_fd_pr__pfet_01v8 w=1.0 l={LDEC} nf=1\n"
    return s
def mos5(name,kind,d,g,s_,b,W,l=0.5,wmax=16.0):
    n=int(np.ceil(W/wmax-1e-9)); w=W/n
    mod='nfet' if kind=='n' else 'pfet'
    return ''.join(f"X{name}_{i} {d} {g} {s_} {b} sky130_fd_pr__{mod}_g5v0d10v5 w={w:.4f} l={l} nf=1\n" for i in range(n))
def shifter(name,inp,out,outb,wbuf_n=2.0,wbuf_p=4.0):
    """inp: 1.8 V signal.  out = inp, outb = ~inp, both 0..VDD_A."""
    s=inv18(f"{name}i",inp,f"{name}_ib")
    s+=mos5(f"{name}mn1",'n',f"{name}_nb",inp,'0','0',LS_WN)
    s+=mos5(f"{name}mn2",'n',f"{name}_n",f"{name}_ib",'0','0',LS_WN)
    s+=mos5(f"{name}mp1",'p',f"{name}_nb",f"{name}_n",'vdda','vdda',LS_WP)
    s+=mos5(f"{name}mp2",'p',f"{name}_n",f"{name}_nb",'vdda','vdda',LS_WP)
    # output buffers on VDD_A (thick oxide): out = inv(nb), outb = inv(n)
    s+=mos5(f"{name}bn1",'n',out,f"{name}_nb",'0','0',wbuf_n)+mos5(f"{name}bp1",'p',out,f"{name}_nb",'vdda','vdda',wbuf_p)
    s+=mos5(f"{name}bn2",'n',outb,f"{name}_n",'0','0',wbuf_n)+mos5(f"{name}bp2",'p',outb,f"{name}_n",'vdda','vdda',wbuf_p)
    return s
def decoder(gain=('gn0','gn1','gn2'),hp=('hp0','hp1'),lp=('lp0','lp1')):
    """returns netlist text: nodes d_s0..d_s7, d_h1..d_h3, d_l1..d_l3 (1.8 V one-hot decoded)"""
    s=''
    g=list(gain); gb=[f"{x}_b" for x in g]
    for x,xb in zip(g,gb): s+=inv18(f"dg_{x}",x,xb)
    for k in range(8):
        lits=[(g[i] if (k>>i)&1 else gb[i]) for i in range(3)]
        s+=nand18(f"dns{k}",lits,f"dn_s{k}")+inv18(f"dis{k}",f"dn_s{k}",f"d_s{k}")
    for nm,bits in (('h',hp),('l',lp)):
        b=list(bits); bb=[f"{x}_b" for x in b]
        for x,xb in zip(b,bb): s+=inv18(f"d{nm}_{x}",x,xb)
        for k in (1,2,3):
            lits=[(b[i] if (k>>i)&1 else bb[i]) for i in range(2)]
            s+=nand18(f"dn{nm}{k}",lits,f"dn_{nm}{k}")+inv18(f"di{nm}{k}",f"dn_{nm}{k}",f"d_{nm}{k}")
    return s
def control_block():
    """decoder + 15 shifters.  3.3 V outputs: s0..s7 / sb0..sb7 (gain TG gates), h1..h3 / hb1..hb3 (Cc switches),
    l1..l3 / lb1..lb3 (Cf switches), en / enb (header, footer, pull-down).  inputs gn0 gn1 gn2 hp0 hp1 lp0 lp1 en_in (1.8 V)."""
    s=decoder()
    for k in range(8): s+=shifter(f"sh_s{k}",f"d_s{k}",f"s{k}",f"sb{k}")
    for k in (1,2,3):
        s+=shifter(f"sh_h{k}",f"d_h{k}",f"h{k}",f"hb{k}")
        s+=shifter(f"sh_l{k}",f"d_l{k}",f"l{k}",f"lb{k}")
    s+=shifter("sh_en","en_in","en","enb",wbuf_n=8.0,wbuf_p=16.0)
    return s
