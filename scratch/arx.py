import sys; sys.path.insert(0,'/home/calendar/code/mcm-2027/code'); sys.path.insert(0,'/home/calendar/code/mcm-2027/scratch')
import numpy as np
from calib_probe import load_group, ROOT
fs=4e9;Np=4000;f0=0.3e9;B=1.4e9;Tp=1e-6;K=B/Tp
X,S=load_group(f'{ROOT}/附件2-测距数据/空场数据/data1')
P=X.reshape(64,-1,4000)
n=np.arange(Np); t=n/fs
r=np.exp(1j*2*np.pi*(f0*t+0.5*K*t**2))
# per-period demod: z = P * conj(r); group delay = -d phi/df at inst freq; tau_inst * K
H=[]
for ch in range(64):
    z=P[ch].mean(0)*np.conj(r)
    # lowpass a bit: moving average 12 samples (~3MHz smoothing) then subsample
    # fit polynomial phase (deg 3) -> derivative
    ln=np.arange(Np)
    F=np.vstack([ln**k for k in range(4)]).T
    c,*_=np.linalg.lstsq(F,np.unwrap(np.angle(z)),rcond=None)
    dphi=F@ (np.array([0,1,2,3])*c)  # d/dn of poly evaluated with n^(k-1) coeff k*c_k
    dphi=np.gradient(F@c)
    omega=2*np.pi*f0/fs+2*np.pi*K/fs**2*ln
    tau=dphi/omega/fs   # seconds
    H.append(tau)
H=np.array(H)
np.set_printoptions(linewidth=200,precision=1,suppress=True)
print('tau_inst ns, samples at n=0,1000,2000,3000,3999:')
for ch in range(64):
    print(f'{ch:2d}',H[ch][[0,1000,2000,3000,3999]]*1e9)
