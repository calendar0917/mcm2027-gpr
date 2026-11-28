"""Per-channel echo-path delay error, estimated on the 20 known-distance groups.

For a plane at distance d the geometry predicts lag L_k = sqrt(b_k^2+4d^2)/c * fs for
channel k.  Find the compressed-envelope peak inside a window around L_k and record the
residual.  The MEDIAN over the 20 groups is the channel's systematic delay error; its
spread across channels is what breaks coherent focusing.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group, groups

C0, FS = 3e8, 4e9
bA = np.sqrt((G.LOC_X - G.LOC_X[G.TX_CH]) ** 2 + (G.LOC_Z - G.LOC_Z[G.TX_CH]) ** 2)


def main():
    W = 20                      # +-5 ns search window
    d_all = {}
    peaks = {}
    for g, _ in groups('附件2-测距数据/墙体数据'):
        d = float(g.split('-')[-1].replace('cm', '')) / 100
        X, _ = load_group('附件2-测距数据/墙体数据', g)
        z = ap.profiles(X)
        L = np.sqrt(bA ** 2 + 4 * d ** 2) / C0 * FS
        env = np.abs(z)
        row = np.full(64, np.nan); amp = np.full(64, np.nan)
        for k in range(64):
            if not G.KEEP[k]:
                continue
            lo = max(int(L[k]) - W, 7)
            hi = int(L[k]) + W
            if hi <= lo:
                continue
            j = lo + int(np.argmax(env[k, lo:hi]))
            row[k] = j - L[k]
            amp[k] = env[k, j] / (np.median(env[k, 10:80]) + 1e-9)
        d_all[g] = row; peaks[g] = amp
        print(g, 'delta samples median %.2f spread %.2f' % (np.nanmedian(row[G.KEEP]), np.nanstd(row[G.KEEP])), flush=True)
    D = np.stack([d_all[g] for g in d_all])          # (20,64)
    med = np.nanmedian(D, axis=0)
    mad = np.nanmedian(np.abs(D - med), axis=0) * 1.4826
    out = {}
    kk = G.KEEP
    out['common_ns'] = round(float(np.median(med[kk]) / FS * 1e9), 3)
    out['spread_ns_rms'] = round(float(np.std(med[kk]) / FS * 1e9), 3)
    out['spread_ns_mad'] = round(float(np.median(mad[kk]) / FS * 1e9), 3)
    out['spread_samples'] = round(float(np.std(med[kk])), 2)
    out['per_channel_samples'] = [round(float(v), 2) for v in med]
    out['per_channel_amp'] = [round(float(v), 1) for v in np.nanmedian(np.stack([peaks[g] for g in peaks]), axis=0)]
    print(json.dumps({k: v for k, v in out.items() if not isinstance(v, list)}, indent=1))
    print('per-channel median delay error (samples):', out['per_channel_samples'])
    np.save('scratch/q25_chanerr.npy', med)
    json.dump(out, open('notes/q25-chanerr.json', 'w'), indent=1)


main()
