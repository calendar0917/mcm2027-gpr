"""Figures for Q2 (2-D section + gain comparison) and Q3 (depth profile)."""
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

XAX = np.arange(-0.20, 1.401, 0.01); YAX = np.arange(0.0, 2.501, 0.01)

# ---- Q2.2: two stacked sections, no gain vs range gain ----------
fig, ax = plt.subplots(1, 2, figsize=(11, 6.2), sharey=True)
for a, (A, ttl) in enumerate([('scratch/q2_stack_a0.00.npy', 'no range gain'),
                              ('scratch/q2_stack_a0.79.npy', 'range gain $g(\\tau)=(\\tau/\\tau_0)^{0.79}$')]):
    I = np.load(A)
    I = 20 * np.log10(I / I.max() + 1e-6)
    ax[a].imshow(I, extent=[XAX[0]*100, XAX[-1]*100, YAX[-1]*100, YAX[0]*100],
                 aspect='auto', cmap='inferno', vmin=-25, vmax=0)
    ax[a].set_title(ttl); ax[a].set_xlabel('x (cm)')
    ax[a].axhline(10.5, color='cyan', lw=.8, ls='--')
    ax[a].axhline(35, color='cyan', lw=.8, ls=':')
ax[0].set_ylabel('y (cm)  (normal distance from array plane)')
fig.suptitle('Q2.2  2-D section, 20 wall records coherently stacked, row 4')
fig.tight_layout(); fig.savefig('figures/fig4_q2_section.png', dpi=140)

# ---- Q3.1: depth profile of the 33 wall shots -------------------
d = np.load('scratch/q3_depth_wall.npy'); ys, v = d[0], d[1]
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(ys * 100, 20 * np.log10(v + 1e-6), 'b', lw=1.2)
for y0, lab in [(26, 'front face A'), (130, 'face B')]:
    ax.axvline(y0, color='r', lw=.8, ls='--')
    ax.text(y0 + 2, 30*np.log10(v.max()) - 2, lab, color='r', fontsize=8)
ax.set_xlabel('y (cm)'); ax.set_ylabel('|I| (dB)'); ax.grid(alpha=.3)
ax.set_title('Q3.1  coherent depth profile, 33 wall shots x 63 channels, calibrated chain')
fig.tight_layout(); fig.savefig('figures/fig5_q3_depth.png', dpi=140)
print('ok')
