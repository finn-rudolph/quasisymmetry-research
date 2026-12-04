"""Referee's own check of critical_faces.md lines 35-45 (exclusion of the stationary and affine branches away from
the g-family), from own rows (own_rows.py; raw C3.txt / res_L45.json only).  Coefficients of t are Taylor
coefficients of the polynomial rows p + t q + t^2 h after substituting the stated expansions.

Stationary branch V=0, Z=U/(8d); normals V, N=Z-U/(8d); tangent U.
  0. 2x2 minors of the zeroth-order differentials in (V,N) for all row pairs; gcd.
  1. first order: solve (v1,n1) from the pair with a unit minor; the other rows' residuals (factored).
  2. second order with U=r0+t u1, V=t v1+t^2 v2, N=t n1+t^2 n2: solve (v2,n2,u1) from H30,W30,W31, then the
     remaining rows' constraints; coefficients in c.
Affine branch 16UV=U+V, Z=0; normals N1=Z, N2=16UV-U-V; tangent U; r=16U-1.
  2x2 normal minors (gcd) and the 3x3 first-order determinant of H30,W30,W31.
"""
import itertools
import time
import sympy as sp
from own_common import rows, c, d, x, U, V, Z, b, P

T0 = time.time()
names = ['H30', 'W30', 'W31', 'H40', 'H41', 'H42', 'H43', 'H44']
R = rows(names)
print('own rows', round(time.time() - T0, 1), 's', flush=True)
N, N1, N2, t, u1, v1s, n1s, v2, n2, rr = sp.symbols('N N1 N2 t u1 v1 n1 v2 n2 r')
PS = [P[k] for k in sorted(P)] + [b]


def short(e):
    s = str(e)
    return s if len(s) < 300 else s[:300] + '...'


# ---------------- stationary branch ----------------
print('=== stationary branch V=0, 8dZ=U', flush=True)
ST = {nm: tuple(sp.expand(f.subs(Z, U / (8 * d) + N)) for f in R[nm]) for nm in names}
base = {V: 0, N: 0}
A = {}
for nm in names:
    p = ST[nm][0]
    assert sp.cancel(p.subs(base)) == 0, nm
    A[nm] = (sp.cancel(sp.diff(p, V).subs(base)), sp.cancel(sp.diff(p, N).subs(base)))
minors = {}
for a, bb in itertools.combinations(names, 2):
    m = sp.factor(A[a][0] * A[bb][1] - A[a][1] * A[bb][0])
    if m != 0:
        minors[a, bb] = m
print('nonzero 2x2 minors:', len(minors), flush=True)
for k in [('H30', 'W30')] + [k for k in minors if k != ('H30', 'W30')][:3]:
    print('  minor', k, short(minors.get(k)), flush=True)
nums = [sp.numer(sp.together(m)) for m in minors.values()]
g = nums[0]
for m in nums[1:]:
    g = sp.gcd(g, m)
print('gcd of all minor numerators:', sp.factor(g), flush=True)

# first order at general U
q0 = {nm: sp.cancel(ST[nm][1].subs(base)) for nm in names}
sol1 = sp.solve([A[nm][0] * v1s + A[nm][1] * n1s + q0[nm] for nm in ('H30', 'W30')], [v1s, n1s], dict=True)[0]
res1 = {}
for nm in names[2:]:
    e = sp.factor(sp.cancel((A[nm][0] * v1s + A[nm][1] * n1s + q0[nm]).subs(sol1)))
    res1[nm] = e
    print('  first-order residual', nm, short(e), flush=True)
r0 = (4 * c + 10 * d + x) / (32 * d)
for nm in names[2:]:
    print('  first-order residual at U=r0', nm, sp.cancel(res1[nm].subs(U, r0)) == 0, flush=True)

# second order
v1v = sp.cancel(sol1[v1s].subs(U, r0)); n1v = sp.cancel(sol1[n1s].subs(U, r0))
print('  v1 =', short(sp.factor(v1v)), '\n  n1 =', short(sp.factor(n1v)), flush=True)
dU, dV, dN = t * u1, t * v1s + t**2 * v2, t * n1s + t**2 * n2


def coeff_t2(nm):
    p, q, h = ST[nm]
    X = [U, V, N]
    dl = [dU, dV, dN]
    at = {V: 0, N: 0}
    tot = 0
    # p: first and second Taylor terms (third order contributes t^3)
    for i, xi in enumerate(X):
        tot += sp.diff(p, xi).subs(at) * dl[i]
    for i, j in itertools.product(range(3), range(3)):
        tot += sp.Rational(1, 2) * sp.diff(p, X[i], X[j]).subs(at) * dl[i] * dl[j]
    tot += t * q.subs(at)
    for i, xi in enumerate(X):
        tot += t * sp.diff(q, xi).subs(at) * dl[i]
    tot += t**2 * h.subs(at)
    tot = sp.expand(tot)
    return [sp.expand(tot.coeff(t, k)) for k in (0, 1, 2)]


E2 = {}
for nm in names:
    c0, c1, c2 = coeff_t2(nm)
    c1v = sp.cancel(c1.subs({v1s: v1v, n1s: n1v}).subs(U, r0))
    assert c1v == 0 or nm not in ('H30', 'W30', 'W31'), (nm, 'first order')
    E2[nm] = (c1v, sp.expand(c2.subs({v1s: v1v, n1s: n1v}).subs(U, r0)))
    print('  ', nm, 'order1 at r0 zero:', c1v == 0, flush=True)
