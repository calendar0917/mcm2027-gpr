"""Where is the compressed pulse in the profile z?  Test on a known ranging group."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap
from gload import load_group
from scipy.signal import hilbert

for g in ['data1-42cm', 'data6-121cm']:
    d = float(g.split('-')[-1].replace('cm',''))/100
    X, meta = load_group('附件2-测距数据/墙体数据', g)
    z = ap.profiles(X)
    env = np.abs(z).mean(axis=0)          # mean envelope over 64 channels
    i = int(np.argmax(env))
    lob = np.sqrt((np.abs(z)**2).mean())
    print(g, 'true', d, 'peak sample', i, 'tau_ns', round(i/4.0,2),
          'implied depth m (i/FS*c/2)', round(i/4e9*3e8/2,3),
          'top5 env', np.round(np.sort(env)[-5:]/env.max(),2),
          'top sample idx', np.sort(np.argsort(env)[-8:]))
X, _ = load_group('附件2-测距数据/空场数据', 'data1')
z = ap.profiles(X)
env = np.abs(z).mean(axis=0)
print('empty peak sample', int(np.argmax(env)), 'tau_ns', round(np.argmax(env)/4.0,2))
print('empty env top idx', np.sort(np.argsort(env)[-10:]))
# print the profile around 0-60 samples
print('empty env 0-40 /max', np.round(env[:40]/env.max(),2))
