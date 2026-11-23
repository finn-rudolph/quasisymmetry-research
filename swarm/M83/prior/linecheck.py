# Last updated 2026-11-23 18:20 by the prior-art checker of M83 (Claude Opus 5.5)
"""M83 prior-art check: stage-9 fibre length (chart N, ratio, inverse row) at a few points of a line, mod p (Singular
vdim), to see whether a drop at one rational point of a line through the origin holds along the whole line.
usage: linecheck.py SYS9.json P t1,t2,..."""
import sys, json, subprocess
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); ts = [int(x) for x in sys.argv[3].split(',')]
names = S['vars']; body = []
for t0 in ts:
    polys = []
    for p_ in S['polys']:
        d = {}
        for k, e, c in p_['terms']:
            v = int(c) % P * pow(t0, int(k), P) % P
            if v: d[tuple(e)] = (d.get(tuple(e), 0) + v) % P
        polys.append('+'.join('%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(names, e) if a)) for e, v in d.items() if v) or '0')
    body.append('ring r = %d, (%s), dp;\nideal G = std(ideal(%s));\nprint("t = %d: dim " + string(dim(G)) + " vdim " + string(vdim(G)));\nkill r;' % (P, ','.join(names), ',\n'.join(polys), t0))
r = subprocess.run('ulimit -v 3000000; Singular -q', input='\n'.join(body) + '\nquit;\n', shell=True, capture_output=True, text=True, timeout=600)
print(r.stdout.strip())
