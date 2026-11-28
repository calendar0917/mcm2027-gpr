"""Loader for 附件3 (imaging data): one flat folder, 33 (wall) / 27 (metal) shots,
each shot = 8 files <tag>_<k>.dat, k = row index 0..7."""
import os, glob, re
import numpy as np
from read_dat import read_dat
from gload import find_period_offset, NPS, NPOK

ROOT = 'data/A题/附件'
D3 = {'wall': '附件3-成像数据/墙体', 'metal': '附件3-成像数据/金属柱和金属铲'}


def tags(scene='wall'):
    d = f'{ROOT}/{D3[scene]}'
    tg = sorted({re.sub(r'_\d+\.dat$', '', os.path.basename(f)) for f in glob.glob(f'{d}/*.dat')})
    return tg


def load_shot(scene, tag, nper=NPOK):
    d = f'{ROOT}/{D3[scene]}'
    X = None
    for k in range(8):
        f = f'{d}/{tag}_{k}.dat'
        if os.path.getsize(f) <= 64 if os.path.exists(f) else True:
            continue
        pk, sy = read_dat(f)
        if not pk:
            continue
        x = np.asarray(pk[-1])
        if X is None:
            X = np.zeros((64, x.shape[1]))
        X[k * 8:k * 8 + 8, :x.shape[1]] = x
    if X is None:
        return None
    phi, _ = find_period_offset(X)
    phi %= NPS
    if phi + nper * NPS > X.shape[1]:
        phi = 0
    return X[:, phi:phi + nper * NPS]
