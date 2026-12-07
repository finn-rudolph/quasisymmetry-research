"""M154 first test, step 3b (lighter than the Singular ideal): the h_F = 0 wall, branch by branch of W31's numerator.
N = F * G0 with F = -b l + b p + b + 2 l - 4 (X83's F) and G0 of degree 7 (X83's G at H = 0).
Branch F: p = (b l - b - 2 l + 4)/b; on the residue curve J = 0 and E J = 0; if b varies, Res_l(J, EJ) must vanish
identically in b.  Branch G0: Res_p(G0, J), Res_p(G0, E G0), Res_p(G0, E J), then Res_l of pairs -> polynomials in b.
Guards stripped: b, b-1, b-4 and denominators.  Exact over Q (python-flint).
"""
import sys
from pathlib import Path
import sympy as sp
from flint import fmpz_mpoly_ctx

b, l, p = sp.symbols('b l p')
rows = {}
for ln in Path('swarm/M154/brief/wall_h0_polys.txt').read_text().splitlines():
    k, n, d = ln.split('|')
    rows[k] = (sp.sympify(n), sp.sympify(d))
fld = {b: rows['Eb'][0]/rows['Eb'][1], l: rows['El'][0]/rows['El'][1], p: rows['Ep'][0]/rows['Ep'][1]}
def E(g, f=fld): return sp.cancel(sum(sp.diff(g, z)*w for z, w in f.items()))
def numer(g): return sp.expand(sp.fraction(sp.cancel(g))[0])
N, J = rows['N'][0], rows['J'][0]
fl = sp.factor_list(N)[1]
F = [q for q, e in fl if sp.Poly(q, b, l, p).total_degree() == 2][0]
G0 = [q for q, e in fl if sp.Poly(q, b, l, p).total_degree() > 2][0]
print('F =', F, '; G0 degree', sp.Poly(G0, b, l, p).total_degree(), flush=True)

ctx2 = fmpz_mpoly_ctx.get(('b', 'l'))
ctx3 = fmpz_mpoly_ctx.get(('b', 'l', 'p'))
def fz(g, ctx, var):
    P_ = sp.Poly(sp.expand(g), *var)
    P_ = P_.clear_denoms()[1]
    return ctx.from_dict({m: int(c) for m, c in P_.terms()})
gd2 = fz(b*(b-1)*(b-4), ctx2, (b, l))
def strip(f, gd):
    if f == 0: return f
    f = f.primitive()[1]
    while True:
        g = f.gcd(gd)
        if g.is_constant(): return f
        f = f // g
def show(f):
    s = str(f)
    return s if len(s) < 300 else s[:300] + ' ... (degrees %s)' % (f.degrees(),)

# ---------------- branch F
psol = sp.solve(F, p)[0]
print('branch F: p =', psol, flush=True)
EF_onF = sp.cancel(E(F).subs(p, psol))
print('E F on F = 0:', sp.factor(EF_onF), flush=True)
f2 = {b: sp.cancel(fld[b].subs(p, psol)), l: sp.cancel(fld[l].subs(p, psol))}
JF = numer(J.subs(p, psol))
JFp = strip(fz(JF, ctx2, (b, l)), gd2)
print('J on F: degrees', JFp.degrees(), flush=True)
EJF = strip(fz(numer(E(JF, f2)), ctx2, (b, l)), gd2)
print('E J on F: degrees', EJF.degrees(), flush=True)
fac = JFp.factor()
print('factors of J on F:', [(show(q), e) for q, e in fac[1]], flush=True)
R1 = strip(JFp.resultant(EJF, 'l'), gd2)
print('branch F: Res_l(J, EJ) stripped =', show(R1), flush=True)
if R1 != 0:
    print('branch F: factors of the resultant in b:', [(show(q), e) for q, e in R1.factor()[1]], flush=True)
# also the constant-amplitude subcase on F: E b = 0 means p = l/2 (b != 0)
lconst = sp.solve(sp.Eq(psol, l/2), l)
print('branch F with E b = 0: l =', lconst, flush=True)

# ---------------- branch G0
gd3 = fz(b*(b-1)*(b-4), ctx3, (b, l, p))
G0p = strip(fz(G0, ctx3, (b, l, p)), gd3)
EG0 = strip(fz(numer(E(G0)), ctx3, (b, l, p)), gd3)
Jp = strip(fz(J, ctx3, (b, l, p)), gd3)
print('branch G0: degrees G0', G0p.degrees(), 'E G0', EG0.degrees(), 'J', Jp.degrees(), flush=True)
EJp = strip(fz(numer(E(J)), ctx3, (b, l, p)), gd3)
print('E J degrees', EJp.degrees(), flush=True)
A1 = strip(G0p.resultant(EJp, 'p'), gd3)
A2 = strip(G0p.resultant(Jp, 'p'), gd3)
A0 = strip(G0p.resultant(EG0, 'p'), gd3)
print('Res_p(G0, EG0) is zero (G0 = 0 invariant):', A0 == 0, flush=True)
print('Res_p(G0, EJ) degrees', A1.degrees(), '; Res_p(G0, J) degrees', A2.degrees(), flush=True)
g = A1.gcd(A2)
print('gcd of the two (b,l) polynomials:', show(g), flush=True)
B1 = A1.resultant(A2, 'l')
B1 = strip(B1, gd3)
print('branch G0: Res_l(Res_p(G0,EJ), Res_p(G0,J)) stripped =', show(B1), flush=True)
if B1 != 0:
    print('factors:', [(show(q), e) for q, e in B1.factor()[1]], flush=True)
print('EXIT 0')
