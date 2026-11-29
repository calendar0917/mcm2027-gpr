"""12-period coherent average: all 3 packets x 4 periods = 48000 samples per channel."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from read_dat import read_dat
from gload import ref_lfm, NPS

D = 'data/A题/附件/附件2-测距数据/墙体数据/data1-42cm'
files = sorted(f for f in os.listdir(D) if f.endswith('.dat') and os.path.getsize(D+'/'+f) > 64)
X = np.zeros((64, 0))
for f in files:
    suf = int(f.split('_')[-1].split('.')[0])
    pk, _ = read_dat(D+'/'+f)
    x = np.array(pk[-1])
    if X.shape[1] == 0:
        X = np.zeros((64, 3 * x.shape[1]))
    X[suf*8:(suf+1)*8, :] = np.hstack([p for p in pk])   # all 3 packets
print('raw shape', X.shape, 'periods', X.shape[1]//NPS, flush=True)
# period grid by autocorrelation peak at lag 4000
s = ref_lfm(NPS)
c = np.correlate(X[36], s, 'full') / np.sqrt(np.dot(s,s)*np.dot(X[36],X[36]))
phi = (np.argmax(np.abs(c)) - (NPS-1)) % NPS
print('phi', phi, 'peak corr', round(float(np.abs(c).max()),3), flush=True)
# wrap-around: start at phi, take 12 periods cyclically
Xt = np.roll(X, -phi, axis=1)
P = np.stack([Xt[:, k*NPS:(k+1)*NPS] for k in range(12)])
cc = [np.corrcoef(P[k,36], P[k+1,36])[0,1] for k in range(11)]
print('inter-period corr ch36: median %.5f, min %.5f, max %.5f' % (np.median(cc), min(cc), max(cc)), flush=True)
for k in (1, 3, 6, 12):
    z = P[:k].mean(axis=0)[36]
    cc2 = np.correlate(z, s, 'full')/np.sqrt(np.dot(s,s)*np.dot(z,z))
    j = np.argmax(np.abs(cc2))-(NPS-1)
    print('periods %2d: MF peak %.3f at lag %d' % (k, np.abs(cc2).max(), j), flush=True)
out = dict(n_packets=3, n_periods=12, raw_shape=list(X.shape),
           inter_period_corr_median=round(float(np.median(cc)), 5))
json.dump(out, open('notes/r2-periods.json','w'), indent=1)
