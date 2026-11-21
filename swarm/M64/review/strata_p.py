"""Referee copy of M64's strata.py (git HEAD 5662e57) with two changes only: the prime and the random seed of the Krull
dimension test come from the environment (PR, default 32003; SEED, default 7), and the paths point from
swarm/M64/review/ to swarm/M31/ and to a temporary directory.  Original docstring:

M64: the pivot count per stage on a stratum, by the fraction-free elimination of M43 (same rule as CORE10) applied
to M31's export with some parameters fixed.  Reports, per elimination, the unknown, the stage of the pivot row and
the pivot; then the number of polynomials left at each stage (the "new functions" of that stage on the stratum,
after exact duplicates are removed) and the unknowns they involve.  K9: counts on a stratum must come from ranks on
the stratum; this is such a rank count for the unit (parameter-only) pivots.
usage (repository root): swarm/sw run M64 swarm/M64/strata.py L h0 g0 s0 [p0 = h,g,s base point for the pivot test]
   e.g.  strata.py 9 sym sym 0 1,-2,0      (the stratum s0 = 0)
         strata.py 9 0 sym sym 0,-2,3/2    (the stratum h0 = 0)
         M64_N2ZERO=1 strata.py 9 sym '*-16' 0 1,0,0 s1v   ((ii-b) on 16 h0 + g0 = 0: s0 = nr2 = ni2 = 0, guard s1 != 0)
"""
import sys, os, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'M31'))
import qexp
from flint import fmpq, fmpz

L = int(sys.argv[1]); H0, G0, S0 = sys.argv[2:5]
P0 = [Fraction(v) for v in sys.argv[5].split(',')]
PARS = ('h0', 'g0', 's0')


