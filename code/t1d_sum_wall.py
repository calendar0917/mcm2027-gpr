"""63-channel 33-shot summed image of the WALL scene: is the B ridge flat (1.14 deg)? """
import sys, os, json
sys.path.insert(0,'code')
import numpy as np, geo_att3 as G, t1_xmap as T
Z=np.load('scratch/q25_z33.npy'); n=Z.shape[0]
sx=np.array([G.stage_x(j,n,'wall') for j in range(n)])
xs=np.arange(-0.25,1.61,0.01); ys=np.arange(0.20,2.61,0.02)
acc=np.zeros((len(ys),len(xs)))
for j,z in enumerate(Z):
    acc+=T.img_shot(z,sx[j],xs,ys)
np.savez('scratch/t1_sum_wall.npz',xs=xs,ys=ys,img=acc)
out={}
for tag,lo,hi in (('near',0.25,0.60),('mid',0.60,1.10),('far',1.05,1.60),('far2',1.60,2.40)):
    m=(ys>=lo)&(ys<=hi); sub=acc[m]; yy=ys[m][np.argmax(sub,axis=0)]
    vals,cnt=np.unique(np.round(yy,2),return_counts=True)
    mode=vals[cnt.argmax()]; mask=np.round(yy,2)==mode
    k,_=np.polyfit(xs,yy,1); k2,_=np.polyfit(xs[mask],yy[mask],1) if mask.sum()>3 else (np.nan,np.nan)
    out[tag]=dict(y_med=round(float(np.median(yy)),3),slope=round(float(k),3),
                  ang_deg=round(float(np.degrees(np.arctan(k))),2),
                  mode_y=round(float(mode),2),mode_frac=round(float(mask.mean()),2),
                  slope_mode=round(float(k2),3))
    print(tag,out[tag],flush=True)
json.dump(out,open('notes/t1-sum-wall.json','w'),indent=1)
