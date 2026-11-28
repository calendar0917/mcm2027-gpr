import sys,re,os; sys.path.insert(0,'/home/calendar/code/mcm-2027/code')
import numpy as np, pickle
from gload import load_group, FS, ROOT
from q1suppress import normalised
base=pickle.load(open('/home/calendar/code/mcm-2027/scratch/empty_base.pkl','rb'))
t=np.arange(4000)/FS
res={}
for sub in ['墙体数据','金属板数据']:
    top=f'附件2-测距数据/{sub}'
    rows=[]
    for g in sorted(os.listdir(f'{ROOT}/{top}')):
        m=re.search(r'(\d+)cm',g)
        if not m: continue
        d=int(m.group(1))/100
        X,_=load_group(top,g)
        r=np.abs(normalised(X)-base)
        te=2*d/2.998e8
        win=(t>te-0.75e-9)&(t<te+0.75e-9)
        ctrl=((t>te+2e-9)&(t<te+6e-9))
        e_t=r[:,win].max(axis=1); e_c=np.median(r[:,ctrl],axis=1)
        rows.append((d,e_t,e_c,r[:,win].max(axis=1)))
    # per-group ratio (median over channels), background level
    ratios=[np.median(et/np.maximum(ec,1e-9)) for d,et,ec,_ in rows]
    print(sub,'signal/control ratio per group: med %.2f  min %.2f  max %.2f'%(np.median(ratios),min(ratios),max(ratios)))
    for (d,et,ec,_),rr in zip(rows,ratios):
        pass
    res[sub]=rows
# stronger test: cross-group coherence of the residual at the predicted delay
for sub in ['墙体数据','金属板数据']:
    rows=res[sub]
    # count channels whose residual peak in [te-1.5ns, te+1.5ns] is a local max
    frac=[]
    for d,et,ec,prof in rows:
        frac.append(np.mean(prof>0.5*prof.max()))
    print(sub,'frac channels with peak in echo window: %.2f'%np.mean(frac))
