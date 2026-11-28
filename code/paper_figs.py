"""All figures for the paper, regenerated from the final, verified numbers."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import geo_att3 as G
from scipy.signal import hilbert

FS = 4e9; C0 = 3e8
OUT = 'figures'
plt.rcParams.update({'font.size': 8, 'axes.titlesize': 8.5, 'legend.fontsize': 7,
                     'axes.grid': True, 'grid.alpha': .25, 'figure.dpi': 150})

# ---------------- F1: resolution of the compressed profile
Z = np.load('scratch/q25_z20.npy')
z = Z[0]
d0 = np.argmax(np.abs(z[:, :20]), axis=1)
q = z / np.abs(z[np.arange(64), d0])[:, None]
env = np.abs(q[36])
e0 = env / env.max()
fig, ax = plt.subplots(1, 2, figsize=(6.6, 2.3))
ax[0].plot(np.arange(400) / FS * 1e9, 20 * np.log10(np.maximum(e0[:400], 1e-6)), lw=.9)
ax[0].set_xlabel('lag (ns)'); ax[0].set_ylabel('|z| (dB, direct = 0 dB)')
ax[0].set_title('(a) calibrated compressed profile, ch 36')
ax[0].set_ylim(-45, 3)
w = e0[10:40]; i = int(np.argmax(w)) + 10
ab = np.nonzero(e0[i:] < e0[i] / np.sqrt(2))[0]
half = i + ab[0] if len(ab) else i + 2
ax[1].plot(np.arange(i - 6, i + 7), e0[i - 6:i + 7], 'o-', ms=3, lw=1)
ax[1].axhline(1 / np.sqrt(2), color='r', ls='--', lw=.8)
ax[1].axvspan(i, half, color='C1', alpha=.25)
ax[1].set_xlabel('lag (samples)'); ax[1].set_ylabel('normalised $|z|$')
ax[1].set_title('(b) $-3$ dB width = %.1f samples = %.2f ns' % (half - i, (half - i) / FS * 1e9))
fig.tight_layout(); fig.savefig(f'{OUT}/fig1_resolution.png'); plt.close(fig)
print('F1 half-width samples', half - i, flush=True)

# ---------------- F2: channel calibration
Q1 = json.load(open('notes/q1-numbers.json'))['report']
tau = np.array(Q1['cal']['tau_med_ns']); gain = np.array(Q1['cal']['gain_db'])
S = json.load(open('notes/q1-selfcheck.json'))['per_group']
fig, ax = plt.subplots(2, 2, figsize=(6.8, 4.0))
ax[0, 0].plot(tau, '.', ms=3); ax[0, 0].set_xlabel('channel'); ax[0, 0].set_ylabel(r'$\tau_i$ (ns)')
ax[0, 0].set_title('(a) estimated per-channel delay (ref 36); std %.1f ps' % Q1['cal']['tau_std_ps'])
ax[0, 1].plot(gain, '.', ms=3); ax[0, 1].set_xlabel('channel'); ax[0, 1].set_ylabel('gain (dB)')
ax[0, 1].set_title('(b) estimated per-channel gain; std %.2f dB' % Q1['cal']['gain_std_db'])
g = np.arange(len(S))
ax[1, 0].bar(g - .2, [s['coh_raw'] for s in S], .4, label='raw')
ax[1, 0].bar(g + .2, [s['coh_cal'] for s in S], .4, label='calibrated')
ax[1, 0].set_xlabel('empty-field group'); ax[1, 0].set_ylabel('inter-channel coherence')
ax[1, 0].set_title('(c) coherence before/after calibration'); ax[1, 0].legend()
ax[1, 1].bar(g - .2, [s['gain_raw'] for s in S], .4, label='raw')
ax[1, 1].bar(g + .2, [s['gain_cal'] for s in S], .4, label='calibrated')
ax[1, 1].axhline(10 * np.log10(63), color='r', ls='--', lw=.8, label='$10\\log_{10}63$')
ax[1, 1].set_xlabel('empty-field group'); ax[1, 1].set_ylabel('coherent gain (dB)')
ax[1, 1].set_title('(d) 63-channel coherent integral'); ax[1, 1].legend(fontsize=6)
fig.tight_layout(); fig.savefig(f'{OUT}/fig2_calibration.png'); plt.close(fig)
print('F2 mean coh raw/cal %.3f/%.3f, gain %.2f/%.2f dB' % (
    np.mean([s['coh_raw'] for s in S]), np.mean([s['coh_cal'] for s in S]),
    np.mean([s['gain_raw'] for s in S]), np.mean([s['gain_cal'] for s in S])), flush=True)

# ---------------- F3: ranging on 20 known distances
R = json.load(open('notes/q25-rmse.json'))
pg = R['per_group']; keys = sorted(pg, key=lambda k: pg[k]['true'])
t = np.array([pg[k]['true'] for k in keys]) * 100
fig, ax = plt.subplots(1, 2, figsize=(6.6, 2.4))
for v, c in (('V0', 'C0'), ('V1', 'C1'), ('V2', 'C2')):
    e = np.array([pg[k][v] for k in keys])
    ax[0].plot(t, t + e, 'o-', ms=3, lw=.8, color=c, label=v)
ax[0].plot([40, 125], [40, 125], 'k--', lw=.8, label='truth')
ax[0].set_xlabel('true distance (cm)'); ax[0].set_ylabel('estimated (cm)')
ax[0].set_title('(a) 20 ranging groups'); ax[0].legend(fontsize=6)
ax[1].hist(np.array([pg[k]['V0'] for k in keys]), bins=10, color='C0', alpha=.8)
ax[1].set_xlabel('error V0 (cm)'); ax[1].set_ylabel('count')
ax[1].set_title('(b) bias $-11.4$ cm, $\\sigma$ 1.6 cm, RMSE$_{deb}$ 1.6 cm')
fig.tight_layout(); fig.savefig(f'{OUT}/fig3_ranging.png'); plt.close(fig)

# ---------------- F4: wall profile with peaks, and Q2.1 gain
S3 = json.load(open('notes/q25-scene.json'))
P = np.load('scratch/q25_profs.npz'); ys = P['ys']
pw = P['wall'].mean(0)
G1 = json.load(open('notes/q21-gaincheck.json'))
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.5))
ax[0].plot(ys, pw, 'C3', lw=1.1, label='wall scene 33 shots')
for p in S3['wall']['abs_peaks']:
    ax[0].annotate('%.2f' % p['y'], (p['y'], p['val']), fontsize=6, ha='center',
                   xytext=(0, 4), textcoords='offset points')
ax[0].set_xlabel('apparent depth $y_a$ (m)'); ax[0].set_ylabel(r'$\sum_k|z_k|$ (direct = 1/ch)')
ax[0].set_title('(a) wall-scene profile and peak catalogue')
yy = [p['y'] for p in G1['factor_at_y']]; ff = [p['factor'] for p in G1['factor_at_y']]
ax[1].plot(yy, ff, 'C0', lw=1.2)
ax[1].set_xlabel('depth (m)'); ax[1].set_ylabel('gain factor')
ax[1].set_title('(b) Q2.1 gain $((y^2+t_0^2)/(y_0^2+t_0^2))^{\\alpha/2}$, $\\alpha$=0.79')
fig.tight_layout(); fig.savefig(f'{OUT}/fig4_wall_profile_gain.png'); plt.close(fig)

# ---------------- F5: injection self-test
I = json.load(open('notes/q25-inject.json'))
fig, ax = plt.subplots(1, 2, figsize=(6.6, 2.4))
for d, c in ((0.50, 'C0'), (1.90, 'C1')):
    rho = []; w = []
    for k, v in I['cases'].items():
        if not k.startswith('%.2f' % d):
            continue
        rho.append(float(k.split('_')[1].replace('dB', ''))); w.append(v['V0']['w_cm'])
    o = np.argsort(rho)[::-1]
    ax[0].plot(np.array(rho)[o], np.array(w)[o], 'o-', ms=3, color=c, label='inject %.2f m' % d)
ax[0].axhline(25, color='r', ls='--', lw=.8, label='25 cm criterion')
ax[0].axvline(I['real_wall_rho_db'], color='k', ls=':', lw=.8)
ax[0].set_xlabel('injected $-3$ dB level at the cube (dB)'); ax[0].set_ylabel('recovered $-3$ dB width (cm)')
ax[0].set_title('(a) width vs echo level'); ax[0].legend(fontsize=6)
ax[1].bar([0, 1], [0.51, 1.91], .35, color=['C0', 'C1'], label='recovered')
ax[1].plot([0, 1], [0.50, 1.90], 'k_', ms=18, mew=2, label='injected')
ax[1].set_xticks([0, 1]); ax[1].set_xticklabels(['0.50 m', '1.90 m'])
ax[1].set_ylabel('recovered depth (m)'); ax[1].set_ylim(0, 2.2)
ax[1].set_title('(b) depth recovery, $+1$ cm'); ax[1].legend(fontsize=6)
fig.tight_layout(); fig.savefig(f'{OUT}/fig5_injection.png'); plt.close(fig)

# ---------------- F6: 2-D xOy sections
D = np.load('scratch/q25_map_wall.npz'); xs, ys2, iw = D['xs'], D['ys'], D['img']
im_ = np.load('scratch/q25_map_metal.npz')['img']
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.9), sharey=True)
for a, img, t in ((ax[0], iw, '(a) wall scene, 33 shots'), (ax[1], im_, '(b) metal scene, 27 shots')):
    v = 20 * np.log10(np.maximum(img, img.max() * 1e-3))
    im2 = a.imshow(v, cmap='turbo', aspect='auto',
                   extent=[xs[0] * 100, xs[-1] * 100, ys2[-1] * 100, ys2[0] * 100],
                   vmin=np.percentile(v, 55), vmax=v.max())
    a.set_title(t); a.set_xlabel('$x$ (cm)')
ax[0].set_ylabel('apparent depth $y_a$ (cm)')
fig.colorbar(im2, ax=ax, label='dB', shrink=.9)
fig.tight_layout(); fig.savefig(f'{OUT}/fig6_xoy_sections.png'); plt.close(fig)

# ---------------- F7: three-scene profiles + differential
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.5))
pm = P['metal'].mean(0); pe = P['empty'].mean(0)
for p, lab, c in ((pw, 'wall (33)', 'C3'), (pm, 'metal (27)', 'C1'), (pe, 'empty field (10, att.2)', 'C0')):
    ax[0].plot(ys, p, c, lw=1, label=lab)
ax[0].set_xlabel('apparent depth $y_a$ (m)'); ax[0].set_ylabel(r'$\sum_k|z_k|$')
ax[0].set_title('(a) absolute profiles'); ax[0].legend(fontsize=6)
ax[1].plot(ys, pw - pm, 'k', lw=1.1)
ax[1].axhline(0, color='0.6', lw=.7)
ax[1].axvspan(0.25, 0.50, color='C2', alpha=.18)
ax[1].set_xlabel('apparent depth $y_a$ (m)'); ax[1].set_ylabel('wall $-$ metal')
ax[1].set_title('(b) same-batch differential')
fig.tight_layout(); fig.savefig(f'{OUT}/fig7_scene_diff.png'); plt.close(fig)

# ---------------- F8: 3-D volume slices
VW = np.load('scratch/q25_vol_wall.npz'); VM = np.load('scratch/q25_vol_metal.npz')
fig, ax = plt.subplots(1, 3, figsize=(7.0, 2.5))
vw = VW['V'].max(axis=0); vm = VM['V'].max(axis=0)
for a, img, t in ((ax[0], vw, '(a) wall: max over $z$'), (ax[1], vm, '(b) metal: max over $z$')):
    v = 20 * np.log10(np.maximum(img, img.max() * 1e-3))
    im3 = a.imshow(v, cmap='turbo', aspect='auto',
                   extent=[VW['xs'][0] * 100, VW['xs'][-1] * 100, VW['ys'][-1] * 100, VW['ys'][0] * 100],
                   vmin=np.percentile(v, 55), vmax=v.max())
    a.set_title(t); a.set_xlabel('$x$ (cm)')
ax[0].set_ylabel('$y_a$ (cm)')
fig.colorbar(im3, ax=ax[:2], label='dB', shrink=.9)
j = np.argmin(np.abs(VW['xs'] - 0.60))
ax[2].plot(VW['ys'] * 100, 20 * np.log10(np.maximum(VW['V'][:, :, j], VW['V'].max() * 1e-3)).max(axis=0), 'C3', lw=1, label='wall')
ax[2].plot(VM['ys'] * 100, 20 * np.log10(np.maximum(VM['V'][:, :, j], VM['V'].max() * 1e-3)).max(axis=0), 'C1', lw=1, label='metal')
ax[2].set_xlabel('$y_a$ (cm)'); ax[2].set_ylabel('dB'); ax[2].legend(fontsize=6)
ax[2].set_title('(c) $x$=60 cm depth cut')
fig.tight_layout(); fig.savefig(f'{OUT}/fig8_volume.png'); plt.close(fig)
print('figures written', flush=True)
