import sys,re,os,json; sys.path.insert(0,'/home/calendar/code/mcm-2027/code')
import numpy as np, pickle
from gload import load_group, FS, ROOT
from q1suppress import normalised
from ranging import plane_delays
from scipy.signal import hilbert
base=pickle.load(open('/home/calendar/code/mcm-2027/scratch/empty_base.pkl','rb'))
ys=np.arange(0.20,1.35,0.005)
def residual_ls(X):
    p=normalised(X); b=base
    z=hilbert(p,axis=1); zb=hilbert(b,axis=1)
    # complex LS scale per channel (null the static background)
    al=(np.vdot(zb[i],z[i])/np.vdot(zb[i],zb[i]) for i in range(64))
    al=np.array([np.vdot(zb[i],z[i])/np.vdot(zb[i],zb[i]) for i in range(64)])
    r=np.abs(z-al[:,None]*zb)
    return r
def profile(r,keep):
    out=np.zeros(len(ys))
    for k,y in enumerate(ys):
        tau,_=plane_delays(y)
        idx=np.clip((tau*FS).astype(int),0,3998); fr=tau*FS-idx
        v=r[np.arange(64),idx]*(1-fr)+r[np.arange(64),idx+1]*fr
        out[k]=v[keep].sum()
    return out
def peaky(s,lo=0.2,hi=1.32):
    m=(ys>=lo)&(ys<=hi); i=np.argmax(s[m]); yy=ys[m]
    if 0<i<len(yy)-1:
        a,b,c=s[m][i-1],s[m][i],s[m][i+1]; den=a-2*b+c
        return yy[i]+(0.5*(a-c)/den if den else 0)*(yy[1]-yy[0])
    return yy[i]
keep=np.ones(64,bool); keep[27]=False
rows=[]
for sub in ['墙体数据','金属板数据']:
    top=f'附件2-测距数据/{sub}'
    for g in sorted(os.listdir(f'{ROOT}/{top}')):
        m=re.search(r'(\d+)cm',g)
        if not m: continue
        d=int(m.group(1))
        X,_=load_group(top,g)
        r=residual_ls(X); s=profile(r,keep)
        rows.append(dict(set=sub,group=g,d=d,y=peaky(s)))
        print(f'{sub} {g:14s} d={d:3d}cm  y={rows[-1]["y"]*100:6.1f}cm',flush=True)
json.dump(rows,open('/home/calendar/code/mcm-2027/scratch/yscan_ls.json','w'),indent=1)
for sub in ['墙体数据','金属板数据']:
    rr=[x for x in rows if x['set']==sub]
    dd=np.array([x['d']/100 for x in rr]); yy=np.array([x['y'] for x in rr])
    A=np.column_stack([np.ones(len(dd)),dd]); sol,*_=np.linalg.lstsq(A,yy,rcond=None)
    res=yy-A@sol
    print(f'{sub}: slope {sol[1]:.3f} offset {sol[0]*100:+.1f}cm corr {np.corrcoef(dd,yy)[0,1]:.3f} rmse {np.sqrt(np.mean(res**2))*100:.1f}cm  max|err| {np.max(np.abs(res))*100:.1f}cm')
