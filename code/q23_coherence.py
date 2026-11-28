"""33-shot coherence audit: per-shot peak depth vs stage position, and coherent vs
incoherent (envelope) integration noise floor over 1.8-2.5 m."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload3 import tags

C0, FS = 3e8, 4e9
P = np.column_stack([G.LOC_X, G.LOC_Z])
T0 = np.array(G.tx_local())
DX, DZ = P[:, 0] - T0[0], P[:, 1] - T0[1]


def per_shot(z, ys):
    out = np.zeros(len(ys), complex)
    for k, y in enumerate(ys):
        tau = np.sqrt(DX ** 2 + DZ ** 2 + (2 * y) ** 2) / C0
        idx = tau * FS
        i0 = np.floor(idx).astype(int) % 4000
        fr = idx - np.floor(idx)
        v = z[np.arange(64), i0] * (1 - fr) + z[np.arange(64), (i0 + 1) % 4000] * fr
        out[k] = (v * np.exp(1j * 2 * np.pi * 1e9 * tau))[G.KEEP].sum()
    return out


def main():
    T = tags('wall')
    ys = np.arange(0.35, 2.501, 0.01)
    prof = []
    for i, t in enumerate(T):
        z = ap.load_shot_z('wall', t)
        prof.append(per_shot(z, ys))
    A = np.array(prof)                      # (33, ny)
    coh = np.abs(A.sum(0))
    env = np.abs(A).sum(0)
    xj = np.array([G.stage_x(j, 33, 'wall') for j in range(33)]) * 100  # cm
    m = (ys >= 1.1) & (ys <= 1.45)
    pk = ys[m][np.argmax(np.abs(A[:, m]), axis=1)]
    A_ = np.vstack([xj, np.ones_like(xj)]).T
    co = np.linalg.lstsq(A_, pk, rcond=None)[0]
    far = (ys >= 1.8) & (ys <= 2.5)
    near = (ys >= 1.1) & (ys <= 1.45)
    out = dict(
        per_shot_n=len(prof), xs_cm=[float(xj.min()), float(xj.max())],
        per_shot_peak_slope_cm_per_cm=round(float(co[0]), 3),
        per_shot_peak_slope_deg=round(float(np.degrees(np.arctan(co[0]))), 2),
        per_shot_peak_intercept_cm=round(float(co[1]), 2),
        per_shot_peak_std_cm=round(float(np.std(pk - A_ @ co)), 2),
        per_shot_peak_mean_cm=round(float(pk.mean()), 2),
        per_shot_peak_range_cm=[round(float(pk.min()), 1), round(float(pk.max()), 1)],
        floor_coh_rel=round(float(np.median(coh[far] / coh.max())), 4),
        floor_env_rel=round(float(np.median(env[far] / env.max())), 4),
        floor_gain_dB=round(float(20 * np.log10(np.median(coh[far] / coh.max()) /
                                               np.median(env[far] / env.max()))), 2),
        peak_coh=round(float(coh.max() / coh[near].mean()), 2),
        peak_env=round(float(env.max() / env[near].mean()), 2),
        env_peak_y_cm=round(float(ys[np.argmax(env)] * 100), 1),
        coh_peak_y_cm=round(float(ys[np.argmax(coh)] * 100), 1),
        far_mean_coh_rel=round(float(np.mean(coh[far] / coh.max())), 4),
        far_mean_env_rel=round(float(np.mean(env[far] / env.max())), 4))
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', 'notes', 'q23-coherence.json'), 'w'), indent=1)
    np.save('scratch/q23_prof_coh.npy', coh)
    np.save('scratch/q23_prof_env.npy', env)
    np.save('scratch/q23_ys.npy', ys)


main()
