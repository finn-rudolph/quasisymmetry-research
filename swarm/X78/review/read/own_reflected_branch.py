"""Reading referee (C7): the reflected stationary branch U = Z = 0 of critical_faces.md, which the lane excludes
"by reflection" and the continuation referee's own_branches.py did not compute.  Same own rows (own_rows.py, raw
C3.txt and res_L45.json only), same method as own_branches.py with the roles of c and d exchanged:

  normals U, Z; tangent V; base U = Z = 0.
  0. 2x2 minors of the zeroth-order differentials in (U, Z) for all row pairs; gcd.
  1. first order: solve (u1, z1) from H30, W30; residuals of the other rows (factored); expected x = 32 c V - 4 d - 10 c.
  2. second order with V = s0 + t w1, U = t u1 + t^2 u2, Z = t z1 + t^2 z2: eliminate (u2, z2, w1) by H30, W30, W31
     (4x4 determinants with each further row, in Singular), keep the non-unit factors, take coefficients in d
     (d is transcendental over C(c, x) on this branch: c' = U = 0, d' = V != 0, x' = 0), eliminate x.
"""
import itertools
import sys
import time
from pathlib import Path
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cont' / 'critical'))
from own_common import rows, c, d, x, U, V, Z, b, P  # noqa: E402
from qslib import singular  # noqa: E402

T0 = time.time()
names = ['H30', 'W30', 'W31', 'H40', 'H41', 'H42', 'H43', 'H44']
R = rows(names)
print('own rows', round(time.time() - T0, 1), 's', flush=True)
t, u1s, z1s, u2, z2, w1 = sp.symbols('t u1 z1 u2 z2 w1')
PS = [P[k] for k in sorted(P)] + [b]


def short(e):
    s = str(e)
    return s if len(s) < 300 else s[:300] + '...'


print('=== reflected stationary branch U=0, Z=0', flush=True)
base = {U: 0, Z: 0}
A = {}
for nm in names:
    p = R[nm][0]
    assert sp.cancel(p.subs(base)) == 0, nm
    A[nm] = (sp.cancel(sp.diff(p, U).subs(base)), sp.cancel(sp.diff(p, Z).subs(base)))
minors = {}
for a, bb in itertools.combinations(names, 2):
    m = sp.factor(A[a][0] * A[bb][1] - A[a][1] * A[bb][0])
    if m != 0:
        minors[a, bb] = m
print('nonzero 2x2 minors:', len(minors), flush=True)
print('  minor (H30,W30)', short(minors.get(('H30', 'W30'))), flush=True)
nums = [sp.numer(sp.together(m)) for m in minors.values()]
g = nums[0]
for m in nums[1:]:
    g = sp.gcd(g, m)
print('gcd of all minor numerators:', sp.factor(g), flush=True)

q0 = {nm: sp.cancel(R[nm][1].subs(base)) for nm in names}
sol1 = sp.solve([A[nm][0] * u1s + A[nm][1] * z1s + q0[nm] for nm in ('H30', 'W30')], [u1s, z1s], dict=True)[0]
res1 = {}
for nm in names[2:]:
    res1[nm] = sp.factor(sp.cancel((A[nm][0] * u1s + A[nm][1] * z1s + q0[nm]).subs(sol1)))
    print('  first-order residual', nm, short(res1[nm]), flush=True)
s0 = (4 * d + 10 * c + x) / (32 * c)
for nm in names[2:]:
    print('  first-order residual at V=s0', nm, sp.cancel(res1[nm].subs(V, s0)) == 0, flush=True)

u1v = sp.cancel(sol1[u1s].subs(V, s0))
z1v = sp.cancel(sol1[z1s].subs(V, s0))
print('  u1 =', short(sp.factor(u1v)), '\n  z1 =', short(sp.factor(z1v)), flush=True)
dV, dU, dZ = t * w1, t * u1s + t**2 * u2, t * z1s + t**2 * z2


def coeff_t2(nm):
    p, q, h = R[nm]
    X = [V, U, Z]
    dl = [dV, dU, dZ]
    tot = 0
    for i, xi in enumerate(X):
        tot += sp.diff(p, xi).subs(base) * dl[i]
    for i, j in itertools.product(range(3), range(3)):
        tot += sp.Rational(1, 2) * sp.diff(p, X[i], X[j]).subs(base) * dl[i] * dl[j]
    tot += t * q.subs(base)
    for i, xi in enumerate(X):
        tot += t * sp.diff(q, xi).subs(base) * dl[i]
    tot += t**2 * h.subs(base)
    tot = sp.expand(tot)
    return [sp.expand(tot.coeff(t, k)) for k in (0, 1, 2)]


