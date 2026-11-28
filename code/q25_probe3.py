"""Compressed pulse: width, per-channel direct lag, and the profile floor."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group

X, _ = load_group('附件2-测距数据/空场数据', 'data1')
z = ap.profiles(X)
env = np.abs(z)
# per-channel direct peak lag
lags = np.argmax(env, axis=1)
print('direct-peak lag per channel (samples): min/med/max', lags.min(), int(np.median(lags)), lags.max())
print('lags rows:', lags.reshape(8,8))
# compressed pulse width at ch 24
c = env[24]; c = c/c.max()
h = c > 0.5
i0 = np.argmax(c)
L = i0
while L>0 and c[L]>0.5: L-=1
R = i0
while R<len(c)-1 and c[R]>0.5: R+=1
print('ch24 -3dB width samples', R-L, '=', round((R-L)/4,2),'ns  =', round((R-L)/4e9*3e8*100,1),'cm one-way')
# theoretical direct delay per channel
dx = G.LOC_X-G.LOC_X[27]; dz = G.LOC_Z-G.LOC_Z[27]
tth = np.sqrt(dx**2+dz**2)/G.C0*4e9
print('theoretical direct lag samples (row4):', np.round(tth[24:32],2))
print('measured lags (row4):', lags[24:32])
# envelope mean vs lag, coarse
m = env[G.KEEP].mean(axis=0)
print('mean env by lag (10-sample bins, /max):')
print(np.round(m[:300].reshape(30,10).mean(1)/m.max(),3))
