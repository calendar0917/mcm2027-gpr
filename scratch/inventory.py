import sys, os, glob, json, collections
sys.path.insert(0,'/home/calendar/code/mcm-2027/code')
from read_dat import read_dat
import numpy as np
ROOT='/home/calendar/code/mcm-2027/data/A题/附件'
rows=[]
for top in ['附件2-测距数据/空场数据','附件2-测距数据/金属板数据','附件2-测距数据/墙体数据','附件3-成像数据/墙体']:
    for g in sorted(os.listdir(f'{ROOT}/{top}')):
        gd=f'{ROOT}/{top}/{g}'
        if not os.path.isdir(gd): continue
        for f in sorted(os.listdir(gd)):
            p=f'{gd}/{f}'
            if not f.endswith('.dat'): continue
            sz=os.path.getsize(p)
            pk,sy=read_dat(p) if sz>0 else ([],[])
            rows.append(dict(top=top,group=g,file=f,size=sz,npk=len(pk),
                             shapes=[list(x.shape) for x in pk],syncs=[int(s) for s in sy],
                             mx=[float(np.abs(x).max()) for x in pk],
                             means=[float(x.mean()) for x in pk]))
# metal scene: files are laid flat in one object? list
mroot=f'{ROOT}/附件3-成像数据/金属柱和金属铲'
for f in sorted(os.listdir(mroot)):
    if not f.endswith('.dat'): continue
    p=f'{mroot}/{f}'; sz=os.path.getsize(p)
    pk,sy=read_dat(p) if sz>0 else ([],[])
    rows.append(dict(top='附件3-成像数据/金属柱和金属铲',group='*flat*',file=f,size=sz,npk=len(pk),
                     shapes=[list(x.shape) for x in pk],syncs=[int(s) for s in sy],
                     mx=[float(np.abs(x).max()) for x in pk],means=[float(x.mean()) for x in pk]))
json.dump(rows,open('/home/calendar/code/mcm-2027/scratch/inventory.json','w'))
print(len(rows))
