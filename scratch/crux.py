import sys,glob; sys.path.insert(0,'/home/calendar/code/mcm-2027/code')
import numpy as np
from scipy.signal import hilbert
from read_dat import read_dat
ROOT='data/A题/附件'
def group(top,g,k=0):
    files=sorted(glob.glob(f'{ROOT}/{top}/{g}/*.dat'))
    rows=[]
    for f in sorted(files,key=lambda s:int(s.split('_')[-1][0])):
        pk,_=read_dat(f); pk=[np.asarray(p) for p in pk]
        rows.append(pk[min(k,len(pk)-1)])
    return np.vstack(rows)  # 64 x 16000, index 8*n+k
X=group('附件2-测距数据/空场数据','data1')
x0=X[0]; x1=X[1]
H=hilbert(x0)
z1=x0+1j*x1; z2=x0+1j*H
print('corr(x1, H(x0)) =',np.corrcoef(x1,H.real if np.iscomplexobj(H) else H)[0,1])
print('complex corr(x0+jx1, x0+jH) =',abs(np.vdot(z1,z2))/np.sqrt(np.vdot(z1,z1).real*np.vdot(z2,z2).real))
print('|x0-x2| rms %.1f vs rms(x0) %.1f'%(np.sqrt(((x0-X[2])**2).mean()),x0.std()))
print('|x1-x3| rms %.1f vs rms(x1) %.1f'%(np.sqrt(((x1-X[3])**2).mean()),x1.std()))
# rank-1 common mode: analytic matrix
Z=np.empty((64,X.shape[1]),complex)
for i in range(32):
    Z[2*i]=X[2*i]+1j*X[2*i+1]
    Z[2*i+1]=Z[2*i]
u,s,vt=np.linalg.svd(Z,full_matrices=False)
print('singular value fractions:',(s**2/ (s**2).sum())[:6].round(4))
