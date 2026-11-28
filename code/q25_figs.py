import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import envmig as em

D = np.load('scratch/q25_map_wall.npz'); xs, ys, iw = D['xs'], D['ys'], D['img']
M = np.load('scratch/q25_map_metal.npz'); im = M['img']
P = np.load('scratch/q25_profs.npz'); pw, pm, pe = P['wall'].mean(0), P['metal'].mean(0), P['empty'].mean(0)

fig, ax = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
for a, img, t in ((ax[0], iw, 'wall (33 shots)'), (ax[1], im, 'metal (27 shots)')):
    v = 20 * np.log10(np.maximum(img, img.max() * 1e-4))
    im_ = a.imshow(v, cmap='turbo', aspect='auto', extent=[xs[0] * 100, xs[-1] * 100, ys[-1] * 100, ys[0] * 100],
                   vmin=np.percentile(v, 60), vmax=v.max())
    a.set_title(t); a.set_xlabel('x (cm)'); a.grid(alpha=.25)
    a.axhline(123, color='w', ls='--', lw=.8)
ax[0].set_ylabel('apparent y (cm)')
fig.colorbar(im_, ax=ax, label='dB', shrink=.85)
fig.tight_layout(); fig.savefig('figures/fig7_xoy_sections.png', dpi=170)

fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
y = P['ys']
for p, t, c in ((pw, 'wall 33', 'C3'), (pm, 'metal 27', 'C1'), (pe, 'empty 10', 'C0')):
    ax[0].plot(y, p, c, lw=1.2, label=t)
ax[0].set_xlabel('apparent y (m)'); ax[0].set_ylabel('$\\sum|z|$ (direct wave = 1/ch)')
ax[0].legend(fontsize=8); ax[0].grid(alpha=.25)
ax[1].plot(y, pw - pm, 'k', lw=1.2)
ax[1].axhline(0, color='0.6', lw=.8)
ax[1].set_xlabel('apparent y (m)'); ax[1].set_ylabel('wall $-$ metal')
ax[1].set_title('differential: what the wall adds'); ax[1].grid(alpha=.25)
fig.tight_layout(); fig.savefig('figures/fig8_profiles_diff.png', dpi=170)

J = json.load(open('notes/q25-inject.json'))
print('inject keys', list(J)[:12])
