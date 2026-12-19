#!/usr/bin/env python3
"""Pick the calibration sample from the main results: N modules with status ok and main wall in [LO, HI] s,
evenly spaced by wall; writes their task lines. Usage: pick_calib.py RESULTS_DIR TASKS_FILE OUT_FILE [N LO HI]"""
import glob, json, os, sys

res, tasks, outp = sys.argv[1:4]
n, lo, hi = (int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (16, 10.0, 400.0)
lines = {l.split()[0]: l for l in open(tasks) if not l.startswith('#') and l.strip()}
cand = []
for p in glob.glob(os.path.join(res, '*.json')):
    r = json.load(open(p))
    w = (r.get('main') or {}).get('wall', 0)
    if r.get('status') == 'ok' and lo <= w <= hi and r['module'] in lines:
        cand.append((w, r['module']))
cand.sort()
pick = [cand[round(i * (len(cand) - 1) / max(1, n - 1))] for i in range(n)] if len(cand) > n else cand
pick = sorted(set(pick), reverse=True)
with open(outp, 'w') as f:
    for w, m in pick:
        f.write(lines[m])
print('calibration sample', len(pick), 'of', len(cand), 'candidates:', ' '.join('%s(%.0fs)' % (m, w) for w, m in pick))
