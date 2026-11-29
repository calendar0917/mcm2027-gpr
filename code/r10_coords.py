"""Reviewer action 1: one coordinate-consistent table reconciling 2.2 and 3.1."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
OFF=0.114
V=np.load('scratch/q25_vol_wall.npz'); xs,ys,zs=V['xs'],V['ys'],V['zs']
Vn=V['V']/V['V'].max(); db=20*np.log10(np.maximum(Vn,1e-6))
P=np.load('scratch/q25_profs.npz'); yp=P['ys']; w=P['wall'].mean(0); e=P['empty'].mean(0); m=P['metal'].mean(0)
def prom(r,y0,w0=0.3):
    i=int(np.argmin(abs(yp-y0))); mk=(abs(yp-y0)>w0)&(abs(yp-y0)<3*w0)
    return round(float(20*np.log10(r[i]/np.median(r[mk]))),2)
out={'zero_point_m':OFF,'grid_m':0.005,'precision_m':0.05}
rows=[]
# near lobe: 2-D differential + 3-D near band
i=int(np.argmin(abs(yp-0.30)))
rows.append(dict(feature='near lobe (2-D differential)',section='2.2 / 11.4',
   raw_m=0.30, corr_m=round(0.30+OFF,3), control_sig_db=prom(e,0.30), target_sig_db=prom(w,0.30),
   verdict='wall-specific; A not uniquely located'))
i3=np.argmax(Vn[:, ys>=0.25, :][:, :, :].max(axis=(0,2))) if False else None
vband=Vn[:, (ys>=0.25)&(ys<=0.70), :].max(axis=(0,1))
jx=int(np.argmax(vband)); jy=int(np.argmax(Vn[:, :, jx][:, :])) if False else None
rows.append(dict(feature='near band (3-D volume)',section='3.1 / 12.1',
   raw_m=round(float(ys[np.argmax(Vn[:, (ys>=0.25)&(ys<=0.70), :].sum(axis=(0,2)))]),3),
   corr_m=None, control_sig_db=None, target_sig_db=round(float(20*np.log10(vband.max()/np.median(vband))),2),
   verdict='same volume feature as row 1, not a second wall'))
# 1.23 ridge
rows.append(dict(feature='1.23 m ridge',section='2.2 / 11.4',
   raw_m=1.27, corr_m=round(1.27+OFF,3), control_sig_db=prom(e,1.23), target_sig_db=prom(w,1.27),
   verdict='not detected: stronger in empty field (8.1 dB)'))
rows.append(dict(feature='far band 1.26 (3-D)',section='3.1 / 12.1',
   raw_m=1.26, corr_m=round(1.26+OFF,3), control_sig_db=None, target_sig_db=None,
   verdict='SAME 1.23 m ridge measured by a different estimator; not independent evidence'))
rows.append(dict(feature='far band 1.70 (3-D)',section='3.1 / 12.1',
   raw_m=1.70, corr_m=round(1.70+OFF,3), control_sig_db=None, target_sig_db=None,
   verdict='shoulder of the same background ridge; IQR 0.12 m; not a wall'))
out['rows']=rows
json.dump(out,open('notes/r10-coords.json','w'),indent=1)
for r in rows: print(r)
