# Last updated 2026-11-23 20:45 by the checkpoint reviewer of M83 (Claude Opus 5.5)
"""smallest k with tau^k in I(t0) (full chart rows, no truncation), charts s1v and nr3 of w = (2,3,1,1,1), mod p; and
the same with y_nr2 inverted (boundary points with y_nr2 != 0 only)."""
import json, subprocess, sys, time
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); t0 = int(sys.argv[3])
w = [2, 3, 1, 1, 1]; NAMES = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']
rows = []
for pp in S['polys']:
    if pp['label'] == 'inv': continue
    acc = {}
    for k, e, c in pp['terms']:
        ey = tuple(e[:5]); acc[ey] = (acc.get(ey, 0) + int(c) * pow(t0, int(k), P)) % P
    rows.append({e: v for e, v in acc.items() if v})
for c in (2, 4):
    yv = ['y_' + n for i, n in enumerate(NAMES) if i != c] + ['tau', 'zz']
    out = []
    for acc in rows:
        D = max(sum(a * b for a, b in zip(w, e)) for e in acc)
        out.append('+'.join('%d%s%s' % (v, ''.join('*y_%s^%d' % (n, a) for j, (n, a) in enumerate(zip(NAMES, e)) if j != c and a), '*tau^%d' % (D - sum(a * b for a, b in zip(w, e))) if D > sum(a * b for a, b in zip(w, e)) else '') for e, v in acc.items()))
    code = 'ring r = %d, (%s), dp;\nideal I = %s;\nideal SI = std(I);\nint k; for (k = 1; k <= 40; k++) { if (reduce(tau^k, SI) == 0) { break; } }\nprint("RA " + string(k));\nideal I2 = I, zz*y_nr2 - 1;\nideal S2 = std(I2);\nfor (k = 1; k <= 40; k++) { if (reduce(tau^k, S2) == 0) { break; } }\nprint("RB " + string(k));\nquit;\n' % (P, ','.join(yv), ',\n'.join(out))
    t = time.time()
    o = subprocess.run('ulimit -v 3000000; taskset -c 12-15 Singular -q', shell=True, input=code, capture_output=True, text=True, timeout=280)
    print('chart %s, t0 = %d: smallest k with tau^k in I (41 = none up to 40): %s; with y_nr2 inverted: %s  (%.1f s)' % (NAMES[c], t0, [l for l in o.stdout.split('\n') if l.startswith('RA')], [l for l in o.stdout.split('\n') if l.startswith('RB')], time.time() - t), o.stderr[-200:], flush=True)
