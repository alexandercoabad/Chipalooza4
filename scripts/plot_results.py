"""Result plots of the schematic-level verification (docs/plots/). Reads results/*.json and results/ac_curves.json (make plots-data), needs matplotlib.  make plots"""
import json, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import os
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); R=os.path.join(ROOT,'results')+'/'; OUT=os.path.join(ROOT,'docs','plots')+'/'; os.makedirs(OUT,exist_ok=True)
INK='#191919'; INK2='#666666'; GRID='#e6e6e6'
S=['#257de0','#f47230','#00b894','#f2a600']            # categorical slots 1-4 (validated default palette)
def ramp(n):
    a=np.array([0x9c,0xc3,0xf0])/255; b=np.array([0x0b,0x3a,0x78])/255
    return [tuple(a+(b-a)*i/(n-1)) for i in range(n)]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':INK,'axes.labelcolor':INK,'xtick.color':INK2,'ytick.color':INK2,
  'axes.edgecolor':'#bbbbbb','axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':GRID,'grid.linewidth':0.8,'axes.axisbelow':True,
  'lines.linewidth':2,'figure.facecolor':'white','axes.facecolor':'white','savefig.dpi':200})
def foot(fig,t): fig.text(0.01,0.005,t,fontsize=7.5,color=INK2,ha='left',va='bottom')
def lim(ax,y,t,x=None,ha='left',va='bottom'):
    ax.axhline(y,color=INK2,lw=1.2,ls=(0,(5,3))); ax.text(x if x is not None else ax.get_xlim()[0],y,t,fontsize=8.5,color=INK2,ha=ha,va=va)
figs=[]
ac=json.load(open(R+'ac_curves.json'))
def sel(**k): return [r for r in ac if all(r[a]==b for a,b in k.items())]
# 1 gain vs frequency, 8 codes
fig,ax=plt.subplots(figsize=(8,4.8)); cols=ramp(8)
for code in range(8):
    r=sel(tag='ext',code=code,corner='tt')[0]; f=np.array(r['f']); g=np.array(r['g']); ax.semilogx(f,g,color=cols[code])
    ax.text(f[-1]*0.55,g[np.argmin(abs(f-3e6))]+0.2 if False else g[np.argmin(abs(f-1.2e6))],f'code {code}',fontsize=8.5,color=INK,va='bottom',ha='left') if False else None
for code in range(8):
    r=sel(tag='ext',code=code,corner='tt')[0]; f=np.array(r['f']); g=np.array(r['g']); i=np.argmin(abs(f-1.5e4)); ax.text(1.05e4,g[i]+0.35,f'code {code}  {11.5+2*code:.1f} dB',fontsize=8.5,color=INK,ha='left')
ax.set_xlim(1e4,1e8); ax.set_ylim(-10,30); ax.set_xlabel('Frequency (Hz)'); ax.set_ylabel('Gain (dB)')
ax.set_title('Gain vs frequency, 8 gain codes (external coupling capacitor, typical corner)',loc='left',fontsize=11,fontweight='bold')
foot(fig,'Schematic level, full amplifier with real decoder; tt, 27 °C, 3.3 V; 1 µF on CEXT; low-pass off. Source: verify_common.run_ac (ngspice).'); fig.tight_layout(rect=(0,0.03,1,1)); figs.append(('fig1_gain_vs_frequency',fig))
# 2 band settings
fig,axs=plt.subplots(1,2,figsize=(10,4.6),sharey=False)
ax=axs[0]; base=sel(tag='ext',code=3,corner='tt')[0]; series=[('off (external)',base)]+[(f'{n} pF',sel(tag='hp',code=3,hp=h)[0]) for h,n in ((1,10),(2,30),(3,50))]
for (nm,r),c in zip(series,S):
    ax.semilogx(r['f'],r['g'],color=c,label=nm)
ax.set_title('High-pass: coupling bank, code 3',loc='left',fontsize=10.5,fontweight='bold'); ax.set_xlabel('Frequency (Hz)'); ax.set_ylabel('Gain (dB)'); ax.set_xlim(1e4,1e8); ax.set_ylim(-10,22); ax.legend(frameon=False,fontsize=8.5,loc='lower center',ncol=2)
ax=axs[1]; base=sel(tag='ext',code=7,corner='tt')[0]; series=[('off',base)]+[(f'{n} pF',sel(tag='lp',code=7,lp=h)[0]) for h,n in ((1,1),(2,4),(3,16))]
for (nm,r),c in zip(series,S):
    ax.semilogx(r['f'],r['g'],color=c,label=nm)
