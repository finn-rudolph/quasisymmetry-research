"""M68: the 'nonred' points of plane_map.py (vdim 536 but the eliminant of ONE random linear form of degree < 536 or
not squarefree) include points where that form merely fails to separate two points (likely at small p).  Recheck each
with 4 more random forms: reduced iff some form gives a squarefree eliminant of degree 536.
usage: python swarm/M68/prior/recheck_nonred.py p FILE.jsonl WORKDIR
Last updated 2026-11-22 11:14 by the M68 prior-art checker (Claude Opus 5.5)"""
import sys, os, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m68lib as L
p, FN, W = int(sys.argv[1]), sys.argv[2], sys.argv[3]
rnd = random.Random(99)
R = [json.loads(l) for l in open(FN)]
pts = [tuple(r['pt']) for r in R if r['kind'] == 'nonred']
N = len(R)
true_nr = []
for pt in pts:
    F = L.spec(pt, p)
    red = False
    for k in range(4):
        el = L.parse_elim(L.eliminant(F, p, W, 'rn', [rnd.randrange(1, p) for _ in range(5)])[0], p)
        if el and el[0] != 'form' and el[0] == 536 and L.pattern(el[1], p)[1]:
            red = True
            break
    if not red:
        true_nr.append(pt)
print('p = %d: %d points flagged non-reduced by one form; %d of them stay non-reduced under 4 more forms (share %.4f, '
      'x p = %.2f): %s' % (p, len(pts), len(true_nr), len(true_nr) / N, len(true_nr) / N * p, true_nr))
