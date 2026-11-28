"""Is the 16-way per-shot structure a spatial scan with 5 cm steps?

Test on the direct wave only: a trace's direct delay is |Tx-Rx|/c, which DOES NOT
change with a common translation, while the wall echo changes by 2*d/c.  We
therefore measure the wall-echo delay per (file, column) and see how it varies.
"""
import sys; sys.path.insert(0, 'code')
import numpy as np
from gload3 import tags, load_shot
import sar3d
sar3d.init_cal()
z = sar3d.cal_profiles(load_shot('wall', tags('wall')[0]))
for k in range(8):
    row = []
    for a in range(8):
        c = z[k * 8 + a]
        # echo peak after 6 ns
        seg = np.abs(c)[2400:3600]
        i = int(np.argmax(seg)) + 2400
        row.append(i)
    print('file', k, 'echo peak samples', row)