ax.set_title('Low-pass: feedback-capacitor bank, code 7',loc='left',fontsize=10.5,fontweight='bold'); ax.set_xlabel('Frequency (Hz)'); ax.set_xlim(1e4,1e8); ax.set_ylim(10,27); ax.legend(frameon=False,fontsize=8.5,loc='lower left')
ax.axvline(5e5,color=INK2,lw=1.2,ls=(0,(5,3))); ax.text(5.3e5,26.3,'0.5 MHz limit (widest setting)',fontsize=8.5,color=INK2)
foot(fig,'Schematic level, tt 27 °C 3.3 V, real controls. Low-pass settings 1, 4 and 16 pF shown on the feedback bank.'); fig.tight_layout(rect=(0,0.03,1,1)); figs.append(('fig2_band_settings',fig))
# 3 gain error vs code over corners
vc=[r for r in json.load(open(R+'verify_corners.json')) if r['kind']=='ext' and r['hp']==0 and r['lp']==0]
fig,ax=plt.subplots(figsize=(8,4.6)); codes=range(8)
err={c:[r['g100k']-(11.5+2*c) for r in vc if r['code']==c] for c in codes}
ax.axhspan(-3,2,color='#eef5fd',lw=0); 
lo=[min(err[c]) for c in codes]; hi=[max(err[c]) for c in codes]; tt=[[r['g100k']-(11.5+2*c) for r in vc if r['code']==c and r['corner']=='tt'][0] for c in codes]
ax.fill_between(codes,lo,hi,color=S[0],alpha=0.22,lw=0); ax.plot(codes,tt,color=S[0],marker='o',ms=6,label='typical (tt 27 °C)'); ax.plot(codes,lo,color=S[0],lw=1.2); ax.plot(codes,hi,color=S[0],lw=1.2)
lim(ax,2,'limit +2 dB',x=0.1); lim(ax,-3,'limit −3 dB',x=0.1,va='top')
ax.set_xlabel('Gain code'); ax.set_ylabel('Gain error vs nominal (dB)'); ax.set_ylim(-4,3); ax.set_xlim(-0.3,7.3)
ax.text(3.5,min(lo)-0.35,f'worst case {min(lo):+.2f} to {max(hi):+.2f} dB over 9 corners',ha='center',fontsize=9,color=INK)
ax.set_title('Gain accuracy over process, supply and temperature',loc='left',fontsize=11,fontweight='bold')
foot(fig,'Schematic level; gain at 100 kHz, external-capacitor mode, 9 corners. Band = min to max over corners. Source: results/verify_corners.json.'); fig.tight_layout(rect=(0,0.03,1,1)); figs.append(('fig3_gain_error',fig))
# 4 noise
nz=json.load(open(R+'verify_noise.json'))
A=[r for r in nz['A']]; E=nz['E']
fig,axs=plt.subplots(1,2,figsize=(10,4.6))
ax=axs[0]; ex=[r for r in E if r['a'][1]==0] if any(r['a'][1]==0 for r in E) else None
byc={c:[r['n100k'] for r in A if r['a'][0]==c] for c in codes}
ttn=[[r['n100k'] for r in A if r['a'][0]==c and r['a'][3][0]=='tt'][0] for c in codes]
ax.fill_between(codes,[min(byc[c]) for c in codes],[max(byc[c]) for c in codes],color=S[0],alpha=0.22,lw=0); ax.plot(codes,ttn,color=S[0],marker='o',ms=6); ax.plot(codes,[max(byc[c]) for c in codes],color=S[0],lw=1.2)
lim(ax,35,'limit 35 nV/√Hz',x=3.5); ax.set_ylim(0,40); ax.set_xlim(-0.3,7.3); ax.set_xlabel('Gain code'); ax.set_ylabel('Noise at 100 kHz (nV/√Hz)')
ax.set_title('External-capacitor mode',loc='left',fontsize=10.5,fontweight='bold'); ax.text(0.2,max(byc[0])+1.4,f'worst case {max(max(v) for v in byc.values()):.1f}',fontsize=9,ha='left')
ax=axs[1]
for h,nm,c in ((1,'10 pF',S[0]),(2,'30 pF',S[1]),(3,'50 pF',S[2])):
    w=[max(r['npk'] for r in E if r['a'][0]==cd and r['a'][1]==h) for cd in codes]; ax.plot(codes,w,color=c,marker='o',ms=5,label=nm)