def prim(f):
    if f.is_zero():
        return f
    den = fmpz(1); num = fmpz(0)
    cs = f.coeffs()
    for co in cs:
        den = den.lcm(co.q)
    for co in cs:
        num = num.gcd(co.p * (den // co.q))
    f = f * fmpq(den, num)
    return -f if f.leading_coefficient() < 0 else f


t0 = time.time()
N2 = bool(int(os.environ.get('M64_N2ZERO', '0')))      # (ii-b): impose nr2 = ni2 = 0
E = qexp.QEng(L, H0, G0, S0, n2zero=N2, verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
ctx, names, gen, ix = E.ctx, E.names, E.gen, E.ix
print('stratum h0=%s g0=%s s0=%s, L=%d: raw conditions per stage %s (%.1fs)' % (
    H0, G0, S0, L, {w: sum(1 for st, l, f in E.conditions if st == w) for w in range(5, L + 1)}, time.time() - t0), flush=True)
pidx = [ix[n] for n in PARS]


def at_p0(c):
    val = Fraction(0)
    for mon, co in c.to_dict().items():
        t = Fraction(int(co.p), int(co.q))
        for i, n in enumerate(PARS):
            t *= P0[i] ** int(mon[pidx[i]])
        val += t
    return val


def par_only(c):
    return all(names[i] in PARS for i, dg in enumerate(c.degrees()) if dg)


guards = [gen[n] for n in PARS if n in E.sym]
polys = [[st, prim(f), lab] for st, lab, f in E.conditions]
vkey = lambda n: (-int(''.join(ch for ch in n if ch.isdigit()) or 0), n)
cand = sorted([n for n in names if n[0] in 'asn' and n != 's0'], key=vkey)
zero = ctx.from_dict({})


def dedupe(polys):
    seen = {}
    for p in polys:
        if p[1].is_zero():
            continue
        k = str(p[1])
        if k not in seen or p[0] < seen[k][0]:
            seen[k] = p
    return list(seen.values())


def strip_guards(f):
    for q in guards:
        while not f.is_zero():
            quo, rem = divmod(f, q)
            if not rem.is_zero():
                break
            f = quo
    return f


npiv = {}
for w in range(5, L + 1):
    changed = True
    while changed:
        changed = False
        polys = dedupe(polys)
        for v in cand:
            iv = ix[v]
            best = None
            for p in polys:
                st, f = p[0], p[1]
                if st > w or f.degrees()[iv] != 1:
                    continue
                cf = f.derivative(iv)
                if not par_only(cf) or at_p0(cf) == 0:
                    continue
                key = (0 if cf.is_constant() else 1, st, len(cf), len(f))
                if best is None or key < best[0]:
                    best = (key, p, cf)
            if best is None:
                continue
            _, prow, cf = best
            st0, f, lab0 = prow
            if not cf.is_constant():
                for q, _e in cf.factor()[1]:
                    q = prim(q)
                    if all(str(q) != str(g_) for g_ in guards):
                        guards.append(q)
            cfs = cf.factor()
            print('   pass %d: %-4s from %-9s (stage %d), pivot %s * %s' % (w, v, lab0, st0, cfs[0],
                  ' * '.join('(%s)^%d' % (str(b), e) for b, e in cfs[1])), flush=True)
            npiv[st0] = npiv.get(st0, 0) + 1
            mg = -(f - cf * gen[v])
            img0 = list(ctx.gens()); img0[iv] = zero
            new = []
            for p in polys:
                if p is prow:
                    continue
                st, f2, lab2 = p
                d = f2.degrees()[iv]
                if d == 0:
                    new.append(p)
                    continue
                acc, cur, fact = zero, f2, 1
                for k in range(d + 1):
                    hk = cur.compose(*img0) * fmpq(1, fact)
                    if not hk.is_zero():
                        acc = acc + hk * mg ** k * cf ** (d - k)
                    cur = cur.derivative(iv)
                    fact *= (k + 1)
                acc = prim(strip_guards(acc))
                if not acc.is_zero():
                    new.append([max(st, st0), acc, lab2])
            polys = new
            cand.remove(v)
            changed = True
            break
    polys = dedupe(polys)
    left = [p for p in polys if p[0] <= w]
    us = sorted({names[i] for p in left for i, dg in enumerate(p[1].degrees()) if dg and names[i] not in PARS})
    print('after pass %d: pivots by stage %s; polynomials left by stage %s; unknowns in them %s (%.1fs)' % (
        w, dict(sorted(npiv.items())), {s: sum(1 for p in left if p[0] == s) for s in sorted({p[0] for p in left})}, us,
        time.time() - t0), flush=True)
print('guards', [str(g) for g in guards])
for p in sorted(polys, key=lambda q: (q[0], len(q[1]))):
    print('   left: stage %d %-9s %d terms, degree %d' % (p[0], p[2], len(p[1]), p[1].total_degree()))

# ---- dimensions (K9: rank on the stratum): Krull dimension of the system left after pass w, at a random parameter
# point mod p, in the affine space of the unknowns that occur in the polynomials left after the last pass
# (+ Rabinowitsch variable for the optional guard, argument 7: e.g. nr2).  dim -1 = empty; vdim = number of points
# with multiplicity when dim = 0 (-1 otherwise).
import subprocess, tempfile, random
GUARD = sys.argv[6] if len(sys.argv) > 6 else None
PR = int(os.environ.get('PR', '32003'))
random.seed(int(os.environ.get('SEED', '7')))
vals = {n: random.randrange(2, PR - 1) for n in PARS}
us = sorted({names[i] for p in polys for i, dg in enumerate(p[1].degrees()) if dg and names[i] not in PARS})


def sing(f):
    out = []
    for mon, co in f.to_dict().items():
        c = (int(co.p) % PR) * pow(int(co.q) % PR, PR - 2, PR) % PR
        for i, n in enumerate(PARS):
            c = c * pow(vals[n], int(mon[pidx[i]]), PR) % PR
        if c:
            out.append('%d' % c + ''.join('*%s^%d' % (names[i], e) for i, e in enumerate(mon) if e and names[i] not in PARS))
    return '+'.join(out) if out else '0'


lines = ['ring r = %d,(%s%s),dp;' % (PR, ','.join(us), ',tt' if GUARD else '')]
for w in range(5, L + 1):
    gens = [sing(p[1]) for p in polys if p[0] <= w]
    if GUARD:
        gens.append('tt*%s-1' % GUARD)
    if not gens:
        gens = ['0']
    lines.append('ideal I%d = %s; ideal G%d = std(I%d); print("stage <= %d: " + string(size(I%d)) + " generators, dim " + string(dim(G%d)) + ", vdim " + string(vdim(G%d)));' % (
        w, ',\n'.join(gens), w, w, w, w, w, w))
lines.append('quit;')
import tempfile as _tf
path = os.path.join(_tf.gettempdir(), 'strata_tmp_%d.sing' % os.getpid())
open(path, 'w').write('\n'.join(lines) + '\n')
try:
    out = subprocess.run(['Singular', '-q', path], capture_output=True, text=True, timeout=500).stdout
except subprocess.TimeoutExpired:
    out = 'TIMEOUT'
os.unlink(path)
print('Krull dimensions mod %d at random parameters %s; ambient space: %d unknowns %s%s' % (
    PR, {n: vals[n] for n in PARS if n in E.sym}, len(us), us, (' + guard ' + GUARD + ' != 0 (the guard variable is one more coordinate, so dim is that of the open set)') if GUARD else ''))
for ln in out.strip().splitlines():
    print('   ' + ln[:160])
print('done %.1fs' % (time.time() - t0))
