"""Cache direct-wave-suppressed envelopes of every 附件3 shot: (nshots,64,4000) float32."""
import numpy as np, pickle
from scipy.signal import hilbert
from gload3 import tags, load_shot
from ranging import compressed
from q1suppress import normalised

base = pickle.load(open('scratch/empty_base.pkl', 'rb'))
zb = hilbert(base, axis=1)

for scene in ['wall', 'metal']:
    tg = tags(scene)
    R = []; names = []
    for t in tg:
        X = load_shot(scene, t)
        if X is None:
            print('skip', t); continue
        p, _ = compressed(X)
        z = hilbert(p, axis=1)
        al = np.array([np.vdot(zb[i], z[i]) / np.vdot(zb[i], zb[i]) for i in range(64)])
        r = (z - al[:, None] * zb).astype(np.complex64)
        R.append(r); names.append(t)
        print(scene, len(R), flush=True)
    np.save(f'scratch/resz3_{scene}.npy', np.stack(R))
    open(f'scratch/resz3_{scene}.txt', 'w').write('\n'.join(names))
    print(scene, 'saved', np.stack(R).shape)
