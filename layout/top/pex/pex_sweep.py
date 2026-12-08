"""Post-layout AC sweep over all corners (codes x on-chip banks).  usage: SKY130PR=<pdk> python3 pex_sweep.py "[0,1,2]" "(0,1,2,3,4,5,6,7)"  (corner indices, codes); resumable, writes pex_all_corners.json.
Place in layout/top/pex/.  If a run settles on a non-biased DC point (V(tp_bias) far from VDD_A/2), repeat it with .option rshunt=1e9."""
import os, sys, json, time
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','common')); import pex_tb
R=os.environ.get('REPO',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')); P=R+'/layout/top/pex'; TOP='chipalooza_v2_amp'
NET={'layout + C + wire R':P+'/wrapped_pex_wr.spice'}
CORNERS=[('tt',27,3.3,1.8),('ss',110,2.97,1.62),('ff',-40,3.63,1.98),('ss',-40,2.97,1.62),('ff',110,3.63,1.98),('sf',110,2.97,1.62),('fs',-40,3.63,1.98),('sf',-40,3.63,1.98),('fs',110,2.97,1.62)]
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'pex_all_corners.json'); res=json.load(open(out)) if os.path.exists(out) else {}
idx=eval(sys.argv[1]); codes=eval(sys.argv[2]); t0=time.time()
for ci in idx:
    cor=CORNERS[ci]
    for code in codes:
        for hp in (1,2,3):
            for n,f in NET.items():
                k=f'{n}|{code}|{hp}|{ci}'
                if k in res: continue
                o=pex_tb.run(f,TOP,code,hp,0,*cor); res[k]=dict(peak=o['peak'],fL=o['fL'],fH=o['fH'],vtp=o['vtp'],idda=o['idda'])
        json.dump(res,open(out,'w'))
    print('corner',ci,cor,'done %.0fs'%(time.time()-t0),flush=True)
