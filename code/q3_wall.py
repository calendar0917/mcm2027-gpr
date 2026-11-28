"""Q3.1 wall 3-D imaging with the calibrated chain + per-shot phase alignment."""
import sys, os, json, pickle
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from gload3 import tags, load_shot
import sar3d

C0 = 2.998e8


def shot_phase(z):
    """Complex direct-wave reference of a shot (channel 36, wrapped to its peak)."""
    c = z[36]
    s = int(np.argmax(np.abs(c)))
    return np.roll(c, -s)[0]


def run(scene='wall', nx=81, ny=126, x0=-0.20, x1=1.20, y0=0.10, y1=2.49, Z=0.505,
        alpha=0.0, coherent=True, max_shots=None):
    sar3d.init_cal()
    tg = tags(scene)
    if max_shots:
        tg = tg[:max_shots]
    xs = np.linspace(x0, x1, nx); ys = np.linspace(y0, y1, ny)
    acc = np.zeros((ny, nx), complex); mag = np.zeros((ny, nx))
    phs = []; used = 0
    for j, t in enumerate(tg):
        X = load_shot(scene, t)
        if X is None:
            continue
        z = sar3d.cal_profiles(X)
        ph = shot_phase(z)
        phs.append(float(np.angle(ph)))
        z = z * np.exp(-1j * np.angle(ph))          # shot-to-shot phase alignment
        Tx, Rx, Ri, prof = sar3d.shot_channels(z, j)
        M = sar3d.migrate3d(prof, Tx, Rx, xs, ys, Z, alpha=alpha)
        acc += M if coherent else 0
        mag += M if not coherent else 0
        used += 1
        print('  shot', used, flush=True)
    img = np.abs(acc) if coherent else mag
    return dict(x=xs, y=ys, img=img, phases=phs, used=used, Z=Z, alpha=alpha)


if __name__ == '__main__':
    r = run(max_shots=int(sys.argv[1]) if len(sys.argv) > 1 else None)
    np.save('scratch/q31_img.npy', r['img'])
    np.save('scratch/q31_x.npy', r['x']); np.save('scratch/q31_y.npy', r['y'])
    json.dump(dict(phases=r['phases'], used=r['used'], Z=r['Z']), open('scratch/q31_meta.json', 'w'))
    x, y, I = r['x'], r['y'], r['img']
    prof = I[:, (x > 0.0) & (x < 1.1)].max(1); prof /= prof.max()
    for k in range(0, len(y), 3):
        print('%.2f:%.2f' % (y[k], prof[k]), end='  ')
    print()
