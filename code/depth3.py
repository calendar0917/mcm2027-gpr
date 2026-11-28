"""Q3 wall scene: coherent depth profile along the array normal (附件3, 33 shots).

For a plane reflector at depth y the channel delay depends only on the Tx-Rx
offset inside the array: tau = (|T-p| + |R-p|)/c, p = (x, y, z) on the plane.
Summing the 33 shots coherently (per-shot phase aligned) gives 33x SNR for the
plane and discards nothing, because the array is NOT translated between shots:
if it were, the depth of the plane would move and the shots would not stack.

Vertical localisation (z) uses the row structure: the reflector plane is
parallel to xOz, so each row's delay law is the same up to sqrt((y)^2+(z_r-z)^2).
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from gload3 import tags, load_shot
from ranging import plane_delays
import sar3d

C0 = 2.998e8


def shot_depth(z, ys):
    from gload import FS
    out = np.zeros(len(ys), complex)
    tau_all, keep = plane_delays(0.0)      # returns (64,) for y=0 -> rebuild per y
    P, T = None, None
    from geometry import antenna_positions, tx_position
    P = antenna_positions(); T = tx_position()
    dx = P[:, 0] - T[0]; dz = P[:, 1] - T[1]
    for k, y in enumerate(ys):
        tau = np.sqrt(dx ** 2 + dz ** 2 + (2 * y) ** 2) / C0
        idx = (tau * FS)
        i0 = np.floor(idx).astype(int) % z.shape[1]
        fr = idx - np.floor(idx)
        v = z[np.arange(64), i0] * (1 - fr) + z[np.arange(64), (i0 + 1) % z.shape[1]] * fr
        v = v * np.exp(1j * 2 * np.pi * 1e9 * tau)
        out[k] = v[keep].sum()
    return np.abs(out)


def run(scene='wall'):
    sar3d.init_cal()
    ys = np.arange(0.10, 2.50, 0.005)
    acc = np.zeros(len(ys))
    for j, t in enumerate(tags(scene)):
        X = load_shot(scene, t)
        if X is None:
            continue
        z = sar3d.cal_profiles(X)
        c = z[36]; s = int(np.argmax(np.abs(c)))
        z = z * np.exp(-1j * np.angle(np.roll(c, -s)[0]))
        acc += shot_depth(z, ys)
        print(' ', scene, j, flush=True)
    return ys, acc
