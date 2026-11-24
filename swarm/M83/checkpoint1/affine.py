# Last updated 2026-11-23 20:45 by the checkpoint reviewer of M83 (Claude Opus 5.5)
import json, subprocess, sys, time
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); t0 = int(sys.argv[3])
NAMES = ['a2v', 'a3v', 's1v', 'nr2', 'nr3', 'zt']
polys = []
for pp in S['polys']:
    acc = {}
    for k, e, c in pp['terms']:
        ey = tuple(e[:6]); acc[ey] = (acc.get(ey, 0) + int(c) * pow(t0, int(k), P)) % P
    polys.append((pp['label'], '+'.join('%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(NAMES, e) if a)) for e, v in acc.items() if v)))
rows = [s for l, s in polys if l != 'inv']; inv = [s for l, s in polys if l == 'inv'][0]
code = 'ring r = %d, (%s), dp;\nideal I = %s;\nideal A = I, %s;\nideal SA = std(A);\nprint("with inverse row (nr2*guards != 0): dim " + string(dim(SA)) + " unit " + string(reduce(1, SA) == 0));\nideal B = I, nr2;\nideal SB = std(B);\nprint("rows + nr2: dim " + string(dim(SB)));\nideal SI = std(I);\nprint("rows alone (affine, nr2 free): dim " + string(dim(SI)) + " mult " + string(mult(SI)));\nquit;\n' % (P, ','.join(NAMES), ',\n'.join(rows), inv)
t = time.time()
o = subprocess.run('ulimit -v 3000000; taskset -c 12-15 Singular -q', shell=True, input=code, capture_output=True, text=True, timeout=500)
print('t0 = %d:' % t0, o.stdout.strip().replace('\n', ' | '), o.stderr[-300:], '%.1f s' % (time.time() - t))
