import sys,re,os; sys.path.insert(0,'/home/calendar/code/mcm-2027/code')
import numpy as np
from gload import load_group, ROOT
FS=4e9
def bp(x):
    Xf=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/FS)
    m=((f>=0.3e9)&(f<=1.7e9)) & (np.abs(f-0.176e9)>0.04e9)
    Xf=Xf*m
    return np.fft.irfft(Xf,len(x))
def acf(x,maxlag=80):
    x=x-x.mean(); n=len(x)
    Xf=np.fft.rfft(x,2*n); p=np.fft.irfft(np.abs(Xf)**2,2*n)[:maxlag+1]
    return p/p[0]
rows=[]
for sub in ['金属板数据','墙体数据']:
    top=f'附件2-测距数据/{sub}'
    for g in sorted(os.listdir(f'{ROOT}/{top}')):
        m=re.search(r'(\d+)cm',g)
        if not m: continue
        d=int(m.group(1))
        X,_=load_group(top,g)
        A=np.array([acf(bp(X[i])) for i in range(64)])
        Amed=np.median(A,axis=0)
        lag=2*d/100/2.998e8*FS     # samples
        lo,hi=int(np.floor(lag))-2,int(np.ceil(lag))+2
        peak=Amed[max(lo,1):hi].max()
        floor=np.median(np.abs(Amed[lo+10:lo+40])) if lo+40<len(Amed) else np.nan
        rows.append((sub,g,d,lag,peak,floor))
        print(f'{sub} {g:16s} d={d:3d} lag={lag:5.2f} ACF@lag={peak:+.3f} floor={floor:.3f} ratio={peak/floor:.1f}',flush=True)
# regression
import numpy as np
for sub in ['金属板数据','墙体数据']:
    r=[x for x in rows if x[0]==sub]
    dd=np.array([x[2] for x in r]); pk=np.array([x[4] for x in r])
    c=np.polyfit(dd,pk,1); print(sub,'slope %.2e/cm  corr %.2f'%(c[0],np.corrcoef(dd,pk)[0,1]))
