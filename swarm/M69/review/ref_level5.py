"""Referee of M69 (copy of prior/level5_syzygy.py, point set changed): the level-5 syzygy space K5(p) (kernel of all support columns of cofactor total degree <= 5 against all
rows; dimension 8 at every point tested) restricted to the columns left out by degasc (E_A), by degasc_r7 (E_C), by
degasc_rev (E_R) and to E_A u E_C: rank of the restriction (8 = the Pluecker coordinate is non-zero) on X38's conic F,
on Fq at h0 = 1 and off them.  A rank 7 on E_A u E_C means one syzygy avoids all 15 columns, which both sections then
contain: both determinants vanish (the shared factor).
usage: python swarm/M69/prior/level5_syzygy.py WORKDIR
Last updated 2026-11-22 10:49 by the M69 prior-art check (Claude Opus 5.5)"""
import os, sys, json, random, io, contextlib
from argparse import Namespace as NS
sys.path.insert(0, 'swarm/X38')
import probe
cl = probe.cl
from flint import nmod_mat
P, work = 2147483647, sys.argv[1]
supp = json.load(open('swarm/X38/work/l11_w2,1,3,2,5,1.supp'))['support']
ST = {'A': 'l11_best_degasc', 'C': 'l11_third', 'R': 'l11_best_degasc_rev'}
sel = {o: {(i, tuple(m)) for i, m in json.load(open('swarm/X38/work/%s.st' % f))['pivot_unknowns']} for o, f in ST.items()}
inv = lambda x: pow(x % P, P - 2, P)


def run(h, g, s, tag):
    sysf = os.path.join(work, 'l5.json')
    with contextlib.redirect_stdout(io.StringIO()):
        probe.convert(NS(core='swarm/X38/work/core11.pkl', output=sysf, h='%d,0' % h, g='%d,0' % g, s='%d,1' % s))
    S, polys = cl.load_system(sysf)
    L = cl.Linear(polys, supp, 'nat')
    lev = [c for c in range(len(L.cols)) if sum(L.cols[c][1]) <= 5]
    A = [[0] * len(lev) for _ in L.rows]
    pos = {c: k for k, c in enumerate(lev)}
    for r, c, tp in L.entries:
        if c in pos and tp.get(0, 0):
            A[r][pos[c]] = (A[r][pos[c]] + cl.mod_coef(tp[0], P)) % P
    K, nul = nmod_mat(A, P).nullspace()
    basis = [[int(K[j, k]) for j in range(len(lev))] for k in range(nul)]
    E = {o: [pos[c] for c in lev if L.cols[c] not in sel[o]] for o in sel}
    E['A+C'] = sorted(set(E['A']) | set(E['C']))
    cstar = [k for k in E['A'] if k in E['C']]
    res = {o: nmod_mat([[b[j] for j in cols] for b in basis], P).rank() for o, cols in E.items()}
    star = [L.cols[lev[k]] for k in cstar]
    vals = [sum(1 for b in basis if b[k]) for k in cstar]
    print('%-8s (h,g,s)=(%d,%d,%d): dim K5 = %d; rank of K5 on the left-out columns %s; common left-out column(s) %s'
          % (tag, h, g, s, nul, res, star), flush=True)
    os.remove(sysf)


rnd = random.Random(2026)
# predictions at new points: on Fq at h0 = 7 and at a random h0 (rank 7 on A+C expected), on the cubic
# Fc = 16 h g s - (g - 8h)(g + 14h) at h0 = 7 and on the control cone 48 g s = (g - 8h)(g + 13h) (rank 8 expected),
# and one random point (rank 8 expected)
for h in (7, rnd.randrange(1, P)):
    g = rnd.randrange(1, P); run(h, g, (g - 8 * h) * (g + 14 * h) * inv(48 * g) % P, 'onFq')
g = rnd.randrange(1, P); run(7, g, (g - 56) * (g + 98) * inv(16 * 7 * g) % P, 'onFc_h7')
g = rnd.randrange(1, P); run(7, g, (g - 56) * (g + 91) * inv(48 * g) % P, 'onFx_h7')
run(rnd.randrange(1, P), rnd.randrange(1, P), rnd.randrange(1, P), 'random')
