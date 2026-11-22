"""M69 prior-art test, part 2 (mechanism of X38's shared conic): at points (h0, g0, s0) mod P, the rank of
  - the full fixed support (X38's 1206 columns, all 1057 coefficient rows) and its consistency (1 in the span),
  - each order's 1000 selected columns against ALL rows (a drop = a syzygy sum C_i f_i = 0 among the selected
    cofactor columns, i.e. a property of the rows themselves at that point),
  - each order's square section (selected rows x selected columns; a drop with full column rank = row-selection
    artefact).
For a column-block drop the kernel vector is printed by core row index and cofactor-monomial degree.
Points: on X38's conic F (h0 = 3, 48 g s = (g - 24)(g + 42)), the P1 hole (1266654004, 748658343), off F, and
(option) on the quadric Fq = 48 g s - (g - 8h)(g + 14h) at other h0.
usage: python swarm/M69/prior/section_rank.py P NPTS SEED WORKDIR
Last updated 2026-11-22 10:49 by the M69 prior-art check (Claude Opus 5.5)
"""
import os, sys, json, random, time, collections
from argparse import Namespace as NS
from fractions import Fraction
sys.path.insert(0, 'swarm/X38')
import probe
cl = probe.cl
from flint import nmod_mat

P, npts, seed, work = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
os.makedirs(work, exist_ok=True)
core = {2147483647: 'swarm/X38/work/core11.pkl', 2147483629: 'swarm/X38/work/core11_p2.pkl'}[P]
SUPP = {2147483647: 'swarm/X38/work/l11_w2,1,3,2,5,1.supp', 2147483629: 'swarm/X38/work/l11_p2.supp'}[P]
STS = {2147483647: {'degasc': 'swarm/X38/work/l11_best_degasc.st', 'degasc_r7': 'swarm/X38/work/l11_third.st',
                    'degasc_rev': 'swarm/X38/work/l11_best_degasc_rev.st'},
       2147483629: {'degasc': 'swarm/X38/work/l11_p2_degasc.st', 'degasc_rev': 'swarm/X38/work/l11_p2_degasc_rev.st'}}[P]
supp = json.load(open(SUPP))['support']
secs = {o: json.load(open(f)) for o, f in STS.items()}
inv = lambda x: pow(x % P, P - 2, P)


def rank(rows):
    return nmod_mat(rows, P).rank() if rows else 0


def at_point(h, g, s, tag):
    sysf = os.path.join(work, 'pt_%s.json' % tag)
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        probe.convert(NS(core=core, output=sysf, h='%d,0' % h, g='%d,0' % g, s='%d,1' % s))
    S, polys = cl.load_system(sysf)
    os.remove(sysf)
    L = cl.Linear(polys, supp, 'nat')
    A = [[0] * len(L.cols) for _ in L.rows]
    for r, c, tp in L.entries:
        v = tp.get(0, 0)
        if v:
            A[r][c] = (A[r][c] + cl.mod_coef(v, P)) % P
    return L, A


def analyse(h, g, s, tag):
    L, A = at_point(h, g, s, tag)
    nr, nc = len(A), len(L.cols)
    colpos = {c: k for k, c in enumerate(L.cols)}
    rk = rank(A)
    rk_aug = rank([row + [int(k == L.one)] for k, row in enumerate(A)])
    out = ['%s (h,g,s) = (%d, %d, %d): full support %dx%d rank %d, consistent %s' % (
        tag, h % P, g % P, s % P, nr, nc, rk, rk == rk_aug)]
    for o, st in secs.items():
        cols = [colpos[(i, tuple(m))] for i, m in st['pivot_unknowns']]
        rows = [L.rowidx[tuple(m)] for m in st['pivot_monomials']]
        Ac = [[A[r][c] for c in cols] for r in range(nr)]
        rc = rank(Ac)
        rs = rank([[A[r][c] for c in cols] for r in rows])
        line = '   %-10s columns-vs-all-rows rank %d, square section rank %d' % (o, rc, rs)
        if rc < len(cols):
            # kernel of the column block: which core rows / cofactor degrees carry the syzygy
            M = nmod_mat(Ac, P)
            K, nul = M.nullspace()
            per = collections.Counter()
            for j in range(len(cols)):
                if int(K[j, 0]):
                    i, m = st['pivot_unknowns'][j]
                    per[(i, sum(m))] += 1
            line += '; kernel dim %d, first kernel vector on (core row, cofactor degree): %s' % (
                nul, dict(sorted(per.items())))
        out.append(line)
    return out


rnd = random.Random(seed)
pts = [('hole', 3, 1266654004, 748658343)] if P == 2147483647 else []
for k in range(npts):
    g = rnd.randrange(1, P)
    pts.append(('onF%d' % k, 3, g, (g - 24) * (g + 42) * inv(48 * g) % P))
for k in range(npts):
    pts.append(('offF%d' % k, 3, rnd.randrange(1, P), rnd.randrange(1, P)))
for hh in (1, 5):
    for k in range(max(1, npts // 2)):
        g = rnd.randrange(1, P)
        pts.append(('onFq_h%d_%d' % (hh, k), hh, g, (g - 8 * hh) * (g + 14 * hh) * inv(48 * g) % P))
t0 = time.time()
print('M69 section_rank P %d, %s' % (P, time.strftime('%Y-%m-%d %H:%M')), flush=True)
for tag, h, g, s in pts:
    for line in analyse(h, g, s, tag):
        print(line, flush=True)
print('[%.0fs] END' % (time.time() - t0))
