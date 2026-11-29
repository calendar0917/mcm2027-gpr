"""Verify the verifier's central claim: an ANALYTIC reference matched filter produces a clean
main lobe, while the real reference suffers a cos(2*pi*fs*tau) weighting."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from scipy.signal import hilbert
from gload import load_group, ref_lfm, NPS, FS

ROOT = '附件2-测距数据/墙体数据'
s = ref_lfm(NPS)
sa = hilbert(s)
mask = np.hstack([np.ones(NPS//2+1), np.zeros(NPS//2-1)]) * 2
res = {}
for g in ['data1-42cm', 'data4-62cm', 'data6-121cm']:
    X, _ = load_group(ROOT, g, nper=3)
    # analytic signal of each period, coherently averaged over 3 periods
    Z = np.mean([np.fft.ifft(np.fft.fft(X[:, k*NPS:(k+1)*NPS], axis=-1) * mask, axis=-1)
                 for k in range(3)], axis=0)
    out = {}
    for tag, ref in (('real', s), ('analytic', sa)):
        F = np.fft.fft(Z, axis=-1) * np.conj(np.fft.fft(ref, NPS))[None, :]
        c = np.fft.ifft(F, axis=-1)
        env = np.abs(c)
        peak = env.max(); med = np.median(env)
        j = np.unravel_index(env.argmax(), env.shape)
        ch = j[0]; e = env[ch]; jj = j[1]
        half = e[jj] / 2
        L = jj
        while L > 0 and e[L] > half: L -= 1
        Rr = jj
        while Rr < NPS-1 and e[Rr] > half: Rr += 1
        out[tag] = dict(peak_over_median=round(float(peak/med), 1),
                        peak_lag=int(j[1]), peak_ch=int(ch),
                        width_samples=int(Rr-L),
                        corr=round(float(peak/np.sqrt((np.abs(ref)**2).sum() *
                                                      np.mean(np.abs(Z)**2) * NPS)), 3))
    res[g] = out
    print(g, json.dumps(out), flush=True)
json.dump(res, open('notes/r1-analytic-mf.json','w'), indent=1)
