"""Real-vs-analytic matched filter on a REAL (not analytic-shifted) delayed echo.

Inject the nominal real LFM delayed by an integer number of samples into real empty-field
data after gating out the direct wave; compare the real-reference and analytic-reference
correlation peaks at the injected lag.  A real reference loses the peak when the carrier
phase at the delay is near 90 degrees; the analytic reference keeps it.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from scipy.signal import hilbert
from gload import load_group, ref_lfm, NPS, FS

X, _ = load_group('附件2-测距数据/空场数据', 'data1', nper=3)
s = ref_lfm(NPS); sa = hilbert(s)
base = X[36, :NPS].copy()
base[:10] = 0                       # gate the direct wave
out = {}
for lag in (16, 22, 35, 37, 39):
    x = np.zeros(NPS); x[:10] = 0
    x = 0.05 * np.roll(s, lag) + 0.001 * np.random.default_rng(lag).standard_normal(NPS)
    row = {}
    for tag, ref in (('real', s), ('analytic', sa)):
        c = np.fft.ifft(np.fft.fft(x) * np.conj(np.fft.fft(ref)))
        env = np.abs(c)
        w = np.arange(max(2, lag-4), lag+5)
        row[tag] = dict(peak_at_lag=round(float(env[lag]), 1),
                        max_in_window=round(float(env[w].max()), 1),
                        med=round(float(np.median(env[10:200])), 1))
        row[tag]['snr'] = round(row[tag]['max_in_window']/row[tag]['med'], 1)
    out[str(lag)] = row
    print(lag, json.dumps(row), flush=True)
json.dump(out, open('notes/r5-lfm-cos.json','w'), indent=1)