lim(ax,35,'limit 35 nV/√Hz',x=3.5); ax.set_ylim(0,40); ax.set_xlim(-0.3,7.3); ax.set_xlabel('Gain code'); ax.set_ylabel('Worst case, 9 corners (nV/√Hz)')
ax.set_title('On-chip banks, at the peak-gain frequency',loc='left',fontsize=10.5,fontweight='bold'); ax.legend(frameon=False,fontsize=8.5,loc='lower left')
foot(fig,'Schematic level. Left: tt (line), min to max over 9 corners (band). Right: limit evaluated at the peak-gain frequency (organizer clarification of 7 Dec 2026). Source: results/verify_noise.json.'); fig.tight_layout(rect=(0,0.03,1,1)); figs.append(('fig4_noise',fig))
# 5 banks sweep
def load(p): 
    d=json.load(open(R+f'schematic_banks_{p}.json')); return d
D={**load(0),**load(1)}
fig,axs=plt.subplots(1,2,figsize=(10,4.6))
ax=axs[0]
for hp,nm,c in ((1,'10 pF',S[0]),(2,'30 pF',S[1]),(3,'50 pF',S[2])):
    lo=[min(v['peak'] for k,v in D.items() if v and int(k.split('|')[1])==cd and int(k.split('|')[2])==hp) for cd in codes]; ax.plot(codes,lo,color=c,marker='o',ms=5,label=nm)
lim(ax,10.5,'limit 10.5 dB',x=3.6,va='bottom'); ax.set_xlabel('Gain code'); ax.set_ylabel('Lowest peak gain over 13 corners (dB)'); ax.set_xlim(-0.3,7.3)
ax.set_title('Peak gain with an on-chip bank',loc='left',fontsize=10.5,fontweight='bold'); ax.legend(frameon=False,fontsize=8.5,loc='upper left')
ax=axs[1]
for i,(hp,nm,c) in enumerate(((1,'10 pF',S[0]),(2,'30 pF',S[1]),(3,'50 pF',S[2]))):
    v=[x['fL'] for k,x in D.items() if x and int(k.split('|')[2])==hp and x['fL']==x['fL']]; ax.plot([i,i],[min(v)/1e3,max(v)/1e3],color=c,lw=8,solid_capstyle='round'); ax.text(i+0.08,(min(v)*max(v))**0.5/1e3,f'{min(v)/1e3:.0f} to {max(v)/1e3:.0f} kHz',ha='left',va='center',fontsize=9)
ax.set_yscale('log'); ax.axhspan(100,1500,color='#eef5fd',lw=0); lim(ax,100,'limit 100 kHz',x=1.55,va='top'); lim(ax,1500,'limit 1.5 MHz',x=1.55)
ax.set_xticks([0,1,2]); ax.set_xticklabels(['10 pF','30 pF','50 pF']); ax.set_xlim(-0.5,2.5); ax.set_ylim(60,2600); ax.set_ylabel('High-pass corner fL (kHz)')
ax.set_title('High-pass corner range (all codes, 13 corners)',loc='left',fontsize=10.5,fontweight='bold')
foot(fig,'Schematic level, xschem netlist, 312 runs. Source: results/schematic_banks_*.json.'); fig.tight_layout(rect=(0,0.03,1,1)); figs.append(('fig5_coupling_banks',fig))
# 6 monte carlo
mc=json.load(open(R+'verify_mc.json'))
fig,axs=plt.subplots(1,3,figsize=(10,3.8),sharey=True)
for ax,cd in zip(axs,(0,3,7)):
    e=np.array([m[2]-(11.5+2*cd) for m in mc if m[1]==cd]); ax.hist(e*1000,bins=12,color=S[0],edgecolor='white',linewidth=1.5); ax.set_title(f'code {cd}: σ = {np.std(e,ddof=1)*1000:.1f} mdB',loc='left',fontsize=10,fontweight='bold'); ax.set_xlabel('Gain error (mdB)')
axs[0].set_ylabel('Samples (50)')
fig.suptitle('Mismatch Monte Carlo, gain spread (tt, 27 °C)',x=0.01,ha='left',fontsize=11,fontweight='bold'); foot(fig,'Schematic level, 50 samples of per-instance mismatch, external-capacitor mode. Source: results/verify_mc.json. R and C mismatch not included.'); fig.tight_layout(rect=(0,0.03,1,0.95)); figs.append(('fig6_monte_carlo',fig))
# 7 load
cl=json.load(open(R+'verify_cload.json')); A_=cl['A']; C_=cl['C']
if os.path.exists(R+'verify_cload_thd.json'): C_=C_+json.load(open(R+'verify_cload_thd.json'))   # extra load points (make verify-cload-thd)
fig,axs=plt.subplots(1,2,figsize=(10,4.4))
ax=axs[0]
for cd,c,nm in ((0,S[0],'code 0'),(7,S[1],'code 7')):
    for cor in ['tt']:
        r=sorted([x for x in A_ if x['code']==cd and x['corner'][0]=='tt' and x['cl']>=1e-11],key=lambda x:x['cl']); ax.loglog([x['cl']*1e12 for x in r],[x['fH']/1e6 for x in r],color=c,marker='o',ms=5,label=nm)
