"""M97 prior-art check: second-engine check of F1..F4 at g = 0.  F1..F4 as polynomials over Q in the 19 unknowns of
z0_build.py's constant-pivot reduction (and h, s), reconstructed from several primes (CRT, rational reconstruction,
checked against a further prime), are evaluated at M94's two Krawczyk-certified real (AX0) stage-9 jets (M56's
Q-model coordinates, 20 digits; `swarm/M94/ax0cert_52560m.txt`, `swarm/M94/review/ref_ax0cert_50437p.txt`) and
compared with M94's jetF values there (M63's functionals from the definition, Phi_6 from the Taylor jet in JetSys(9):
an independent engine).  Also kappa_6 and q + 4hs.  Numerical comparison (mpmath, 30 digits).
usage: swarm/sw run M97 swarm/M97/prior/z0_qcheck.py PKL1,PKL2,... CHECKPKL
Last updated 2026-11-26 by M97's prior-art check (Claude Opus 5.5)
"""
import sys, os, re, pickle
from math import prod
import mpmath as mpm
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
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
for path in ('swarm/M94/ax0cert_52560m.txt', 'swarm/M94/review/ref_ax0cert_50437p.txt'):
    h, s, vals, Fj = jet_from(os.path.join(ROOT, path))
    need = [n for n in Ds[0]['ev'] if n not in ('e7_4',)]       # e7_4: free in M56's model, 0 in the certificate
    miss = [n for n in need if n not in vals]
    if miss:
        print('%s: the jet line in this file is truncated (missing %s): skipped' % (path, miss))
        continue
    vals['hh'], vals['ss'] = h, s
    for n in names:
        vals.setdefault(n, mpm.mpf(0))
    mine = [ev(P, vals) for P in FQ]
    print('%s: (h, s) = (%s, %s)' % (path, mpm.nstr(h, 12), mpm.nstr(s, 12)))
    for i in range(4):
        print('   F%d: this engine %s   M94 jetF %s   ratio %s' % (i + 1, mpm.nstr(mine[i], 12), Fj[i],
                                                                   mpm.nstr(mine[i] / Fj[i], 12)))
    print('   kappa_6 = %s;  q + 4hs = -2 e3_3 = %s' % (mpm.nstr(ev(KQ, vals), 12), mpm.nstr(-2 * vals['e3_3'], 12)))
