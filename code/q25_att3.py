"""Apply the validated chain to the wall scene (33 shots) and look for wall echoes out to 5 m."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload3 import tags, load_shot
from gload import load_group, groups
from q1suppress import normalised, empty_baseline

C0, FS = 3e8, 4e9
dxA = G.LOC_X - G.LOC_X[G.TX_CH]; dzA = G.LOC_Z - G.LOC_Z[G.TX_CH]
NG = 10


def plane_profile(q, ys):
    out = np.zeros(len(ys))
    for k, y in enumerate(ys):
        tau = np.sqrt(dxA ** 2 + dzA ** 2 + (2 * y) ** 2) / C0
        idx = tau * FS; i0 = np.floor(idx).astype(int) % 4000; fr = idx - np.floor(idx)
        v = q[np.arange(64), i0] * (1 - fr) + q[np.arange(64), (i0 + 1) % 4000] * fr
        out[k] = np.abs(v[G.KEEP]).sum()
    return out


def dpeak(z):
    return np.argmax(np.abs(z[:, :20]), axis=1)


def norm_gate(z, base=None, gate=True):
    pk = z[np.arange(64), dpeak(z)]; pk = np.where(np.abs(pk) > 0, pk, 1)
    q = z / pk[:, None]
    if base is not None:
        q = q - base
    if gate:
        q = q.copy(); q[:, :NG] = 0
    return q


def peaks(ys, r, minsep=0.04):
    r = r / r.max()
    idx = [i for i in range(2, len(r) - 2) if r[i] >= r[i-1] and r[i] >= r[i+1]]
    out = sorted([[float(ys[i]), float(r[i])] for i in idx], key=lambda q: -q[1])
    keep = []
    for q in out:
        if all(abs(q[0] - p[0]) > minsep for p in keep):
            keep.append(q)
    return sorted(keep)


def main():
    ys = np.arange(0.30, 5.001, 0.01)
    base = empty_baseline()
    ts = tags('wall')
    print('n shots', len(ts), flush=True)
    acc = dict(V0=[], V2=[], V3=[], V2s=[])
    first = True
    for t in ts:
        z = ap.load_shot_z('wall', t)
        if z is None:
            continue
        if first:
            pk = z[np.arange(64), dpeak(z)]
            print('shot', t, 'direct peak |z| median', round(float(np.median(np.abs(pk))),1),
                  'argmax lag', int(np.median(dpeak(z))), flush=True)
            # prof of this single shot
            acc['V2s'].append(plane_profile(norm_gate(z, None, True), ys))
            first = False
        acc['V0'].append(plane_profile(z, ys))
        acc['V2'].append(plane_profile(norm_gate(z, None, True), ys))
        acc['V3'].append(plane_profile(norm_gate(z, base, True), ys))
        if len(acc['V0']) % 8 == 0:
            print('done', len(acc['V0']), flush=True)
    out = {}
    for k, v in acc.items():
        if not v:
            continue
        m = np.mean(np.stack(v), axis=0)
        r = m / m.max()
        pk = peaks(ys, m)
        out[k] = dict(top=[[round(a,2), round(b,3)] for a,b in pk[:8]],
                      y_of_max=round(float(ys[int(np.argmax(m))]),2),
                      contrast_db=round(float(20*np.log10(r.max()/np.median(r))), 1),
                      coarse=[round(float(x),3) for x in r[::25]])
        print(k, json.dumps(out[k]), flush=True)
    # empty-field reference profile over the same range
    gs = [g for g, _ in groups('附件2-测距数据/空场数据')]
    z = ap.profiles(load_group('附件2-测距数据/空场数据', gs[0])[0])
    r = plane_profile(norm_gate(z, None, True), ys); r = r/r.max()
    out['empty_V2'] = dict(top=[[round(a,2), round(b,3)] for a,b in peaks(ys, r)[:8]],
                           coarse=[round(float(x),3) for x in r[::25]])
    print('empty_V2', json.dumps(out['empty_V2']), flush=True)
    json.dump(out, open('notes/q25-att3.json', 'w'), indent=1)


main()
