import sys,re,os,json; sys.path.insert(0,'/home/calendar/code/mcm-2027/code')
import numpy as np, pickle
from gload import load_group, FS, ROOT, groups
from q1suppress import normalised
from ranging import plane_delays
from scipy.signal import hilbert
base=pickle.load(open('/home/calendar/code/mcm-2027/scratch/empty_base.pkl','rb'))
zb=hilbert(base,axis=1)
ys=np.arange(0.2,1.35,0.005)
keep=np.ones(64,bool); keep[27]=False
def profile(r):
    out=np.zeros(len(ys))
    for k,y in enumerate(ys):
        tau,_=plane_delays(y); idx=np.clip((tau*FS).astype(int),0,3998); fr=tau*FS-idx
        out[k]=np.abs(r[np.arange(64),idx]*(1-fr)+r[np.arange(64),idx+1]*fr)[keep].sum()
    return out
def pk(s,lo=0.25,hi=1.15):
    m=(ys>=lo)&(ys<=hi); i=np.argmax(s[m]); yy=ys[m]
    if 0<i<len(yy)-1:
        a,b,c=s[m][i-1],s[m][i],s[m][i+1]; den=a-2*b+c
        return yy[i]+(0.5*(a-c)/den if den else 0)*(yy[1]-yy[0])
    return yy[i]
all_rows={}
for sub in ['墙体数据','金属板数据']:
    gl=[(g,int(re.search(r'(\d+)cm',g).group(1))) for g,_ in groups('附件2-测距数据/'+sub)]
    st=[]
    for g,d in gl:
        X,_=load_group('附件2-测距数据/'+sub,g)
        p=normalised(X); z=hilbert(p,axis=1)
        al=np.array([np.vdot(zb[i],z[i])/np.vdot(zb[i],zb[i]) for i in range(64)])
        st.append(z-al[:,None]*zb)
    st=np.array(st)
    med=np.median(st,axis=0)
    rows=[]
    for (g,d),s in zip(gl,st):
        rows.append((d/100,pk(profile(np.abs(s-med)))))
    all_rows[sub]=rows
    dd=np.array([a for a,b in rows]); yy=np.array([b for a,b in rows])
    A=np.column_stack([np.ones(len(dd)),dd]); sol,*_=np.linalg.lstsq(A,yy,rcond=None)
    res=yy-A@sol
    print(f'{sub}: slope {sol[1]:.3f} offset {sol[0]*100:+.1f}cm corr {np.corrcoef(dd,yy)[0,1]:.3f} rmse {np.sqrt(np.mean(res**2))*100:.1f}cm max|e| {np.max(np.abs(res))*100:.1f}cm')
    print('   pts:',[(round(a*100),round(b*100)) for a,b in rows])
