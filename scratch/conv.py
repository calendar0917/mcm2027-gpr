import sys; sys.path.insert(0,'/home/calendar/code/mcm-2027/code'); sys.path.insert(0,'/home/calendar/code/mcm-2027/scratch')
import numpy as np
from calib_probe import load_group, ROOT
fs=4e9;Np=4000;f0=0.3e9;K=1.4e9/1e-6
n=np.arange(Np); t=n/fs
s=30000*np.cos(2*np.pi*(f0*t+0.5*K*t**2))*np.hamming(Np)
Sm=np.fft.fft(s)
def show(name, chs=(0,1,17,25,33,57)):
    X,S=load_group(f'{ROOT}/{name}')
    P=X.reshape(64,-1,4000)
    print('==',name,'files npk',P.shape[1])
    for ch in chs:
        y=P[ch].mean(0)
        Y=np.fft.fft(y)
        ir=np.fft.ifft(Y/Sm)
        # peak
        i=np.argmax(np.abs(ir))
        nn=(i-Np//2)%Np
        print(f'  ch{ch:2d}: |ir| peak {np.abs(ir).max():.3f} at sample {i} (~t={nn/fs*1e9:.2f} ns mod Tp)  energy {np.sum(np.abs(ir)**2)/np.sum(np.abs(y)**2)/Np*Np:.3g}')
show(sys.argv[1])
