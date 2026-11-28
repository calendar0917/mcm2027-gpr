import sys; sys.path.insert(0, 'code')
import numpy as np
from gload3 import tags, load_shot
from mig2d import compress

for scene in ['wall', 'metal']:
    t = tags(scene)[0]
    X = load_shot(scene, t)
    Z = compress(X)                      # (64, 4000)
    Z = Z / np.maximum(np.abs(Z).max(axis=1, keepdims=True), 1e-9)
    # lag0 complex correlation between every pair of files (8x8 blocks)
    C = np.zeros((8, 8)); M = np.zeros((8, 8))
    for a in range(8):
        for b in range(8):
            if a == b: C[a, b] = 1; M[a, b] = np.level = 0; continue
            v = np.vdot(Z[a*8:(a+1)*8], Z[b*8:(b+1)*8], )
            v = np.sum(np.conj(Z[a*8:(a+1)*8]) * Z[b*8:(b+1)*8])
            C[a, b] = np.abs(v) / 64
    print(scene, t)
    print(np.round(C, 3))
