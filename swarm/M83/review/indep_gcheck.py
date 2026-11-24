# Last updated 2026-11-24 11:12 by the referee of M83 (Claude Opus 5.5)
"""Referee of M83: the reconstructed basis G over Q(t) of a unit (trecon.py's GT_Q_<unit>_k<k>.json) against the ideal
J_k(t0) = I(t0) + theta^k built independently (own chart transform from the exact rows, indep.py), at rational t0
over Q and at points mod p (also a point of residue degree 2, t0 = a with a^2 = nonres). Checks, Singular:
(G(t0)) = J_k(t0) as ideals (both reductions zero) and equal leading ideals.
usage: indep_gcheck.py EXACT.json GT.json CHART theta k t0list(e.g. 7,-5/3,31962) p nonres"""
import sys, json, subprocess, time
from fractions import Fraction
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
from indep import *
rows, guard = load(sys.argv[1]); GT = json.load(open(sys.argv[2])); V, bd, A = parse_chart(sys.argv[3])
th = sys.argv[4]; k = int(sys.argv[5]); t0s = sys.argv[6].split(','); P = int(sys.argv[7]); nonres = int(sys.argv[8])
order = GT['order']; assert order[-1] == 't' and 'zg' in order
vars_ = [v for v in order if v not in ('zg', 't')]
# GT uses the lane's variable names; map them onto mine by position in the chart spec (same order of jet images)
it = V.index(th)
T = transform(rows, V, bd, A)
def gpoly_str(field):
    # G as Singular polys in (vars_, t-as-parameter), zg replaced by 1/g(t)
    out = []
    gs = guard_poly(guard)
    for m, terms in GT['G']:
        s = []
        for e, num, den in terms:
            mono = ''.join('*%s^%d' % (n, a) for n, a in zip(order, e) if a)
            s.append('(%d/%d)%s' % (num, den, mono))
        out.append('+'.join(s))
    return out
def Jstr():
    gens = []
    for r in T:
        terms = []
        for (kk, u), c in r.items():
            if u[it] >= k: continue
            terms.append('(%s)%s%s' % (c, ''.join('*%s^%d' % (n, a) for n, a in zip(V, u) if a), ('*t^%d' % kk) if kk else ''))
        if terms: gens.append('+'.join(terms))
    return gens + ['%s^%d' % (th, k)]
Gs = gpoly_str(None); Js = Jstr()
# the lane's chart variable names must be mine (I use the same names as units.sh for this unit)
assert sorted(vars_) == sorted(V), (vars_, V)
def run(ringdecl, tval, tag):
    code = ringdecl + 'poly tt = %s;\n' % tval + \
      'ideal G = %s;\nideal J = %s;\npoly gp = %s;\nG = subst(G, t, tt); J = subst(J, t, tt);\nnumber gv = leadcoef(subst(gp, t, tt));\nG = subst(G, zg, 1/gv);\n' % (',\n'.join(Gs), ',\n'.join(Js), guard_poly(guard)) + \
      'ideal SJ = std(J); ideal SG = std(G);\nprint("JinG " + string(size(reduce(J, SG)) == 0));\nprint("GinJ " + string(size(reduce(G, SJ)) == 0));\n' + \
      'ideal LJ = lead(SJ); ideal LG = lead(G); attrib(LJ, "isSB", 1); ideal LGs = std(LG);\nprint("LEADEQ " + string(size(reduce(LG, LJ)) == 0 && size(reduce(LJ, LGs)) == 0));\nprint("DIM " + string(dim(SJ)) + " MULT " + string(mult(SJ)));\nquit;\n'
    t0 = time.time()
    r = subprocess.run(['Singular', '-q'], input=code, capture_output=True, text=True)
    print('%s: %s (%.1f s)' % (tag, ' '.join(l for l in r.stdout.split('\n') if l[:4] in ('JinG', 'GinJ', 'LEAD', 'DIM ')), time.time() - t0), flush=True)
    if r.returncode or 'error' in r.stdout.lower(): print(r.stdout[-800:], r.stderr[-500:])
# rings: t is a ring variable that is substituted (Singular subst), so declare it last and drop it from the order used
for t0 in t0s:
    run('ring r = 0, (%s,zg,t), dp;\noption(redSB);\n' % ','.join(vars_), t0, 'over Q at t0 = %s' % t0)
import random
random.seed(5)
tr = random.randrange(2, P - 1)
run('ring r = %d, (%s,zg,t), dp;\noption(redSB);\n' % (P, ','.join(vars_)), str(tr), 'mod %d at random t0 = %d' % (P, tr))
run('ring r = (%d, a), (%s,zg,t), dp;\nminpoly = a^2 - %d;\noption(redSB);\n' % (P, ','.join(vars_), nonres), 'a', 'mod %d at t0 = a, a^2 = %d (residue degree 2)' % (P, nonres))