E2 = {}
for nm in names:
    c0, c1, c2 = coeff_t2(nm)
    c1v = sp.cancel(c1.subs({u1s: u1v, z1s: z1v}).subs(V, s0))
    E2[nm] = (c1v, sp.expand(c2.subs({u1s: u1v, z1s: z1v}).subs(V, s0)))
    print('  ', nm, 'order1 at s0 zero:', c1v == 0, flush=True)
assert all(E2[nm][0] == 0 for nm in names), 'first order not solved'
assert all(sp.diff(E2[nm][1], w, 2) == 0 for nm in names for w in (u2, z2, w1)), 'not linear'
lin = sp.Matrix([[sp.cancel(sp.diff(E2[nm][1], w)) for w in (u2, z2, w1)] for nm in ('H30', 'W30', 'W31')])
print('  second-order pivot det (H30,W30,W31 in u2,z2,w1):', short(sp.factor(lin.det())), flush=True)

VARS = [u2, z2, w1, x, c, d] + PS


def stext(e):
    pl = sp.Poly(sp.expand(e), *VARS)
    out = []
    for mon, co in pl.terms():
        co = sp.Rational(co)
        m = '*'.join(f'{gg}^{n}' for gg, n in zip(VARS, mon) if n)
        out.append(f'({co.p}/{co.q})' + ('*' + m if m else ''))
    return '+'.join(out) if out else '0'


body = 'ring S=0,(' + ','.join(map(str, VARS)) + '),dp; short=0; option(redSB);\n'
for i, nm in enumerate(names):
    body += f'poly e{i+1}={stext(sp.numer(sp.together(E2[nm][1])))};\n'
body += 'proc row(poly e){matrix m[1][4]; m[1,1]=diff(e,u2); m[1,2]=diff(e,z2); m[1,3]=diff(e,w1); m[1,4]=subst(e,u2,0,z2,0,w1,0); return(m);}\n'
body += 'ideal Call; int i,j,k; list fl; poly f; matrix cf;\n'
body += 'list E=e1,e2,e3,e4,e5,e6,e7,e8; poly unitf=c*d*(6*c+x)*(4*d+10*c+x);\n'
body += 'matrix r1=row(E[1]); matrix r2=row(E[2]); matrix r3=row(E[3]);\n'
body += 'for(k=4;k<=8;k++){matrix M[4][4]; matrix rk=row(E[k]); for(j=1;j<=4;j++){M[1,j]=r1[1,j]; M[2,j]=r2[1,j]; M[3,j]=r3[1,j]; M[4,j]=rk[1,j];}\n'
body += ' poly D=det(M); print("ROW "+string(k)+" det size "+string(size(D))); fl=factorize(D);\n'
body += ' for(i=1;i<=size(fl[1]);i++){f=fl[1][i]; if(deg(f)>0){ if(size(reduce(unitf,std(f)))==0 && deg(f)==1){print("  unit factor "+string(f)+" ^"+string(fl[2][i]));}\n'
body += '   else {print("  factor ^"+string(fl[2][i])+" size "+string(size(f))); cf=coeffs(f,d); for(j=1;j<=nrows(cf);j++){Call=Call,cf[j,1];}}}}\n'
body += ' kill M,D,rk;}\n'
body += 'Call=simplify(Call,2); ideal El=eliminate(Call,x); El=simplify(El,2);\n'
body += singular.emit('ncoeffs', 'size(Call)') + '\n'
body += 'for(i=1;i<=size(El) && i<=3;i++){print("ELIM "+string(factorize(El[i],2)));}\n'
out = singular.run(body, timeout=600, max_rss_gb=1.5)
print(out.summary(), flush=True)
if not out.ok:
    print(out.error_lines[:10], out.reason)
    raise SystemExit(3)
for ln in out.output.splitlines():
    if ln.startswith(('ROW', '  unit', '  factor', 'ELIM')):
        print('  ' + ln[:500], flush=True)
print('time', round(time.time() - T0, 1), 's')
