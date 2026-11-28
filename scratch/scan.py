import sys,glob; sys.path.insert(0,'/home/calendar/code/mcm-2027/code')
import numpy as np
from read_dat import read_dat
ROOT='data/A题/附件'
fs=4e9;A=30000.
def ref(Np,f0,K,sign=+1):
    t=np.arange(Np)/fs
    return A*np.cos(2*np.pi*(f0*t+sign*0.5*K*t*t))*np.hamming(Np)
def pk(top,g,i=0,k=0):
    f=f'{ROOT}/{top}/{g}/{sorted(glob.glob(f"{ROOT}/{top}/{g}/*.dat"),key=lambda s:int(s.split("_")[-1][0]))[i].split("/")[-1]}'
    p,_=read_dat(f); return np.asarray(p[min(k,len(p)-1)])
X=pk('附件2-测距数据','空场数据/data1')
for ch in [0,1,8,17]:
    x=X[ch]
    best=[]
    for K in np.linspace(0.2e12,3.0e12,15):
        for f0 in [0.1e9,0.3e9,0.6e9]:
            for sgn in [1,-1]:
                s=ref(4000,f0,K,sgn)
                c=np.correlate(x,s,'full'); best.append((np.abs(c).max()/np.sqrt(np.dot(s,s)*np.dot(x,x)),K,f0,sgn))
    best.sort(reverse=True); print(f'ch{ch}',[(round(b[0],2),'%.1e'%b[1],'%.0fM'%(b[2]/1e6),b[3]) for b in best[:5]])
