"""M40 t4 (KNOWLEDGE K40 leg): the identification nr2 = q/2 across two independent engines on a slice (h, g, 0).

Engine 1: this lane's jet model (M16/M21/M32 lineage, (chi, u) jets, mod p), solved by msolve through qslib: the
          product over the non-symmetric invariant stage-9 jets with q != 0 of (X - q/2), q = d_xx u_z(0).
Engine 2: M31's exact line engine (qexp.QEng over Q, chi-only form; variables a_n, s_j, nr_n, ni_n), stage 9, reduced
          mod p by M31's own writer (slices.fmt), solved by SINGULAR (std, vdim, univariate polynomial of nr2 in the
          ideal with the inverse of nr2 adjoined).  No qslib on this leg.
Expected: the two univariate polynomials have the same squarefree part.
usage: t4_k40.py p h g
"""
import sys, os, subprocess, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'M31'))
from flint import fmpz_mod_poly_ctx, fmpz_mod_ctx
p = int(sys.argv[1]); h, g = Fraction(sys.argv[2]), Fraction(sys.argv[3])
Rp = fmpz_mod_poly_ctx(fmpz_mod_ctx(p))
# ---------------- engine 2 first (so that a failure there is seen early)
import qexp, slices
t0 = time.time()
E = qexp.QEng(9, str(h), str(g), '0', verbose=False)
for w in range(5, 10):
    E.solve_stage(w)
by_pass, elim = slices.passes(E)
ps = by_pass[9]
vs = slices.used(ps, E.names)
print('M31 engine: stage 9, %d conditions in %s (%.1fs)' % (len(ps), vs, time.time() - t0), flush=True)
polys = [slices.fmt(f, E.names, p) for f in ps] + ['1-tt*nr2']
vv = ['tt'] + vs
scr = 'ring r = %d, (%s), dp;\noption(redSB);\nideal I = %s;\nideal G = std(I);\nprint("DIMVDIM"); dim(G); vdim(G);\n' % (p, ','.join(vv), ',\n'.join(polys))
scr += 'ring r2 = %d, (%s), lp;\nideal G2 = fglm(r, G);\nprint("UNI"); G2[1];\nquit;\n' % (p, ','.join([v for v in vv if v != 'nr2'] + ['nr2']))
path = os.path.join(HERE, 'runs', 't4_k40_%s_%s_p%d.sing' % (str(h).replace('/', 'o').replace('-', 'm'), str(g).replace('/', 'o').replace('-', 'm'), p))
open(path, 'w').write(scr)
env = dict(os.environ, OMP_NUM_THREADS='1')
r = subprocess.run(['timeout', '600', 'Singular', '-q', path], capture_output=True, text=True, env=env)
out = r.stdout
print('Singular rc', r.returncode, 'output head:', ' '.join(out.split())[:120], flush=True)
assert 'UNI' in out and '?' not in out, out[-500:]
uni = out.split('UNI')[1].strip().replace('\n', '')
dimv = out.split('DIMVDIM')[1].split('UNI')[0].split()
print('Singular: dim %s, vdim %s (%.1fs)' % (dimv[0], dimv[1], time.time() - t0), flush=True)
# parse the univariate polynomial in nr2
import re
coef = {}
for term in re.finditer(r'([+-]?)(\d*)\*?(nr2)?(?:\^(\d+))?', uni.replace(' ', '')):
    sgn_, c, v, e = term.groups()
    if term.group(0) == '':
        continue
    c = int(c) if c else 1
    if sgn_ == '-':
        c = -c
    d = (int(e) if e else 1) if v else 0
    coef[d] = (coef.get(d, 0) + c) % p
f2 = Rp([coef.get(i, 0) for i in range(max(coef) + 1)])
print('engine 2: univariate polynomial of nr2: degree', f2.degree(), flush=True)
# ---------------- engine 1
from m40_engine import Model
import m40_red, m40_point as mp
M = Model(p, 9, verbose=False)
B = M.build(h, g, 0, verbose=False, extra_vars=['zz'])
Rd = m40_red.reduce_even(B, verbose=False)
q = 2 * m40_red.compose(B['extras']['u2_200'], Rd['esub'])
st, orbits = mp.solve_points(list(Rd['inv']) + [B['gens']['zz'] * q - 1], Rd['ev'] + ['zz'], p, os.path.join(HERE, 'runs', 't4_k40_tmp_%d.ms' % os.getpid()))
names = B['names']
f1 = Rp([1])
half = pow(2, -1, p)
for ob in orbits:
    K = ob.K
    vals = mp.full_point(B, Rd, ob.coords, K)
    qv = K(2) * mp.eval_poly(B['extras']['u2_200'], names, vals, K)
    f1 = f1 * mp.charpoly_of(qv * K(half), K, p) ** ob.mult
print('engine 1: %s, %d points; product of (X - q/2): degree %d' % (st, sum(o.deg * o.mult for o in orbits), f1.degree()), flush=True)


def sqfree(f):
    f = f * pow(int(f.leading_coefficient()), -1, p)
    return f // f.gcd(f.derivative())


a, b = sqfree(f1), sqfree(f2)
print('squarefree parts: degrees %d, %d; EQUAL: %s' % (a.degree(), b.degree(), a == b))
fm = Rp([(-int(c)) % p if i % 2 else int(c) for i, c in enumerate(f1.coeffs())])    # f1(-X) up to sign
print('control (sign): squarefree part of f1(-X) equals engine 2:', sqfree(fm) == b)
