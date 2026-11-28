import sys,re,os; sys.path.insert(0,'/home/calendar/code/mcm-2027/code')
import numpy as np
from gload import load_group, ref_lfm, FS, ROOT
NP=4000; s=ref_lfm(NP)
def comp(x):
    n=8000
    pc=np.fft.irfft(np.fft.rfft(x,n)*np.conj(np.fft.rfft(s,n)),n)
    pc=np.fft.fftshift(pc); t=(np.arange(n)-n//2)/FS
    return t,np.abs(pc)
def prof(top,g,ch=36):
    X,meta=load_group(top,g)
    x=X.reshape(64,3,NP).mean(1)
    t,e=comp(x[ch]); e=e/e.max()
    return t,e
out=[]
for sub in ['金属板数据','墙体数据']:
    top=f'附件2-测距数据/{sub}'
    for g in sorted(os.listdir(f'{ROOT}/{top}')):
        m=re.search(r'(\d+)cm',g)
        if not m: continue
        d=int(m.group(1)); t,e=prof(top,g)
        mm=(t>2e-9)&(t<25e-9)
        i=np.argmax(e[mm]); tt=t[mm][i]; aa=e[mm][i]
        out.append((sub,d,g,tt*1e9,aa))
        print(f'{sub} {g:14s} d={d:3d}  echo peak {tt*1e9:6.2f} ns amp {aa:.3f}  2d/c={2*d/100/2.998e8*1e9:5.2f}',flush=True)
for sub in ['金属板数据','墙体数据']:
    r=[o for o in out if o[0]==sub]
    dd=np.array([o[1] for o in r]); tt=np.array([o[3] for o in r])
    A=np.column_stack([np.ones(len(dd)),dd]); sol,*_=np.linalg.lstsq(A,tt,rcond=None)
    print(sub,'slope %.3f ns/cm (expect 0.0667) corr %.2f rmse %.2f ns'%(sol[1],np.corrcoef(dd,tt)[0,1],np.sqrt(np.mean((tt-A@sol)**2))))
