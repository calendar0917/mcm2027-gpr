"""Does the near-field lobe contain two faces separated by the 10.5 cm wall thickness?"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
P=np.load('scratch/q25_profs.npz'); ys=P['ys']
w=P['wall'].mean(0); m=P['metal'].mean(0); e=P['empty'].mean(0)
d=w-m
mask=(ys>=0.20)&(ys<=0.60)
yy=ys[mask]; dd=d[mask]; ww=w[mask]
# local maxima of the differential and of the wall profile
def peaks(y,r,sep=0.03):
    idx=[i for i in range(2,len(r)-2) if r[i]>=r[i-1] and r[i]>=r[i+1]]
    out=sorted([[float(y[i]),float(r[i])] for i in idx],key=lambda q:-q[1])
    k=[]
    for q in out:
        if all(abs(q[0]-p[0])>sep for p in k): k.append(q)
    return sorted(k)
out=dict(diff_peaks=peaks(yy,dd), wall_peaks=peaks(yy,ww))
for tag,y in (('0.26',0.26),('0.30',0.30),('0.36',0.36),('0.41',0.41),('0.47',0.47)):
    i=int(np.argmin(abs(ys-y)))
    out[tag]=dict(wall=round(float(w[i]),2),metal=round(float(m[i]),2),empty=round(float(e[i]),2),diff=round(float(d[i]),2))
# amplitude ratio expected for front/back faces of a slab: |Gamma01| vs |T01*T10*Gamma12| ~ r*(1-r^2) ; r~0.38 -> 0.33
for r in (1/3,0.382,0.42):
    out.setdefault('slab_model',{})[f'r={r:.3f}']=round(float(r*(1-r*r)),3)
json.dump(out,open('notes/r7-Afaces.json','w'),indent=1)
print(json.dumps(out,indent=1))
