"""AC curves of the full amplifier for the plots: 8 codes at 3 corners (external capacitor), the coupling bank (10/30/50 pF) at codes 0, 3, 7 and the low-pass bank at codes 0, 7, tt 27 C.
Run from v2/sim (make plots-data, needs the PDK, about 1.5 minutes); writes results/ac_curves.json."""
import sys, json, numpy as np
sys.path.insert(0,'.')   # run from v2/sim (make plots-data)
import verify_common as vc
C={'tt':('tt',27,3.3,1.8),'ss110':('ss',110,2.97,1.62),'ff-40':('ff',-40,3.63,1.98)}
out=[]
def go(tag,code,hp,lp,c):
    r=vc.run_ac(code,hp,lp,*C[c]); out.append(dict(tag=tag,code=code,hp=hp,lp=lp,corner=c,f=r['f'].tolist(),g=r['g'].tolist()))
for c in C:
    for code in range(8): go('ext',code,0,0,c)
for hp in (1,2,3):
    for code in (0,3,7): go('hp',code,hp,0,'tt')
for lp in (1,2,3):
    for code in (0,7): go('lp',code,0,lp,'tt')
json.dump(out,open('../../results/ac_curves.json','w'))
print(len(out))
