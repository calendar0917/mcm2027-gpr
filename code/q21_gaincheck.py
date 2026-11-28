"""Q2.1 gain check: is the (tau/tau0)^alpha factor really wired into the imaging chain?
Prints the applied factor range and the per-depth amplitude with/without gain."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload3 import tags

C0, FS, NP = 3e8, 4e9, 4000
ALPHA, TAU0 = 0.79, 2e-9
P = np.column_stack([G.LOC_X, G.LOC_Z])
T0 = np.array(G.tx_local())
DX, DZ = P[:, 0] - T0[0], P[:, 1] - T0[1]


def amp_at(y, zs, alpha=0.0):
    tau = np.sqrt(DX ** 2 + DZ ** 2 + (2 * y) ** 2) / C0
    idx = tau * FS
    i0 = np.floor(idx).astype(int) % NP
    fr = idx - np.floor(idx)
    ph = np.exp(1j * 2 * np.pi * 1e9 * tau)
    g = (np.maximum(tau, TAU0) / TAU0) ** alpha if alpha else np.ones(64)
    acc = 0.0
    for z in zs:
        v = z[np.arange(64), i0] * (1 - fr) + z[np.arange(64), (i0 + 1) % NP] * fr
        acc = acc + float(np.abs((v * ph * g)[G.KEEP].sum()))
    return acc


def main():
    T = tags('wall')
    zs = [ap.load_shot_z('wall', t) for t in T[:6]]
    ys = np.arange(0.40, 2.61, 0.05)
    g0 = np.array([amp_at(y, zs, 0.0) for y in ys])
    g1 = np.array([amp_at(y, zs, ALPHA) for y in ys])
    tau_grid = 2 * ys / C0
    fac = (np.maximum(tau_grid, TAU0) / TAU0) ** ALPHA
    out = dict(alpha=ALPHA, tau0_ns=TAU0 * 1e9,
               factor_min=float(fac.min()), factor_median=float(np.median(fac)),
               factor_max=float(fac.max()),
               factor_at_y=[{"y": round(float(y), 2), "factor": round(float(f), 3)}
                            for y, f in zip(ys[::4], fac[::4])],
               peaks_no_gain={}, peaks_gain={})
    for name, arr, d in (("no_gain", g0, out["peaks_no_gain"]), ("gain", g1, out["peaks_gain"])):
        a = arr / arr.max()
        idx = [i for i in range(1, len(a) - 1) if a[i] > a[i - 1] and a[i] > a[i + 1] and a[i] > 0.08]
        d["peaks"] = [[round(float(ys[i]), 2), round(float(a[i]), 3)] for i in idx]
    # amplitude ratio of the two candidate peaks
    def ratio(arr):
        i127 = int(np.argmin(np.abs(ys - 1.27)))
        i63 = int(np.argmin(np.abs(ys - 0.63)))
        return float(arr[i127] / arr[i63])
    out["ratio_127_over_063_no_gain"] = ratio(g0)
    out["ratio_127_over_063_with_gain"] = ratio(g1)
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', 'notes', 'q21-gaincheck.json'), 'w'), indent=1)


main()
