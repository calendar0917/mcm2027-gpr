"""Test 1c: does per-channel normalisation + time gate + range gain expose a compact
metal target in the 27-shot sum?  (Same operator, different conditioning.)
"""
import sys, os, json
sys.path.insert(0,'code')
import numpy as np, geo_att3 as G
import t1_xmap as T
from gload import NPS
KEEP=np.nonzero(G.KEEP)[0]

def prep(z, gate=10, gain=None):
    pk=np.abs(z[:,:20]).max(axis=1); pk=np.where(pk>0,pk,1.0)
    q=z/pk[:,None]
    q[:,:gate]=0
    if gain is not None:
        t=np.arange(NPS)/4e9
        q=q*gain(t)
    return q

def img(z,sx,xs,ys):
    rx=np.column_stack([G.LOC_X[KEEP]+sx,G.LOC_Z[KEEP]])
    tx=np.array([G.LOC_X[G.TX_CH]+sx,G.LOC_Z[G.TX_CH]])
    XX,YY=np.meshgrid(xs,ys)
    dtx=np.sqrt((XX-tx[0])**2+YY**2+tx[1]**2); acc=np.zeros(XX.shape)
    for k,ch in enumerate(KEEP):
        drx=np.sqrt((XX-rx[k,0])**2+YY**2+rx[k,1]**2)
        idx=(dtx+drx)/T.C0*T.FS
        i0=np.floor(idx).astype(int)%NPS; fr=idx-np.floor(idx)
        acc+=np.abs(z[ch][i0]*(1-fr)+z[ch][(i0+1)%NPS]*fr)
    return acc

Z=np.load('scratch/q25_z27_metal.npy'); n=Z.shape[0]
sx=np.array([G.stage_x(j,n,'metal') for j in range(n)])
xs=np.arange(-0.25,1.61,0.01); ys=np.arange(0.20,2.61,0.02)
for tag,gain in (('norm_gate',None),('norm_gate_gain',lambda t:(np.maximum(t,0.6e-7)/0.6e-7)**0.79)):
    acc=np.zeros((len(ys),len(xs)))
    for j in range(n):
        acc+=img(prep(Z[j],gain=gain),sx[j],xs,ys)
    np.savez('scratch/t1_variant_%s.npz'%tag,xs=xs,ys=ys,img=acc)
    N=acc/acc.max(); ch=' .:-=+*#%@'
    print('===',tag,' max at x=%.2f y=%.2f'%(xs[np.unravel_index(acc.argmax(),acc.shape)[1]],ys[np.unravel_index(acc.argmax(),acc.shape)[0]]))
    for yi in range(0,len(ys),5):
        print('y=%.2f |%s|'%(ys[yi],''.join(ch[min(9,int(N[yi,xi]*9.999))] for xi in range(0,len(xs),5))))
