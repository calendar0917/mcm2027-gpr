"""Judge/GPT-requested registered complex differential back-projection.

Metal shot j and wall shot j+4 sit at the SAME absolute scene x
(metal x_j = 5(j-1) cm, wall x_j = -20+5(j-1) cm, so 5(j-1) = -20+5(k-1) -> k = j+4).
We register the two complex records on their direct waves, subtract, and migrate the
residual with the SAME coherent operator.  Null: even-packet minus odd-packet average
inside the metal scene, i.e. two records that should be identical.
"""
import sys, os, json, glob, re
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from scipy.signal import hilbert
from read_dat import read_dat
from gload import ref_lfm, find_period_offset, NPS, FS
import geo_att3 as G
import r4_metal_image as R

C0 = G.C0
D3 = {'wall': 'data/A题/附件/附件3-成像数据/墙体', 'metal': 'data/A题/附件/附件3-成像数据/金属柱和金属铲'}
S = ref_lfm(NPS)
SA = np.fft.fft(hilbert(S))


def load_scene(scene, npk=3):
    """-> complex period-averaged MF profiles (nshot,64,NPS), direct lag L, traces"""
    paths = sorted(glob.glob(D3[scene] + '/*.dat'))
    tags = sorted({re.sub(r'_\d+\.dat$', '', os.path.basename(p)) for p in paths})
    C, L, E = [], [], []
    for tag in tags:
        files = [f'{D3[scene]}/{tag}_{k}.dat' for k in range(8)]
        if any((not os.path.exists(p)) or os.path.getsize(p) <= 64 for p in files):
            continue
        pk_all = [read_dat(p)[0] for p in files]
        nav = min(len(pk) for pk in pk_all)
        n = min(npk, nav)
        X = np.zeros((64, n * 16000))
        for k, pk in enumerate(pk_all):
            for p in range(n):
                X[k*8:k*8+8, p*16000:(p+1)*16000] = pk[p]
        phi, _ = find_period_offset(X)
        phi %= NPS
        Y = np.roll(X, -phi, axis=1)[:, :n*4*NPS]
        CP = np.fft.ifft(np.fft.fft(Y.reshape(64, -1, NPS), axis=-1) *
                         np.conj(SA)[None, None, :], axis=-1)
        C.append(CP.mean(axis=1))
        E.append(CP)                      # keep per-period for the null
        L.append(R.signed_direct_lag(CP.mean(axis=1))[0])
    return np.stack(C), np.stack(L), E, tags


W, Lw, _, tw = load_scene('wall')
M, Lm, Mp, tm = load_scene('metal')
print('wall', W.shape, 'metal', M.shape, flush=True)

# --- register on the direct wave: per channel complex ratio, plus sub-sample lag from L
def register(A, La, B, Lb):
    """scale A so that its direct wave matches B's (complex), per shot and channel."""
    out = np.empty_like(A)
    for j in range(A.shape[0]):
        sh = int(round(np.median(Lb[j] - La[j])))
        A2 = np.roll(A[j], sh, axis=-1) if sh else A[j]
        # complex gain from the direct-wave peak of each channel
        ia = R.signed_direct_lag(A2)[1]
        ib = R.signed_direct_lag(B[j])[1]
        g = ib / np.where(np.abs(ia) > 0, ia, 1)
        out[j] = A2 * g[:, None]
    return out

n = min(M.shape[0], W.shape[0] - 4)
Muse = M[:n]
Wuse = W[4:4+n]
Wreg = register(Wuse, Lw[4:4+n], Muse, Lm[:n])
D = Muse - Wreg                                   # complex differential
print('differential rms', float(np.abs(D).mean()), flush=True)

# --- null: even vs odd period average inside the metal scene
nulls = []
for j, CP in enumerate(Mp):
    if CP.shape[0] < 2:
        continue
    nper = CP.shape[1]
    if nper < 2:
        continue
    a = CP[:, 0:2, :].mean(axis=1)
    b = CP[:, 2:4, :].mean(axis=1) if nper >= 4 else CP[:, 1:2, :].mean(axis=1)
    Lb = R.signed_direct_lag(b)[0]
    bb = np.roll(b, int(round(np.median(R.signed_direct_lag(a)[0] - Lb))), axis=-1)
    ia = R.signed_direct_lag(a)[1]; ib = R.signed_direct_lag(bb)[1]
    g = ib / np.where(np.abs(ia) > 0, ia, 1)
    d = a - bb * g[:, None]
    if d.shape == (64, NPS):
        nulls.append(d)
print('null shapes', {x.shape for x in nulls}, 'count', len(nulls), flush=True)
Nnull = np.stack(nulls[:n])
print('null', Nnull.shape, flush=True)

# --- migrate both with the same operator
sx, tx, rx, td = R.geometry(n)
Ld = np.stack([Lm[j] for j in range(n)])
Vd, _ = R.migrate(D, Ld, tx, rx, td)
Vn, _ = R.migrate(Nnull, Ld, tx, rx, td)
Vcb, _ = R.migrate(Muse, Ld, tx, rx, td)   # coherent, no differential
ad, an, ac = np.abs(Vd), np.abs(Vn), np.abs(Vcb)
out = {}
for tag, a in (('diff', ad), ('null', an), ('coherent', ac)):
    k = np.unravel_index(a.argmax(), a.shape)
    out[tag] = dict(x=R.f(R.XS[k[2]]), y=R.f(R.YS[k[1]]), z=R.f(R.ZS[k[0]]),
                    amp=R.f(a[k]), over_median=R.f(a[k]/np.median(a)),
                    p999=R.f(np.percentile(20*np.log10(a/a.max()+1e-12), 99.9)))
    print(tag, out[tag], flush=True)
# search-region contrasts in the differential
for nm, (lo, hi) in (('cyl_far', (1.60, 2.10)), ('shovel_mid', (0.90, 1.40))):
    for tag, a in (('diff', ad), ('null', an)):
        m = (R.YS >= lo) & (R.YS <= hi)
        sub = a[:, m, :]
        kk = np.unravel_index(sub.argmax(), sub.shape)
        pk = R.f(sub[kk])
        bg = R.f(np.median(a[:, m, :]))
        out.setdefault('regions', {}).setdefault(nm, {})[tag] = dict(
            x=R.f(R.XS[kk[2]]), y=R.f(R.YS[m][kk[1]]), z=R.f(R.ZS[kk[0]]),
            rel=R.f(pk/sub.max()), contrast_db=R.f(20*np.log10(pk/max(bg,1e-30))))
out['n_pairs'] = int(n)
out['meta'] = 'metal shot j vs wall shot j+4 (same absolute x); null = even-odd packet average'
json.dump(out, open('notes/r12-diff.json', 'w'), indent=1)
print(json.dumps(out['regions'], indent=1))
