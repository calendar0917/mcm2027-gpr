import sys,re,json,os,glob; sys.path.insert(0,'/home/calendar/code/mcm-2027/code')
import numpy as np
from gload import load_group, ROOT
from pipe import process_group, echo_delays
rows=[]
def dist(name):
    m=re.search(r'(\d+)cm',name); return int(m.group(1)) if m else None
for sub in ['空场数据','金属板数据','墙体数据']:
    top=f'附件2-测距数据/{sub}'
    for g in sorted(os.listdir(f'{ROOT}/{top}')):
        if not os.path.isdir(f'{ROOT}/{top}/{g}'): continue
        d=dist(g)
        X,_=load_group(top,g)
        p=process_group(X)
        t,a=echo_delays(p)
        sel=a>0.6*a.max()
        tmed=float(np.median(t[sel])) if sel.sum()>2 else float(np.median(t))
        rows.append(dict(set=sub,group=g,d=d,ref=p['ref'],tau_ns=tmed*1e9,amp=float(a.max()),
                         nsel=int(sel.sum()),med_amp=float(np.median(a))))
        print(f'{sub} {g:16s} d={d} ref={p["ref"]:2d} tau={tmed*1e9:6.2f} ns amp={a.max():.3f} sel={sel.sum()}',flush=True)
json.dump(rows,open('/home/calendar/code/mcm-2027/scratch/q1val.json','w'))
