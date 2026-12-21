"""M293. Non-real g at the ratio -1 divergent-spin place with third harmonic and shear: slices g = a + i b.

Engine loc2.Eng in complex mode (b11, c03 free), g algebraic with (g-a)^2 + b^2 = 0 (together with S^2 + 1 = 0 this
covers J = +-i and g = a +- i b: all four combinations).  Real profiles are imposed at orders 0 and 1 only:
  Delta real      ->  b11 = -3 S (g - a)                       (Delta = -1/2 + S b11 - 3 g)
  c30 real        ->  solves c03
  d, H, b20 real  ->  solve P, Pb (the conjugate of P) and W   (linear)
with conj: S -> -S, g -> 2a - g, P -> Pb, all real profiles fixed.  Every later profile is eliminated without its
reality (a relaxation).  A unit ideal therefore excludes the slice.
usage: cplx.py <a> <b> <L> [char1,char2,..] [timeout]
"""
import sys, time
sys.path.insert(0, "swarm/M293")
from loc2 import *

A0 = fmpq(*map(int, sys.argv[1].split('/'))) if '/' in sys.argv[1] else fmpq(int(sys.argv[1]))
B0 = fmpq(*map(int, sys.argv[2].split('/'))) if '/' in sys.argv[2] else fmpq(int(sys.argv[2]))
L = int(sys.argv[3])
CHS = [int(c) for c in sys.argv[4].split(',')] if len(sys.argv) > 4 else [0]
TO = int(sys.argv[5]) if len(sys.argv) > 5 else 600
a_, b_ = sp.Rational(int(A0.p), int(A0.q)), sp.Rational(int(B0.p), int(B0.q))
alg = sp.expand((gS - a_)**2 + b_**2)
t0 = time.time()
loc = Loc2.__new__(Loc2)
e = loc.a = Eng(L, alg=alg, real=False, den=1)
g = e.g
loc.den = 1; loc.real = False
loc.eqs, loc.sol, loc.freed = [], [], []
loc.names_free = ['A', 'R', 'D', 'E', 'Z2', 'Z3'] + e.spare[1:]
loc.verbose = 0
PB = e.spare[0]          # the conjugate of P


def conj(f):
    sub = [e.g[nm] for nm in e.names]
    sub[e.idx['S']] = -e.g['S']
    sub[e.idx['g']] = 2*A0 - e.g['g']
    sub[e.idx['P']] = e.g[PB]
    sub[e.idx[PB]] = e.g['P']
    return e.red(f.compose(*sub))


# reality of Delta: b11
loc.w = None
e.replace({'b11': -3*g['S']*(g['g'] - A0)})
# order 0: c30 from M, then c30 real -> c03
y = e.evaluate(0)
c30 = e.gpivot(y['M'], 'c30')
e.replace({'c30': c30})
re_c30 = e.red(c30 - conj(c30))
c03 = e.gpivot(re_c30, 'c03')
assert c03 is not None, 'c30 reality does not fix c03'
e.replace({'c03': c03})
y = {k: e.map(e.map(f, c30=c30), c03=c03) for k, f in y.items()}
assert not any(y.values()), {k: e.show(f) for k, f in y.items() if f}
loc.order = 0
loc.w = [e.zero]
loc.F = {c: [e.one] for c in (-3, -1, 1, 3)}
loc.beta = {-3: None, -1: g['L'], 1: g['Y'], 3: g['Z']}
loc.N1 = None; loc.Hval = None
# order 1
e.extend()
y = e.evaluate(1)
sub = {'V': g['P'], 'U': g['P']}
for arr in (e.X, e.V, e.U):
    arr[-1] = e.map(arr[-1], **sub)
y = e.plug(y, sub)
xv = e.gpivot(y['Ric'], 'X')
for arr in (e.X, e.V, e.U):
    arr[-1] = e.map(arr[-1], X=xv)
y = e.plug(y, {'X': xv})
vals = {}
for k, j in [('Q', 'd'), ('C', 'H'), ('M', 'b20')]:
    val = e.gpivot(y[k], j)
    assert val is not None, (k, j)
    vals[j] = val
    loc._subst({j: val})
    y = e.plug(y, {j: val})
    vals = {kk: e.map(v, **{j: val}) for kk, v in vals.items()}
loc.Hval = vals['H']
loc.N1 = y['C43']
loc.beta[-3] = loc.N1
# reality of d, H, b20: linear in P, Pb, W
R = {j: e.red(v - conj(v)) for j, v in vals.items()}
import os, re as _re
if os.environ.get('CPLX_DIAG'):
    for j, v in vals.items():
        print('DIAG', j, 'vars', sorted(set(_re.findall(r'[A-Za-z_][A-Za-z_0-9]*', e.show(v)))), '| value', e.show(v)[:300], flush=True)
        print('DIAG Im', j, e.show(R[j])[:300], flush=True)
solved = {}
for j, var in [('d', 'P'), ('H', PB), ('b20', 'W')]:
    f = R[j]
    for vv, val in solved.items():
        f = e.map(f, **{vv: val})
    val = e.gpivot(f, var)
    assert val is not None, ('reality pivot', j, var, e.show(f))
    solved = {vv: e.map(v, **{var: val}) for vv, v in solved.items()}
    solved[var] = val
for var, val in solved.items():
    loc._subst({var: val})
if os.environ.get('CPLX_DIAG'):
    for var, val in solved.items():
        print('DIAG solved', var, '=', e.show(val)[:300], flush=True)
    for j in vals:
        vj = vals[j]
        for var, val in solved.items():
            vj = e.map(vj, **{var: val})
        print('DIAG at solution', j, '=', e.show(vj)[:200], '| minus conj:', e.show(e.red(vj - conj(vj)))[:100], flush=True)
print('slice g = %s + %s i: reality solved P, Pb, W; H =' % (A0, B0), e.show(loc.Hval) if len(loc.Hval) < 60 else len(loc.Hval), flush=True)
loc._harm(1)
loc.order = 1
for i in range(2, L + 1):
    loc.step()
loc.linear_units()
print('free:', loc.freed, '| eliminated:', [v for v, k, _ in loc.sol], '| equations:', [(k, len(f)) for k, f in loc.eqs],
      '| series %.0f s' % (time.time() - t0), flush=True)
for CH in CHS:
    t1 = time.time()
    G = loc.groebner(None, timeout=TO, show=False, char=CH)
    print('slice g = %s + %s i, L %d, char %d:' % (A0, B0, L, CH), 'NO ANSWER' if G is None else 'UNIT' if G.strip() == '1' else 'NOT UNIT ' + G[:1500],
          '| %.0f s' % (time.time() - t1), flush=True)
