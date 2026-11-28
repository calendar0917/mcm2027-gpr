"""Depth profile of the 附件3 scenes, summed coherently over all shots.

For a plane at depth d the channel-i delay law is tau_i = sqrt(dx^2+dz^2+4d^2)/c
(identical for every shot, because only the Tx-Rx offset in the array frame matters),
so summing over the 33 shots gives a 33x SNR gain for a planar interface.
"""
import numpy as np
from gload3 import tags, load_shot
from gload import FS, NPS
from ranging import compressed, plane_delays
import sys

C0 = 2.998e8


def shot_env(X):
    p, _ = compressed(X)
    return p


def depth_all(scene, ds):
    keep = np.ones(64, bool); keep[27] = False
    acc = np.zeros(len(ds))
    tg = tags(scene)
    used = 0
    for t in tg:
        X = load_shot(scene, t)
        if X is None:
            continue
        e = np.abs(shot_env(X))
        used += 1
        for k, d in enumerate(ds):
            tau, _ = plane_delays(d)
            idx = np.clip((tau * FS).astype(int), 0, NPS - 2)
            fr = tau * FS - idx
            v = e[np.arange(64), idx] * (1 - fr) + e[np.arange(64), idx + 1] * fr
            acc[k] += v[keep].sum()
        if used % 8 == 0:
            print('  shots', used, flush=True)
    return acc / max(used, 1), used


if __name__ == '__main__':
    scene = sys.argv[1] if len(sys.argv) > 1 else 'wall'
    ds = np.arange(0.20, 2.50, 0.01)
    s, used = depth_all(scene, ds)
    print(scene, 'shots', used)
    for k in range(0, len(ds), 5):
        print(f'{ds[k]*100:6.1f} cm  {s[k]/s.max():.3f}')
    np.save(f'scratch/depth3_{scene}.npy', np.vstack([ds, s]))
