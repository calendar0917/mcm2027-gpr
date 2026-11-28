"""Q3.1/Q3.2 3-D envelope back-projection with the full 63-channel 8x16 aperture.

Grid: x (scan) 2 cm, y (depth) 2 cm, z (height) 5 cm over the array's own height range.
Incoherent over channels and shots (phase-insensitive), stage translation applied.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import geo_att3 as G

C0, FS, NP = 3e8, 4e9, 4000
OFF = 0.114
TX = G.tx_local()


def vol(Z, scene, xs, ys, zs):
    V = np.zeros((len(zs), len(ys), len(xs)))
    for j, z in enumerate(Z):
        sx = G.stage_x(j, len(Z), scene)
        tx = np.array([TX[0] + sx, TX[1]])
        for ch in range(64):
            if not G.KEEP[ch]:
                continue
            rx = np.array([G.LOC_X[ch] + sx, G.LOC_Z[ch]])
            for a, zz in enumerate(zs):
                XX, YY = np.meshgrid(xs, ys)
                dt = np.sqrt((XX - tx[0]) ** 2 + YY ** 2 + (zz - tx[1]) ** 2)
                dr = np.sqrt((XX - rx[0]) ** 2 + YY ** 2 + (zz - rx[1]) ** 2)
                idx = (dt + dr) / C0 * FS
                i0 = np.floor(idx).astype(np.int32) % NP
                fr = idx - np.floor(idx)
                v = z[ch][i0] * (1 - fr) + z[ch][(i0 + 1) % NP] * fr
                V[a] += np.abs(v)
    return V


def main():
    xs = np.arange(-0.20, 1.401, 0.02)
    ys = np.arange(0.20, 2.601, 0.02)
    zs = np.arange(0.25, 0.80, 0.05)
    out = {}
    for scene, f, n in (('wall', 'scratch/q25_z33.npy', 33), ('metal', 'scratch/q25_z27_metal.npy', 27)):
        Z = np.load(f)[:n]
        V = vol(Z, scene, xs, ys, zs)
        np.savez_compressed(f'scratch/q25_vol_{scene}.npz', xs=xs, ys=ys, zs=zs, V=V)
        a, b, c = np.unravel_index(V.argmax(), V.shape)
        out[scene] = dict(max=float(V.max()), x=round(float(xs[c]), 3), y=round(float(ys[b]), 3),
                          z=round(float(zs[a]), 3))
        print(scene, 'max at x=%.2f y=%.2f z=%.2f' % (xs[c], ys[b], zs[a]), flush=True)
        # depth profile of the volume peak per x (max over z,y)
        for lo, hi in ((0.25, 0.70), (1.05, 1.60), (1.60, 2.40)):
            m = (ys >= lo) & (ys <= hi)
            sub = V[:, m, :]
            i = np.argmax(sub, axis=1)
            yy = ys[m][i]
            out.setdefault(scene + '_bands', {})[f'{lo}-{hi}'] = dict(
                y_med=round(float(np.median(yy)), 3), y_iqr=round(float(np.percentile(yy, 75) - np.percentile(yy, 25)), 3),
                z_med=round(float(np.median(zs[np.unravel_index(np.argmax(sub, 0), sub.shape)[0]])), 3))
            print('  band', lo, hi, out[scene + '_bands'][f'{lo}-{hi}'], flush=True)
    json.dump(out, open('notes/q25-vol3d.json', 'w'), indent=1)


main()
