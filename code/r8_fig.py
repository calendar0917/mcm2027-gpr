import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
xs=np.load('scratch/q25_vol_wall.npz')['xs']; ys=np.load('scratch/q25_vol_wall.npz')['ys']
fig,ax=plt.subplots(2,3,figsize=(7.2,4.6))
for r,scene in enumerate(('wall','metal')):
    xy=np.load(f'scratch/r8_{scene}_xy.npy'); xz=np.load(f'scratch/r8_{scene}_xz.npy'); yz=np.load(f'scratch/r8_{scene}_yz.npy')
    for c,(img,ext,xl,yl) in enumerate(((xy,[xs[0]*100,xs[-1]*100,ys[-1]*100,ys[0]*100],'x (cm)','$y_a$ (cm)'),
                                        (xz,[xs[0]*100,xs[-1]*100,80,25],'x (cm)','z (cm)'),
                                        (yz,[ys[0]*100,ys[-1]*100,80,25],'$y_a$ (cm)','z (cm)'))):
        a=ax[r,c]
        a.imshow(img,cmap='turbo',aspect='auto',extent=ext,vmin=-40,vmax=0)
        a.set_xlabel(xl); a.set_ylabel(yl)
        if r==0: a.set_title(('XY','XZ','YZ')[c]+' wall')
        else: a.set_title(('XY','XZ','YZ')[c]+' metal')
fig.tight_layout(); fig.savefig('figures/fig11_3d_orthogonal.png',dpi=300); plt.close(fig)
print('ok')
