import sys; sys.path.insert(0,'/home/calendar/code/mcm-2027/code'); sys.path.insert(0,'/home/calendar/code/mcm-2027/scratch')
import numpy as np
from calib_probe import load_group, ROOT
fs=4e9
X,S=load_group(f'{ROOT}/附件2-测距数据/空场数据/data1')
P=X.reshape(64,-1,4000)
def cc(a,b,maxlag=40):
    a=a-a.mean(); b=b-b.mean()
    c=np.correlate(a,b,'full'); lags=np.arange(-(len(a)-1),len(a))
    sel=np.abs(lags)<=maxlag
    return lags[sel], c[sel]/np.sqrt(np.dot(a,a)*np.dot(b,b))
C=np.zeros((64,64)); L=np.zeros((64,64),int)
for i in range(64):
    for j in range(64):
        l,c=cc(P[i,0],P[j,0]); k=np.argmax(np.abs(c)); C[i,j]=c[k]; L[i,j]=l[k]
np.set_printoptions(linewidth=250)
print('|corr| matrix (>0.9 marked #):')
for i in range(64):
    print(f'{i:2d}',''.join('#' if abs(C[i,j])>0.95 and i!=j else ('+' if abs(C[i,j])>0.5 and i!=j else '.') for j in range(64)))
print('lags (samples) for corr>0.95 pairs:')
for i in range(64):
    for j in range(i+1,64):
        if abs(C[i,j])>0.95: print(f'  {i}-{j}: lag {L[i,j]} corr {C[i,j]:+.3f}')
