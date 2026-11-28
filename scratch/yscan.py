import sys,re,os,json; sys.path.insert(0,'/home/calendar/code/mcm-2027/code')
import numpy as np, pickle
from gload import load_group, FS, ROOT
from q1suppress import normalised
from ranging import plane_delays
base=pickle.load(open('/home/calendar/code/mcm-2027/scratch/empty_base.pkl','rb'))
ys=np.arange(0.20,1.35,0.005)
def profile(r,keep):
    out=np.zeros(len(ys))
    for k,y in enumerate(ys):
        tau,_=plane_delays(y)
        idx=np.clip((tau*FS).astype(int),0,3998); fr=tau*FS-idx
        v=np.abs(r[np.arange(64),idx]*(1-fr)+r[np.arange(64),idx+1]*fr)
        out[k]=v[keep].sum()
    return out
def peaky(s,lo=0.25,hi=1.3):
    m=(ys>=lo)&(ys<=hi); i=np.argmax(s[m]); yy=ys[m]
    if 0<i<len(yy)-1:
        a,b,c=s[m][i-1],s[m][i],s[m][i+1]; den=a-2*b+c
        return yy[i]+(0.5*(a-c)/den if den else 0)*(yy[1]-yy[0])
    return yy[i]
allk=np.ones(64,bool); allk[27]=False
txrow=np.zeros(64,bool); txrow[24:32]=True; txrow[27]=False
rows=[]
for sub in ['墙体数据','金属板数据']:
    top=f'附件2-测距数据/{sub}'
    for g in sorted(os.listdir(f'{ROOT}/{top}')):
        m=re.search(r'(\d+)cm',g)
        if not m: continue
        d=int(m.group(1))
        X,_=load_group(top,g)
        r=np.abs(normalised(X)-base)
        s_all=profile(r,allk); s_tx=profile(r,txrow)
        rows.append(dict(set=sub,group=g,d=d,y_all=peaky(s_all),y_tx=peaky(s_tx),
                         c_all=float(s_all.max()/np.median(s_all)),c_tx=float(s_tx.max()/np.median(s_tx))))
        print(f'{sub} {g:14s} d={d:3d}cm  y_all={rows[-1]["y_all"]*100:6.1f}  y_tx={rows[-1]["y_tx"]*100:6.1f}',flush=True)
json.dump(rows,open('/home/calendar/code/mcm-2027/scratch/yscan.json','w'),indent=1)
for sub in ['墙体数据','金属板数据']:
    for key in ['y_all','y_tx']:
        rr=[x for x in rows if x['set']==sub]
        dd=np.array([x['d']/100 for x in rr]); yy=np.array([x[key] for x in rr])
        A=np.column_stack([np.ones(len(dd)),dd]); sol,*_=np.linalg.lstsq(A,yy,rcond=None)
        res=yy-A@sol
        print(f'{sub} {key}: slope {sol[1]:.3f} (1.0 ideal)  offset {sol[0]*100:+.1f}cm  corr {np.corrcoef(dd,yy)[0,1]:.3f}  rmse {np.sqrt(np.mean(res**2))*100:.1f}cm')
