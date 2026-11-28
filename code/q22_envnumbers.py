"""Q2 numbers under the validated envelope estimator: peak tables (single shot vs 33-shot),
widths, ridge fits per band, and the deterministic (non-noise) floor."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import envmig

XS = np.arange(-20, 141, 1) / 100.0
YS = np.arange(30, 251, 1) / 100.0
OFF = envmig.OFFSET


def table(img, lo=0.30, hi=2.50):
    m = (YS >= lo) & (YS <= hi)
    prof = img[m].mean(axis=1)
    prof = prof / prof.max()
    yy = YS[m]
    pk = envmig.local_maxima(yy, prof, thr=0.25, minsep=0.05)
    rows = [[round(float(a * 100), 1), round(float(b), 3),
             round(float(envmig.width_at(yy, prof, a) * 100), 1),
             round(float((a + OFF) * 100), 1)] for a, b in pk]
    return rows, prof, yy


def ridge(img, lo, hi, min_rel=0.5):
    yy, aa = envmig.depth_from_section(img, YS, XS, lo, hi)
    good = aa > min_rel * aa.max()
    A = np.vstack([XS[good] * 100, np.ones(int(good.sum()))]).T
    co = np.linalg.lstsq(A, yy[good] * 100, rcond=None)[0]
    res = yy[good] * 100 - A @ co
    return dict(slope=round(float(co[0]), 4), intercept_cm=round(float(co[1]), 2),
                strike_deg=round(float(np.degrees(np.arctan(co[0]))), 2),
                resid_cm=round(float(res.std()), 2), n_cols=int(good.sum()),
                depth_median_cm=round(float(np.median(yy[good]) * 100), 1),
                depth_std_cm=round(float(np.std(yy[good]) * 100), 1),
                corrected_cm=round(float((np.median(yy[good]) + OFF) * 100), 1))


def main():
    out = dict(offset_cm=round(OFF * 100, 1))
    for row in (4, 3):
        one = np.abs(np.load(f'scratch/q22_env_row{row}_1.npy'))
        all3 = np.abs(np.load(f'scratch/q22_env_row{row}_33.npy'))
        for tag, img in (('single_shot', one), ('env33', all3)):
            rows, prof, yy = table(img)
            out[f'row{row}_{tag}'] = dict(peaks=rows)
            np.save(f'scratch/envprof_row{row}_{tag}.npy', prof)
        out[f'row{row}_ridges'] = dict(
            band_110_140=ridge(all3, 1.05, 1.45),
            band_030_080=ridge(all3, 0.30, 0.85, min_rel=0.7))
    # deterministic floor (not noise): the profile level plateau
    prof = np.load('scratch/envprof_row4_env33.npy')
    out['floor'] = dict(
        note='level is deterministic structure (direct-wave tail + static room plane), not noise',
        rel_level_1p0_1p5=round(float(np.median(prof[(yy >= 1.0) & (yy <= 1.5)])), 3),
        rel_level_1p5_2p0=round(float(np.median(prof[(yy >= 1.5) & (yy <= 2.0)])), 3),
        rel_level_2p0_2p5=round(float(np.median(prof[(yy >= 2.0) & (yy <= 2.5)])), 3),
        dyn_range_to_1p5_2p0_dB=round(float(-20 * np.log10(np.median(
            prof[(yy >= 1.5) & (yy <= 2.0)]))), 1))
    print(json.dumps(out, indent=1))
    json.dump(out, open('notes/q22-env-numbers.json', 'w'), indent=1)


main()
