"""Diagnose the 附件3 SIME acquisition: when are two files (k, col) and
(k2, col2) taken at the same stage position?

For every pair we take its 64-channel *acquisition* (one imager file) and test
whether the direct waves are identical up to a delay/gain.  The direct-wave
delay of a pair is (|Tx-Rx|) / c, so identical stage positions give nearly
identical delay *patterns*; different positions give delay differences that
follow the stage motion.  We therefore correlate the per-channel direct-wave
delays between acquisitions.
"""
import sys; sys.path.insert(0, 'code')
import numpy as np, itertools
from gload3 import tags, load_shot
from mig2d import compress
from scipy.signal import find_peaks

t = tags('wall')[0]
X = load_shot('wall', t)
Z = compress(X)
# direct-wave arrival sample per channel = first strong peak of |z|
arr = np.zeros(64)
for ch in range(64):
    a = np.abs(Z[ch])
    p, _ = find_peaks(a, height=a.max() * 0.4, distance=200)
    arr[ch] = p[0] if len(p) else np.argmax(a)
print('arrival samples per file (rows = file k):')
for k in range(8):
    print(k, np.round(arr[k * 8:(k + 1) * 8], 1))
d = arr.reshape(8, 8) - arr.reshape(8, 8)[:, :1]
print('delay pattern relative to col0:')
for k in range(8):
    print(k, np.round(d[k], 1))
