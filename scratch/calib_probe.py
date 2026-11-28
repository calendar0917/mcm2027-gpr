import sys, os, glob
import numpy as np
sys.path.insert(0,'/home/calendar/code/mcm-2027/code')
from read_dat import read_dat
ROOT='/home/calendar/code/mcm-2027/data/A题/附件'
fs=4e9; Np=4000; Tp=Np/fs; K=1.4e9/Tp; A=30000
n=np.arange(Np); t=n/fs
s=A*np.cos(2*np.pi*(0.3e9*t+0.5*K*t*t))*np.hamming(Np)

def load_group(gd):
    """returns X[64, npk_min*4000], syncs per file"""
    files=sorted(glob.glob(gd+'/*.dat'))
    per=[]
    for f in files:
        row=int(f.split('_')[-1][0])
        pk,sy=read_dat(f)
        per.append((row,pk,sy))
    nmin=min(len(p) for _,p,_ in per)
    X=np.zeros((64,nmin*16000)); S=np.zeros((8,nmin),int)
    for row,pk,sy in per:
        for k in range(nmin):
            X[row*8:(row+1)*8, k*16000:(k+1)*16000]=pk[k]
        S[row]=sy[:nmin]
    return X,S

def xc(x):
    # cross-correlation with s, zero padded, lag in samples (full)
    N=x.shape[-1]
    c=np.correlate(x, s, 'full')  # lag peak index L-1
    return c, np.arange(-(Np-1), N)

if __name__=='__main__':
    g=sys.argv[1]
    X,S=load_group(f'{ROOT}/{g}')
    print(g,'X',X.shape,'syncs',S[:, :4].tolist())
    for ch in range(64):
        c,lags=xc(X[ch]); m=np.argmax(np.abs(c))
        print(f'ch{ch:2d} row{ch//8+1} k{ch%8+1} maxabs={np.abs(X[ch]).max():7.0f} rms={np.sqrt((X[ch]**2).mean()):8.1f} peaklag={lags[m]:6d} peakval={c[m]/Np:10.1f} rmsratio={np.sqrt((X[ch]**2).mean())/np.sqrt((s**2).mean()):.3f}')
