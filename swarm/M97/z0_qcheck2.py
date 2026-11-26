"""M97 (copy of prior/z0_qcheck.py with the jet files as arguments, the Krawczyk verdict, kappa_6 against 30 g'(x0) from
the Taylor jet, and P5 / rho = 3600 P5 / kappa_6 of u35.py): second-engine check of F1..F4 at g = 0.  F1..F4 as polynomials over Q in the 19 unknowns of
z0_build.py's constant-pivot reduction (and h, s), reconstructed from several primes (CRT, rational reconstruction,
checked against a further prime), are evaluated at M94's two Krawczyk-certified real (AX0) stage-9 jets (M56's
Q-model coordinates, 20 digits; `swarm/M94/ax0cert_52560m.txt`, `swarm/M94/review/ref_ax0cert_50437p.txt`) and
compared with M94's jetF values there (M63's functionals from the definition, Phi_6 from the Taylor jet in JetSys(9):
an independent engine).  Also kappa_6 and q + 4hs.  Numerical comparison (mpmath, 30 digits).
usage: swarm/sw run M97 swarm/M97/z0_qcheck2.py PKL1,PKL2,... CHECKPKL JETFILE [JETFILE ...]
Last updated 2026-11-26 12:45 by M97 (Claude Opus 5.5), from the prior-art check's z0_qcheck.py
"""
import sys, os, re, pickle
from math import prod
import mpmath as mpm
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
mpm.mp.dps = 30
srcs = sys.argv[1].split(',')
chk = sys.argv[2]
Ds = [pickle.load(open(s, 'rb')) for s in srcs]
Dc = pickle.load(open(chk, 'rb'))
for D in Ds + [Dc]:
    assert D['names'] == Ds[0]['names'] and D['ev'] == Ds[0]['ev'] and D['elim'] == Ds[0]['elim'], 'different reduction'
names = Ds[0]['names']
ps = [D['p'] for D in Ds]
Mod = prod(ps)


def crt(res):
    x = 0
    for r, p in zip(res, ps):
        Mi = Mod // p
        x += r * Mi * pow(Mi, -1, p)
    return x % Mod


def ratrec(a, m):
    bound = int((m // 2) ** 0.5)
    r0, r1, t0, t1 = m, a % m, 0, 1
    while r1 > bound:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        t0, t1 = t1, t0 - q * t1
    if t1 == 0 or abs(t1) > bound:
        return None
    from fractions import Fraction
    return Fraction(r1, t1) if t1 > 0 else Fraction(-r1, -t1)


def recon(key, sub=None):
    polys = [(D[key] if sub is None else D[key][sub]) for D in Ds]
    pc = Dc[key] if sub is None else Dc[key][sub]
    mons = set().union(*[set(P) for P in polys])
    out = {}
    bad = 0
    for m in mons:
        a = crt([P.get(m, 0) for P in polys])
        q = ratrec(a, Mod)
        if q is None:
            bad += 1
            continue
        if q:
            out[m] = q
        # check at the extra prime
        pc_ = Dc['p']
        if (q.numerator * pow(q.denominator, -1, pc_) - pc.get(m, 0)) % pc_:
            bad += 1
    return out, bad


def jet_from(path):
    txt = open(path).read()
    hl = re.search(r'at \(h, g\) = \(([-0-9.e]+), 0\)', txt)
    sl = re.search(r's in \[([-0-9.e]+) \+/-', txt)
    jl = re.search(r'the jet \(midpoints, 20 digits\): (.*)', txt)
    fl = re.search(r'F1\.\.F5 = (.*)', txt)
    vals = {k: mpm.mpf(v) for k, v in (t.split('=') for t in jl.group(1).split())}
    return mpm.mpf(hl.group(1)), mpm.mpf(sl.group(1)), vals, [float(x) for x in fl.group(1).split()]


def ev(P, vals):
    tot = mpm.mpf(0)
    for m, c in P.items():
        t = mpm.mpf(c.numerator) / c.denominator
        for i, e in enumerate(m):
            if e:
                t *= vals[names[i]] ** int(e)
        tot += t
    return tot


FQ = []
for i in range(4):
    P, bad = recon('F', i)
    print('F%d over Q: %d terms, %d coefficients not reconstructed or not confirmed at %d' % (i + 1, len(P), bad, Dc['p']),
          flush=True)
    FQ.append(P)
KQ, badk = recon('kappa')
worst = 0
for path in sys.argv[3:]:
    txt = open(path).read()
    if 'KRAWCZYK PASS' not in txt:
        print('%s: Krawczyk did not pass: skipped' % path)
        continue
    h, s, vals, Fj = jet_from(path)
    need = [n for n in Ds[0]['ev'] if n not in ('e7_4',)]
    miss = [n for n in need if n not in vals]
    if miss:
        print('%s: the jet line is truncated (missing %s): skipped' % (path, miss))
        continue
    gp = float(re.search(r"g'\(x0\) = ([-0-9.e]+)", txt).group(1))
    vals['hh'], vals['ss'] = h, s
    for n in names:
        vals.setdefault(n, mpm.mpf(0))
    mine = [ev(P, vals) for P in FQ]
    rel = [abs(mine[i] / Fj[i] - 1) for i in range(4)]
    worst = max(worst, max(rel))
    v = vals
    P5 = ((h - s) * (h * h + 2 * v['e3_3']) ** 2 + 2 * (3 * v['e3_0'] - v['e3_2']) * (h * h + 2 * v['e3_3'])
          - h ** 3 - 2 * v['e3_3'] * h - v['e4_0'] + v['e4_1'])
    kq = ev(KQ, vals)
    print('%s: (h, s) = (%s, %s); F1..F4 this engine / jetF - 1: %s; kappa_6 = %s, 30 g\'(x0) = %.10f; q + 4hs = %s; '
          'rho = 3600 P5 / kappa_6 = %s' % (os.path.basename(path), mpm.nstr(h, 8), mpm.nstr(s, 8),
          ' '.join('%.1e' % float(r) for r in rel), mpm.nstr(kq, 10), 30 * gp, mpm.nstr(-2 * vals['e3_3'], 6),
          mpm.nstr(3600 * P5 / kq, 8)), flush=True)
print('worst relative difference of F1..F4 (this engine against jetF, which prints 9 digits): %.1e' % worst)
