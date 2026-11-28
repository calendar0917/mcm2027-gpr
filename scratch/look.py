import sys; sys.path.insert(0,'/home/calendar/code/mcm-2027/code')
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from gload import load_group_full
X,_=load_group_full('附件2-测距数据','空场数据/data1')
fig,ax=plt.subplots(4,1,figsize=(12,12))
ax[0].plot(np.arange(2000),X[0,:2000],lw=.6); ax[0].set_title('ch0 first 2000 samples (0.5 us)')
ax[0].plot(np.arange(2000),X[1,:2000],lw=.6,alpha=.6); ax[0].legend(['ch0','ch1'])
ax[1].specgram(X[0],NFFT=128,Fs=4e9,noverlap=112,cmap='viridis')
ax[1].set_title('spectrogram ch0')
ax[2].plot(np.abs(np.fft.rfft(X[0]*np.hanning(16000)))); ax[2].set_xlim(0,4000)
ax[2].set_title('|FFT| ch0 (0..2GHz, 250kHz bins)')
ax[3].plot(np.arange(16000)[::4],X[0][::4]*X[1][::4],lw=.4); ax[3].set_title('product ch0*ch1 (every 4th)')
plt.tight_layout(); plt.savefig('figures/_look.png',dpi=100)
print('saved')
