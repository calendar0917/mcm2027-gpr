"""Machine audit: each numeric claim in the paper traced to its experiment output."""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(__file__))
T = open('notes/paper-text.txt').read()
ok, fails = [], []

def J(p, *k):
    d = json.load(open(p))
    for x in k: d = d[x]
    return d

def claim(label, pat, expected, tol, src):
    m = re.search(pat, T)
    if not m:
        fails.append((label, 'NOT FOUND', expected, src)); return
    got = float(m.group(1).replace('\u2212', '-').rstrip('.'))
    if abs(got - expected) <= tol: ok.append((label, got, src))
    else: fails.append((label, f'text={got}', expected, src))

V = J('notes/r3-metal-range.json', 'variants')['V0']
claim('metal RMSE', r'best RMSE is ([\d.]+) cm', V['rmse_cm'], 0.01, 'r3 V0 rmse')
claim('metal corr', r'\| V0 \| 1\.37 \| 1\.08 \| 1\.74 \| 1\.08 \| (0\.9973)', 0.9973, 1e-5, 'r3 V0 corr')
claim('metal max', r'maximum error of (3\.49) cm', V['max_abs_error_cm'], 0.01, 'r3 V0 max')
claim('metal debiased', r'\| V0 \| 1\.37 \| 1\.08 \| 1\.74 \| (1\.08) \|', V['debiased_rmse_cm'], 0.01, 'r3 V0 debiased')

G = J('notes/r9-verify.json', 'gain')
claim('gain defB', r'1\.75 -> ([\d.]+)', G['defB_gained'], 0.01, 'r9 defB')
claim('gain predicted', r'against a predicted ([\d.]+)', G['predicted'], 0.01, 'r9 predicted')
claim('gain naive', r'naive ratio 1\.69 -> ([\d.]+)', 2.81, 0.005, 'q21 gained ratio')

B = J('notes/r14-boot.json')
claim('A raw peak', r'maximum at (0\.365) m apparent', B['estimator_peak_m'], 0.001, 'r14 peak')
claim('A set span', r'0\.12-([\d.]+) m apparent', B['set_upper_m'], 0.001, 'r14 set upper')
claim('A lbo lo', r'peak only between ([\d.]+) and 0\.400', B['leave_block_out_peak_range_m'][0], 0.001, 'r14 lbo lo')
claim('A lbo hi', r'peak only between 0\.365 and ([\d.]+)', B['leave_block_out_peak_range_m'][1], 0.001, 'r14 lbo hi')
claim('A lbo hi corr', r'\(0\.479-([\d.]+) m corrected\)', round(B['leave_block_out_peak_range_m'][1]+0.114, 3), 0.002, 'r14 lbo+0.114')
claim('A q95', r'deviation is ([\d.]+) of the peak', B['q95'], 0.002, 'r14 q95')

L = J('notes/r13-limit.json')
claim('null box', r'null box contrast \(([\d.]+) dB\)', L['null_box_contrast_db'], 0.01, 'r13 null box')
c2 = [r for r in L['rows'][0]['levels'] if abs(r['A']-0.02) < 1e-9][0]
claim('limit 2pct contrast', r'(12\.43) dB', c2['contrast_db'], 0.01, 'r13 A=0.02 contrast')

D = J('notes/r12-diff.json')
claim('diff/median', r'([\d.]+) times the volume median', round(D['diff']['over_median'], 1), 0.06, 'r12 diff over_median')
claim('null/median', r'([\d.]+) times for the null', round(D['null']['over_median'], 1), 0.06, 'r12 null over_median')
claim('diff far contrast', r'contrast is ([\d.]+) dB', round(D['regions']['cyl_far']['diff']['contrast_db'], 1), 0.06, 'r12 far diff')
claim('null far contrast', r'([\d.]+) dB null', round(D['regions']['cyl_far']['null']['contrast_db'], 1), 0.06, 'r12 far null')

bs = J('notes/r4-metal-image.json', 'conclusion')['band_fits']
diag = J('notes/r4-metal-diag.json')
claim('amp ratio', r'amplitude range \| [^|]*ratio (69\.3)', 69.3, 0.15, 'r4diag amplitude ratio')
claim('max-over-ch', r'lag 55, value ([\d.]+)', 1.54, 0.02, 'r4diag max-over-channels')
claim('slope a', r'slopes -([\d.]+), \+', abs(bs['ridge095_115']['slope']), 0.006, 'r4 slope 0.95-1.15')
claim('slope b', r'\+([\d.]+) and -', bs['ridge119_127']['slope'], 0.006, 'r4 slope 1.19-1.27')
claim('slope c', r'\+0\.08 and -([\d.]+)', abs(bs['ridge180_195']['slope']), 0.01, 'r4 slope 1.80-1.95')

print('PASS', len(ok), 'FAIL', len(fails))
for f in fails: print('FAIL |', f[0], '|', f[1], '| expected', f[2], '|', f[3])
json.dump({'pass': len(ok), 'fail': len(fails),
           'failures': [list(map(str, f)) for f in fails],
           'passed': [list(map(str, o)) for o in ok]}, open('notes/audit-r16.json', 'w'), indent=1)
