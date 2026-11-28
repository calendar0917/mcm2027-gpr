"""3-D migration of 附件3 shots with the calibrated complex chain (528 ch/shot).

Geometry of one shot (see sar3d.shot_channels):
  four Tx positions per stage sub-position s (files 0,1,2,4 at their own row),
  receive: the 8 antennas of those rows + the 8 antennas of file 5's row.
  So one shot contributes 5 imagers x 16 stages x 8 antennas = 640 Rx traces,
  with the Tx sitting at the same stage position (corner of its imager).
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import sar3d
from gload3 import tags, load_shot

C0 = 2.998e8


def shot_phase(z):
    c = z[36]; s = int(np.argmax(np.abs(c)))
    return np.angle(np.roll(c, -s)[0])


def channels(z, shot_index, x_first=-0.20, x_step=0.05):
    """Tx (M,3), Rx (M,3), prof (M,NPS) for one shot (Nz per imager row)."""
    xs0 = x_first + x_step * shot_index
    Tx, Rx, Prof = [], [], []
    for kfile in (0, 1, 2, 4, 5):
        row = sar3d.K_IMG[kfile]
        part = sar3d.antenna_xy(row)
        for s in range(16):
            p = 4 * s + (kfile % 3)
            xpos = xs0 + p * 0.005
            prof = z[kfile * 8:(kfile + 1) * 8]
            tx = np.array([xpos, 0.0, 0.0])
            rx = np.column_stack([xpos + part[:, 0], np.zeros(8), part[:, 1]])
            Tx.append(np.tile(tx, (8, 1))); Rx.append(rx); Prof.append(prof)
    return np.vstack(Tx), np.vstack(Rx), np.vstack(Prof)


def migrate(Tx, Rx, prof, X, Y, Zc, alpha=0.0, tau0=2e-9, fc=1.0e9):
    """X,Y: pixel grids (nx,ny) -> I (nx,ny) magnitude."""
    XX, YY = np.meshgrid(X, Y, indexing='ij')
    acc = np.zeros(XX.size, complex)
    nps = prof.shape[1]
    for m in range(Tx.shape[0]):
        t = Tx[m]; r = Rx[m]
        d = (np.sqrt((XX - t[0]) ** 2 + YY ** 2 + (Zc - t[2]) ** 2)
             + np.sqrt((XX - r[0]) ** 2 + YY ** 2 + (Zc - r[2]) ** 2)) / C0
        idx = d * 4e9
        i0 = np.floor(idx).astype(int) % nps
        fr = idx - np.floor(idx)
        v = prof[m][i0] * (1 - fr) + prof[m][(i0 + 1) % nps] * fr
        if alpha:
            v = v * (np.maximum(d, tau0) / tau0) ** alpha
        acc += v.ravel() * np.exp(1j * 2 * np.pi * fc * d.ravel())
    return np.abs(acc).reshape(XX.T.shape)


def run(scene, xs, ys, Zc, alpha=0.0, coherent=True, tf=None, x_first=-0.20):
    sar3d.init_cal()
    tg = [t for t in tags(scene) if tf is None or t <= tf]
    acc = np.zeros((len(ys), len(xs)))
    for j, t in enumerate(tg):
        X = load_shot(scene, t)
        if X is None:
            continue
        z = sar3d.cal_profiles(X) * np.exp(-1j * shot_phase(sar3d.cal_profiles(X)))
        Tx, Rx, prof = channels(z, j, x_first)
        acc += migrate(Tx, Rx, prof, xs, ys, Zc, alpha)
        print(' ', scene, j, flush=True)
    return acc
