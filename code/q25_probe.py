"""Probe: what does one empty-field period actually look like in the raw domain?"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from gload import load_group_raw, find_period_offset, ref_lfm, NPS
from read_dat import read_dat

X, sync = load_group_raw('附件2-测距数据/空场数据', 'data1')
print('raw shape', X.shape, 'syncs', sync)
phi, best = find_period_offset(X)
print('period offset raw', phi, 'best corr', round(best[0], 4), 'ch', best[1])
phi = phi % NPS
Xp = X[:, phi:phi+NPS].reshape(64, NPS)
# dead channel check
print('rms per ch (0..15):', np.round(np.sqrt((Xp**2).mean(1))[:16], 1))
print('argmin ch', np.argmin(np.sqrt((Xp**2).mean(1))))

s = ref_lfm(NPS)
ch = 24
x = Xp[ch]
c = np.correlate(x, s, 'full') / np.sqrt(np.dot(s,s)*np.dot(x,x))
print('corr with ref_lfm: max', round(float(np.abs(c).max()), 5), 'norm peak')
# raw waveform stats
print('ch24 raw rms', round(float(np.sqrt((x**2).mean())),1), 'max', round(float(np.abs(x).max()),1),
      'argmax', int(np.argmax(np.abs(x))))
# 1us window: print envelope of |analytic|
from scipy.signal import hilbert
env = np.abs(hilbert(x))
print('env max at', int(np.argmax(env)), 'of', NPS)
# top envelope peaks
idx = np.argsort(env)[::-1][:10]
print('top env samples', np.sort(idx)[:10], np.round(env[np.sort(idx)[:10]]/env.max(),3))
# spectrum
S = np.abs(np.fft.rfft(x))**2
f = np.fft.rfftfreq(NPS, 1/4e9)
good = f < 2e9
ener = S[good]/S[good].sum()
print('frac energy 0.3-1.7GHz', round(float(ener[(f[good]>=0.3e9)&(f[good]<=1.7e9)].sum()),3))
print('peak freq', round(float(f[np.argmax(S)]/1e9),3),'GHz')
# where is the energy in time: block rms
blocks = np.array([np.sqrt((x[i:i+250]**2).mean()) for i in range(0,NPS,250)])
print('block rms/250', np.round(blocks/blocks.max(),2))
