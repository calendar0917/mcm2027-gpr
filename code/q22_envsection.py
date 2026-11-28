"""Q2.2 / Q3.1 deliverable: envelope-migrated xOy sections of the 33-shot wall scene,
single shot vs 33-shot envelope integration, with per-column peak depth and amplitude."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import envmig, geo_att3 as G
from gload3 import tags, load_shot

XS = np.arange(-20, 141, 1) / 100.0
YS = np.arange(30, 251, 1) / 100.0


def main():
    T = tags('wall')
    zs = [load_shot_z_safe(t) for t in T]
    zs = [z for z in zs if z is not None]
    print('shots', len(zs), flush=True)
    out = {}
    for row in (4, 3):
        img_all = envmig.section(zs, XS, YS, row=row, nshot=len(zs))
        img_one = envmig.shot_section(zs[0], XS, YS, row=row, sx=envmig._stage(len(zs))[0])
        np.save(f'scratch/q22_env_row{row}_33.npy', img_all)
        np.save(f'scratch/q22_env_row{row}_1.npy', img_one)
        for tag, img in (('one', img_one), ('all33', img_all)):
            r = img / img.max()
            prof = r.mean(axis=1)
            pk = envmig.local_maxima(YS, prof / prof.max())
            rows = []
            for py, pa in pk:
                rows.append([round(float(py * 100), 1), round(float(pa), 3),
                             round(float(envmig.width_at(YS, prof / prof.max(), py) * 100), 1)])
            # per-column ridge of the dominant face
            yy, aa = envmig.depth_from_section(img, YS, XS, 0.6, 2.5)
            good = aa > 0.4 * aa.max()
            A = np.vstack([XS[good] * 100, np.ones(good.sum())]).T
            co = np.linalg.lstsq(A, yy[good] * 100, rcond=None)[0]
            out[f'row{row}_{tag}'] = dict(
                peaks_y_cm_amp_width=rows,
                ridge_slope=round(float(co[0]), 4), ridge_intercept_cm=round(float(co[1]), 2),
                ridge_resid_cm=round(float(np.std(yy[good] * 100 - A @ co)), 2),
                ridge_strike_deg=round(float(np.degrees(np.arctan(co[0]))), 2),
                ridge_depth_range_cm=[round(float(yy[good].min() * 100), 1),
                                      round(float(yy[good].max() * 100), 1)],
                n_cols=int(good.sum()))
            print(row, tag, out[f'row{row}_{tag}']['peaks_y_cm_amp_width'][:6], flush=True)
    out['offset_cm'] = envmig.OFFSET * 100
    out['grid'] = dict(x_cm=[XS.min() * 100, XS.max() * 100], y_cm=[YS.min() * 100, YS.max() * 100])
    json.dump(out, open('notes/q22-env-section.json', 'w'), indent=1)


def load_shot_z_safe(t):
    import att3_pipe as ap
    return ap.load_shot_z('wall', t)


main()