lin = sp.Matrix([[sp.cancel(sp.diff(E2[nm][1], w)) for w in (v2, n2, u1)] for nm in ('H30', 'W30', 'W31')])
piv = sp.factor(lin.det())
print('  second-order pivot det (H30,W30,W31 in v2,n2,u1):', short(piv), flush=True)
assert all(sp.diff(E2[nm][1], w, 2) == 0 for nm in names for w in (v2, n2, u1)), 'not linear'
# Cramer: with the unit pivot above, row k's constraint is det[[L_i, K_i]] over H30,W30,W31,k (4x4), done in Singular.
from qslib import singular
VARS = [v2, n2, u1, x, c, d] + PS


def stext(e):
    pl = sp.Poly(sp.expand(e), *VARS)
    out = []
    for mon, co in pl.terms():
        co = sp.Rational(co)
        m = '*'.join(f'{g}^{n}' for g, n in zip(VARS, mon) if n)
        out.append(f'({co.p}/{co.q})' + ('*' + m if m else ''))   # '(p/q)' is a rational literal in Singular
    return '+'.join(out) if out else '0'


body = 'ring S=0,(' + ','.join(map(str, VARS)) + '),dp; short=0; option(redSB);\n'
for i, nm in enumerate(names):
    num = sp.numer(sp.together(E2[nm][1]))
    body += f'poly e{i+1}={stext(num)};\n'
body += 'proc row(poly e){matrix m[1][4]; m[1,1]=diff(e,v2); m[1,2]=diff(e,n2); m[1,3]=diff(e,u1); m[1,4]=subst(e,v2,0,n2,0,u1,0); return(m);}\n'
body += 'ideal Call; int i,j,k; list fl; poly f; matrix cf;\n'
body += 'list E=e1,e2,e3,e4,e5,e6,e7,e8; poly unitf=c*d*(6*d+x)*(4*c+10*d+x);\n'
body += 'matrix r1=row(E[1]); matrix r2=row(E[2]); matrix r3=row(E[3]);\n'
body += 'for(k=4;k<=8;k++){matrix M[4][4]; matrix rk=row(E[k]); for(j=1;j<=4;j++){M[1,j]=r1[1,j]; M[2,j]=r2[1,j]; M[3,j]=r3[1,j]; M[4,j]=rk[1,j];}\n'
body += ' poly D=det(M); print("ROW "+string(k)+" det size "+string(size(D))); fl=factorize(D);\n'
body += ' for(i=1;i<=size(fl[1]);i++){f=fl[1][i]; if(deg(f)>0){ if(size(reduce(unitf,std(f)))==0 && deg(f)==1){print("  unit factor "+string(f)+" ^"+string(fl[2][i]));}\n'
body += '   else {print("  factor ^"+string(fl[2][i])+" size "+string(size(f))+" : "+string(f)); cf=coeffs(f,c); for(j=1;j<=nrows(cf);j++){Call=Call,cf[j,1];}}}}\n'
body += ' kill M,D,rk;}\n'
body += 'Call=simplify(Call,2); ideal El=eliminate(Call,x); El=simplify(El,2);\n'
body += singular.emit('ncoeffs', 'size(Call)') + '\n'
body += 'ideal Sx=std(Call); ' + singular.emit('stdC', 'Sx') + '\n'
body += 'for(i=1;i<=size(El);i++){print("ELIM "+string(factorize(El[i],2))+" | "+string(factorize(El[i],1)));}\n'
out = singular.run(body, timeout=400, max_rss_gb=1.5)
print(out.summary(), flush=True)
if not out.ok:
    print(out.error_lines[:10], out.reason)
    raise SystemExit(3)
for ln in out.output.splitlines():
    if ln.startswith(('ROW', '  unit', '  factor', 'ELIM')):
        print('  ' + ln[:700], flush=True)
print('  number of c-coefficients', out.values['ncoeffs'], flush=True)
print('  std of the c-coefficients (all variables):', out.values['stdC'][:1500], flush=True)

# ---------------- affine branch ----------------
print('=== affine branch Z=0, 16UV=U+V', flush=True)
Vf = (U + N2) / (16 * U - 1)
AF = {nm: tuple(sp.expand(f.subs({V: Vf, Z: N1}, simultaneous=True)) for f in R[nm]) for nm in names}
at0 = {N1: 0, N2: 0}
B = {}
for nm in names:
    p = AF[nm][0]
    assert sp.cancel(p.subs(at0)) == 0, nm
    B[nm] = (sp.cancel(sp.diff(p, N1).subs(at0)), sp.cancel(sp.diff(p, N2).subs(at0)),
             sp.cancel(AF[nm][1].subs(at0)))
Usub = (rr + 1) / 16
mins = []
for a, bb in itertools.combinations(names, 2):
    m = sp.cancel((B[a][0] * B[bb][1] - B[a][1] * B[bb][0]).subs(U, Usub))
    if m != 0:
        mins.append(sp.numer(sp.together(m)))
gg = mins[0]
for m in mins[1:]:
    gg = sp.gcd(gg, m)
print('  nonzero normal minors', len(mins), 'gcd (in r=16U-1):', sp.factor(gg), flush=True)
M3 = sp.Matrix([[B[nm][k].subs(U, Usub) for k in range(3)] for nm in ('H30', 'W30', 'W31')])
det3 = sp.factor(sp.cancel(M3.det(method='berkowitz')))
print('  3x3 first-order determinant H30,W30,W31:', det3, flush=True)
print('time', round(time.time() - T0, 1), 's')
