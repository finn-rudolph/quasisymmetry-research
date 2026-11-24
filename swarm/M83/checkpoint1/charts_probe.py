# Last updated 2026-11-23 20:45 by the checkpoint reviewer of M83 (Claude Opus 5.5)
"""Checkpoint 1 of M83 (probe, mod p, one point): the five charts c of the SAME weighted closure w = (2,3,1,1,1)
(x_c = tau^(-w_c), x_i = y_i tau^(-w_i); for w_c > 1 this is the mu_{w_c}-cover), rows of the generator mod p at
h0 = t0 on g0 = 6, no inverse row (theta = tau needs (n1)).  For k = 1, 2, ...: is tau^k in J_{k+1}(t0) (T1 with
order k at every boundary point of the chart)?  Prints dim, mult of J_k and the time.
usage: charts_probe.py SYS.json p t0 kmax"""
import json, subprocess, sys, time
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); t0 = int(sys.argv[3]); kmax = int(sys.argv[4])
w = [2, 3, 1, 1, 1]; NAMES = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']
rows = []
for pp in S['polys']:
    if pp['label'] == 'inv': continue
    acc = {}
    for k, e, c in pp['terms']:
        ey = tuple(e[:5]); acc[ey] = (acc.get(ey, 0) + int(c) * pow(t0, int(k), P)) % P
    rows.append({e: v for e, v in acc.items() if v})
for c in range(5):
    yv = ['y_' + n for i, n in enumerate(NAMES) if i != c] + ['tau']
    def J(K):
        out = []
        for acc in rows:
            D = max(sum(a * b for a, b in zip(w, e)) for e in acc)
            tt = []
            for e, v in acc.items():
                i = D - sum(a * b for a, b in zip(w, e))
                if i < K:
                    tt.append('%d%s%s' % (v, ''.join('*y_%s^%d' % (n, a) for j, (n, a) in enumerate(zip(NAMES, e)) if j != c and a), '*tau^%d' % i if i else ''))
            out.append('+'.join(tt))
        return ',\n'.join(out) + ', tau^%d' % K
    for k in range(1, kmax + 1):
        code = 'ring r = %d, (%s), dp;\nideal Jk = %s;\nideal Jk1 = %s;\nideal S1 = std(Jk1);\nideal S0 = std(Jk);\nprint("R " + string(reduce(tau^%d, S1) == 0) + " " + string(dim(S0)) + " " + string(mult(S0)));\nquit;\n' % (P, ','.join(yv), J(k), J(k + 1), k)
        t = time.time()
        try:
            o = subprocess.run('ulimit -v 3000000; taskset -c 12-15 Singular -q', shell=True, input=code, capture_output=True, text=True, timeout=240)
            res = [l for l in o.stdout.split('\n') if l.startswith('R ')]
        except subprocess.TimeoutExpired:
            res = ['TIMEOUT']
        print('chart %s (w_c = %d), k = %d: tau^k in J_{k+1}, dim J_k, mult J_k: %s  (%.1f s)' % (NAMES[c], w[c], k, res[0] if res else 'NO RESULT ' + o.stderr[-200:], time.time() - t), flush=True)
        if res and (res[0] == 'TIMEOUT' or res[0].split()[1] == '1'): break