ax.axhline(0.5,color=INK2,lw=1.2,ls=(0,(5,3))); ax.text(300,0.55,'0.5 MHz',fontsize=8.5,color=INK2); ax.text(0.03,0.02,'at 1 fF load: 38 MHz (both codes)',transform=ax.transAxes,fontsize=8.5,color=INK2); ax.set_xlabel('Load capacitance (pF)'); ax.set_ylabel('Upper corner fH (MHz)'); ax.legend(frameon=False,fontsize=8.5)
ax.set_title('Bandwidth falls with load (tt)',loc='left',fontsize=10.5,fontweight='bold')
ax=axs[1]
for cd,c,nm in ((0,S[0],'code 0'),(7,S[1],'code 7')):
    r=sorted([x for x in C_ if x['code']==cd and x['corner'][0]=='tt'],key=lambda x:x['cl']); ax.semilogx([x['cl']*1e12 for x in r],[x['thd'] for x in r],color=c,marker='o',ms=5,label=nm)
    for x in r: ax.annotate(f"{x['vpp']:.2f} Vpp",(x['cl']*1e12,x['thd']),textcoords='offset points',xytext=(5,7 if cd==7 else -14),fontsize=7.5,color=INK)
lim(ax,-40,'limit −40 dB',x=200,va='bottom'); ax.set_ylim(-66,-38); ax.set_xlabel('Load capacitance (pF)'); ax.set_ylabel('THD of the delivered output (dB)'); ax.legend(frameon=False,fontsize=8.5,loc='upper right',bbox_to_anchor=(1,0.9))
ax.set_title('THD vs load (tt); labels = output swing',loc='left',fontsize=10.5,fontweight='bold')
foot(fig,'Schematic level, typical corner; source: results/verify_cload.json and verify_cload_thd.json. The sine is sized for 1 Vpp without load, so the delivered swing falls with CL (labels).'); fig.tight_layout(rect=(0,0.03,1,1)); figs.append(('fig7_load',fig))
# 8 THD vs load, all codes
D8=list(C_)
if os.path.exists(R+'verify_cload_thd_codes.json'):
    D8+=json.load(open(R+'verify_cload_thd_codes.json'))   # codes 1-6 (make verify-cload-thd-codes)
    fig,axs=plt.subplots(1,2,figsize=(10,4.6)); cols=ramp(8)
    for cd in range(8):
        r=sorted([x for x in D8 if x['code']==cd and x['corner'][0]=='tt' and x['cl']>=1e-11],key=lambda x:x['cl'])
        axs[0].semilogx([x['cl']*1e12 for x in r],[x['thd'] for x in r],color=cols[cd],marker='o',ms=4,label=f'code {cd}')
        axs[1].semilogx([x['vpp'] for x in r],[x['thd'] for x in r],color=cols[cd],marker='o',ms=4)
    axs[0].set_xlabel('Load capacitance (pF)'); axs[0].set_ylabel('THD of the delivered output (dB)'); axs[0].set_title('THD vs load, all codes (tt)',loc='left',fontsize=10.5,fontweight='bold'); axs[0].legend(frameon=False,fontsize=8,ncol=4,loc='upper center',columnspacing=1.0)
    axs[1].set_xlabel('Delivered output swing (Vpp)'); axs[1].set_title('Same points against delivered swing',loc='left',fontsize=10.5,fontweight='bold')
    for a in axs: a.set_ylim(-66,-50)
    foot(fig,'Schematic level, typical corner; source: results/verify_cload.json, verify_cload_thd.json and verify_cload_thd_codes.json. Darker = higher gain code. Limit is -40 dB (off scale).'); fig.tight_layout(rect=(0,0.03,1,1)); figs.append(('fig8_thd_all_codes',fig))
with PdfPages(OUT+'Chipalooza_4_Result_Plots.pdf') as pdf:
    for n,f in figs: f.savefig(OUT+n+'.png'); pdf.savefig(f)
print([n for n,_ in figs])
