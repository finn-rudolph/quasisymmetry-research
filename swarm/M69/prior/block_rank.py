"""M69 prior-art test, part 2b: is the shared factor a jump of a FILTRATION of the fixed support (order-independent),
or a property of particular column selections?  At points on X38's conic F (h0 = 3), on Fq at h0 = 1 and off F:
rank of the block of all support columns with
  (a) total degree of the cofactor monomial <= d   (the sort key of degasc / degasc_rev / degasc_r7),
  (b) weighted degree wp(2,1,3,2,5,1) of (cofactor monomial) + top weighted degree of its row <= D
      (the filtration of X38's weighted Singular lift),
for every d, D.  A level whose rank is lower on F than off F would make every order that respects that filtration
vanish on F.  Also: the kernel vector of degasc's selected columns at an F point, by filtration level.
usage: python swarm/M69/prior/block_rank.py P WORKDIR
Last updated 2026-11-22 10:49 by the M69 prior-art check (Claude Opus 5.5)
"""
import os, sys, json, random, io, contextlib
from argparse import Namespace as NS
sys.path.insert(0, 'swarm/X38')
import probe
cl = probe.cl
from flint import nmod_mat

P, work = int(sys.argv[1]), sys.argv[2]
core = 'swarm/X38/work/core11.pkl'
supp = json.load(open('swarm/X38/work/l11_w2,1,3,2,5,1.supp'))['support']
st_a = json.load(open('swarm/X38/work/l11_best_degasc.st'))
st_r = json.load(open('swarm/X38/work/l11_best_degasc_rev.st'))
W = (2, 1, 3, 2, 5, 1)
inv = lambda x: pow(x % P, P - 2, P)


def point_matrix(h, g, s):
    sysf = os.path.join(work, 'br_pt.json')
    with contextlib.redirect_stdout(io.StringIO()):
        probe.convert(NS(core=core, output=sysf, h='%d,0' % h, g='%d,0' % g, s='%d,1' % s))
    S, polys = cl.load_system(sysf)
    L = cl.Linear(polys, supp, 'nat')
    A = [[0] * len(L.cols) for _ in L.rows]
    for r, c, tp in L.entries:
        v = tp.get(0, 0)
        if v:
            A[r][c] = (A[r][c] + cl.mod_coef(v, P)) % P
    rowtop = [max([sum(w * e for w, e in zip(W, ex)) for (k, ex) in f] or [0]) for f in polys]
    return L, A, rowtop


def ranks(L, A, rowtop):
    nr = len(A)
    td = [sum(m) for i, m in L.cols]
    wd = [sum(w * e for w, e in zip(W, m)) + rowtop[i] for i, m in L.cols]
    out = {}
    for name, key in (('total', td), ('weighted', wd)):
        prof = []
        for D in sorted(set(key)):
            cols = [c for c in range(len(L.cols)) if key[c] <= D]
            rk = nmod_mat([[A[r][c] for c in cols] for r in range(nr)], P).rank()
            prof.append((D, len(cols), rk, len(cols) - rk))
        out[name] = prof
    return out, td, wd


rnd = random.Random(5)
pts = []
for k in range(2):
    g = rnd.randrange(1, P); pts.append(('onF', 3, g, (g - 24) * (g + 42) * inv(48 * g) % P))
for k in range(2):
    pts.append(('offF', 3, rnd.randrange(1, P), rnd.randrange(1, P)))
g = rnd.randrange(1, P); pts.append(('onFq_h1', 1, g, (g - 8) * (g + 14) * inv(48 * g) % P))
g = rnd.randrange(1, P); pts.append(('offFq_h1', 1, g, rnd.randrange(1, P)))
prof = {}
for tag, h, g, s in pts:
    L, A, rowtop = point_matrix(h, g, s)
    pr, td, wd = ranks(L, A, rowtop)
    prof[tag] = pr
    print('%s (h,g,s) = (%d, %d, %d)' % (tag, h, g, s), flush=True)
    for name in ('total', 'weighted'):
        print('   %-8s (level, columns, rank, kernel dim): %s' % (name, pr[name]), flush=True)
    if tag == 'onF':
        colpos = {c: k for k, c in enumerate(L.cols)}
        for nm, st in (('degasc', st_a), ('degasc_rev', st_r)):
            cols = [colpos[(i, tuple(m))] for i, m in st['pivot_unknowns']]
            K, nul = nmod_mat([[A[r][c] for c in cols] for r in range(len(A))], P).nullspace()
            if nul:
                sup = [cols[j] for j in range(len(cols)) if int(K[j, 0])]
                print('   %s kernel vector: %d columns, max total degree %d, max weighted level %d; columns of the'
                      ' support NOT selected by degasc_rev among them: %d' % (
                          nm, len(sup), max(td[c] for c in sup), max(wd[c] for c in sup),
                          len(set(sup) - {colpos[(i, tuple(m))] for i, m in st_r['pivot_unknowns']})), flush=True)
            else:
                print('   %s: selected columns independent at this point' % nm, flush=True)
for name in ('total', 'weighted'):
    diff = [(a[0], a[2], b[2]) for a, b in zip(prof['onF'], prof['offF']) if a[2] != b[2]] if False else None
print('levels where the rank on F differs from off F (total, weighted):')
for name in ('total', 'weighted'):
    on = {D: rk for D, n, rk, k in prof['onF'][name] if True}
    off = {D: rk for D, n, rk, k in prof['offF'][name]}
    print('  ', name, [(D, on[D], off[D]) for D in on if on[D] != off[D]])
os.remove(os.path.join(work, 'br_pt.json'))
