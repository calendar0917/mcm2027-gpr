"""Cross-shot coherence gain in three depth bands.

If a reflector is phase-stable over the 33 shots, the coherent stack lowers the noise
floor by ~sqrt(33) = 15 dB while the peak survives; if the shots are mutually incoherent
there, the peak is destroyed by the same factor and the net gain is ~0 dB.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import geo_att3 as G

C0, FS = 3e8, 4e9
bA = np.sqrt((G.LOC_X - G.LOC_X[G.TX_CH]) ** 2 + (G.LOC_Z - G.LOC_Z[G.TX_CH]) ** 2)
BANDS = {'A': (0.36, 0.51), 'B': (1.15, 1.35), 'ctrl': (0.28, 0.32)}


def main():
    Z = np.load('scratch/q25_z33.npy')
    N = Z.shape[0]
    pk = np.abs(Z[np.arange(N)[:, None], np.arange(64)[None, :],
                  np.argmax(np.abs(Z[:, :, :20]), axis=2)])
    pk = np.where(pk > 0, pk, 1)
    Z = Z / pk[:, :, None]
    ys = np.arange(0.20, 2.60, 0.005)
    P = np.zeros((N, len(ys)), complex)
    for i, y in enumerate(ys):
        tau = np.sqrt(bA ** 2 + 4 * y ** 2) / C0
        idx = tau * FS
        i0 = np.floor(idx).astype(int) % 4000
        fr = idx - np.floor(idx)
        v = Z[:, np.arange(64), i0] * (1 - fr) + Z[:, np.arange(64), (i0 + 1) % 4000] * fr
        P[:, i] = v[:, G.KEEP].sum(axis=1)
    S = P.mean(axis=0)
    I = np.abs(P).mean(axis=0)
    out = {'n_shots': int(N)}
    for tag, (lo, hi) in BANDS.items():
        m = (ys >= lo) & (ys <= hi)
        single = np.abs(P[:, m])
        floor_s = float(np.median(single))
        peak_s = float(np.mean(single.max(axis=1)))
        floor_c = float(np.median(np.abs(S[m])))
        peak_c = float(np.max(np.abs(S[m])))
        i_pk = int(np.argmax(np.abs(S[m])))
        out[tag] = dict(
            band=[lo, hi],
            floor_single=round(floor_s, 5), floor_coh=round(floor_c, 5),
            peak_single=round(peak_s, 5), peak_coh=round(peak_c, 5),
            gain_floor_db=round(float(20 * np.log10(floor_c / floor_s)), 2),
            gain_peak_db=round(float(20 * np.log10(peak_c / peak_s)), 2),
            net_db=round(float(20 * np.log10(peak_c / peak_s) - 20 * np.log10(floor_c / floor_s)), 2),
            coh_factor_at_peak=round(float(peak_c / np.abs(P[:, m]).mean(axis=0)[i_pk]), 3),
            y_peak=round(float(ys[m][i_pk]), 3),
            snr_coh_db=round(float(20 * np.log10(peak_c / floor_c)), 2),
            snr_single_db=round(float(20 * np.log10(peak_s / floor_s)), 2))
        print(tag, json.dumps(out[tag]), flush=True)
    # mean cross-shot phase stability in each band (unit-phasor magnitude)
    for tag, (lo, hi) in BANDS.items():
        m = (ys >= lo) & (ys <= hi)
        i = int(np.argmax(np.abs(S[m])))
        v = P[:, m][:, i]
        out[tag]['phasor_mag'] = round(float(np.abs(v.mean()) / np.abs(v).mean()), 3)
    np.save('scratch/q26_S.npy', S)
    json.dump(out, open('notes/q26-cohgain.json', 'w'), indent=1)
    print(json.dumps({k: (v if not isinstance(v, dict) else v.get('net_db')) for k, v in out.items()}))


main()
