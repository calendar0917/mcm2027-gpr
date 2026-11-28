"""Test 1a (W20): 27-shot summed image (63 channels), absolute frame, compact peaks.

Also prints a coarse ASCII map so the shape of each ridge can be eyeballed, and fits
y(x) per band.  Units: metres.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import geo_att3 as G
import t1_xmap as T

C0 = 3e8


def sum_image(Z, sx, xs, ys):
    acc = np.zeros((len(ys), len(xs)))
    for j, z in enumerate(Z):
        acc += T.img_shot(z, sx[j], xs, ys)
    return acc


def main():
    xs = np.arange(-0.25, 1.61, 0.01)
    ys = np.arange(0.20, 2.61, 0.02)
    Z = np.load('scratch/q25_z27_metal.npy')
    sx = np.array([G.stage_x(j, Z.shape[0], 'metal') for j in range(Z.shape[0])])
    img = sum_image(Z, sx, xs, ys)
    np.savez('scratch/t1_sum_metal.npz', xs=xs, ys=ys, img=img)
    print('img shape', img.shape, 'max', img.max(), 'at',
          xs[np.unravel_index(img.argmax(), img.shape)[1]], ys[np.unravel_index(img.argmax(), img.shape)[0]])

    # normalised map for the ASCII view
    n = img / img.max()
    print('\nASCII (rows = y 0.2..2.6 step 0.1, cols = x -0.25..1.6 step 0.05): " .:-=+*#%@"')
    ch = ' .:-=+*#%@'
    for yi in range(0, len(ys), 5):
        row = ''
        for xi in range(0, len(xs), 5):
            row += ch[min(9, int(n[yi, xi] * 9.999))]
        print('y=%.2f |%s|' % (ys[yi], row))
    print('       x from %.2f to %.2f step 0.05' % (xs[0], xs[-1]))

    out = {}
    for tag, lo, hi in (('near', 0.30, 0.70), ('mid', 0.70, 1.40), ('far', 1.40, 1.70), ('far2', 1.70, 2.40)):
        m = (ys >= lo) & (ys <= hi)
        sub = img[m]
        yy, aa = ys[m][np.argmax(sub, axis=0)], sub.max(axis=0)
        k, b = np.polyfit(xs, yy, 1)
        out[tag] = dict(y_med=round(float(np.median(yy)), 3), y_std=round(float(np.std(yy)), 3),
                        slope=round(float(k), 3), ang_deg=round(float(np.degrees(np.arctan(k))), 2),
                        amp_med=round(float(np.median(aa) / img.max()), 3))
        print(tag, out[tag])
    json.dump(out, open('notes/t1-sum-metal.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
