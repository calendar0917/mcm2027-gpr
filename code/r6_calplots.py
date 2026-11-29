"""P1.1 format items: per-channel amplitude/phase response curves, representative
before/after waveform and spectrum, and the full 63-channel delay/gain table."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from calcomp import calibrate, response, apply_cal, trace
from gload import load_group, groups, ref_lfm, NPS, FS

C = response(calibrate())
Q = json.load(open('notes/q1-numbers.json'))['report']['cal']
tau = np.array(Q['tau_med_ns']); gain = np.array(Q['gain_db'])
keep = np.ones(64, bool); keep[27] = False

# full table
rows = [dict(ch=int(k), tau_ns=round(float(tau[k]),3), gain_db=round(float(gain[k]),2)) for k in range(64) if keep[k]]
json.dump(rows, open('notes/r6-caltable.json','w'), indent=1)

# response curves for the 63 channels: C[k] = (gain curve, phase vs f)
f = np.linspace(0.3e9, 1.7e9, 300)
fig, ax = plt.subplots(1, 2, figsize=(7.0, 2.5))
for ch in range(64):
    if not keep[ch]: continue
    R = C[ch] if isinstance(C, (list, tuple, np.ndarray)) else None
    if R is None: break
    g = np.abs(R); ph = np.unwrap(np.angle(R))
    idx = np.linspace(0, len(R)-1, len(f)).astype(int)
    ax[0].plot(f/1e9, 20*np.log10(np.maximum(g[idx],1e-6)), lw=.25, color='C0', alpha=.5)
    ax[1].plot(f/1e9, ph[idx], lw=.25, color='C1', alpha=.5)
for a,xl,yl in ((ax[0],'frequency (GHz)','gain (dB)'),(ax[1],'frequency (GHz)','phase (rad, unwrapped)')):
    a.set_xlabel(xl); a.set_ylabel(yl); a.grid(alpha=.25)
fig.suptitle('Per-channel complex calibration response $K_i(f)$ (63 live channels)', fontsize=8)
fig.tight_layout(); fig.savefig('figures/fig9_calresponse.png', dpi=300); plt.close(fig)

# before/after waveform and spectrum for representative channel 36
X, _ = load_group('附件2-测距数据/空场数据', 'data1', nper=3)
x = trace(X)
xc = apply_cal(x, C)
ch = 36
fig, ax = plt.subplots(2, 2, figsize=(7.0, 4.0))
ax[0,0].plot(np.arange(120)/FS*1e9, x[ch,:120]/np.abs(x[ch,:120]).max(), lw=.7, label='raw')
ax[0,0].plot(np.arange(120)/FS*1e9, xc[ch,:120]/np.abs(xc[ch,:120]).max(), lw=.7, label='calibrated')
ax[0,0].set_xlabel('time (ns)'); ax[0,0].set_ylabel('normalised amplitude'); ax[0,0].legend(fontsize=6)
ax[0,0].set_title('(a) direct-wave window, channel 36')
fr = np.fft.rfftfreq(NPS, 1/FS)/1e9
for a, dat, lab, c in ((ax[1,0], x[ch,:NPS],'raw','C0'),(ax[1,1], xc[ch,:NPS],'calibrated','C1')):
    sp = np.abs(np.fft.rfft(dat)); m=(fr>=0.2)&(fr<=2.0)
    a.plot(fr[m], 20*np.log10(np.maximum(sp[m],1e-9)), lw=.7, color=c)
    a.set_xlabel('frequency (GHz)'); a.set_ylabel('|X(f)| (dB)'); a.grid(alpha=.25)
    a.set_title('(b)/(c) spectrum, '+lab)
ax[0,1].axis('off')
fig.tight_layout(); fig.savefig('figures/fig10_beforeafter.png', dpi=300); plt.close(fig)
print('wrote 2 figures and 63-row table', flush=True)
