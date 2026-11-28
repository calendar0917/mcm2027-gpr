"""Cache pulse-compressed envelopes of every 附件3 shot as float32 (nshots, 64, 4000)."""
import numpy as np, os
from scipy.signal import hilbert
from gload3 import tags, load_shot
from ranging import compressed

for scene in ['wall', 'metal']:
    out = f'scratch/env3_{scene}.npy'
    if os.path.exists(out):
        print('skip', out); continue
    tg = tags(scene)
    E = []
    names = []
    for t in tg:
        X = load_shot(scene, t)
        if X is None:
            print('skip shot', t); continue
        p, _ = compressed(X)
        e = np.abs(hilbert(p, axis=1)).astype(np.float32)
        E.append(e); names.append(t)
        print(scene, len(E), t, flush=True)
    np.save(out, np.stack(E))
    with open(f'scratch/env3_{scene}.txt', 'w') as f:
        f.write('\n'.join(names))
    print(scene, 'saved', np.stack(E).shape)
