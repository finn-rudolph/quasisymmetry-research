"""M46: second engine for survey.py (Singular, characteristic 0, text written here from the layers; no flint in
the algebra).  Along each boundary curve over p0 (parameter t, cone coordinates) Singular builds
A(t) = [l1 | Jacobian of the B-tops] (19 x 6), and computes the generator of the ideal of all 4 x 4 minors in Q[t]
(the rank of A is < 4 exactly at its roots), then the ranks at the special points and at the points with nr2 = 0."""
import sys
from fractions import Fraction
import sympy as sp
from math import gcd
from m46lib import load_core, layers, specialise, sing_poly, X, P0
from families import families, h0, g0, s0, t
from singrun import run_sing

p = P0
F = load_core()
def rowtxt(d, mult):
    ts = []
    for e, c in d.items():
        v = c * mult
        assert v.denominator == 1
        mono = '*'.join('%s^%d' % (n, k) for n, k in zip(X, e) if k)
        ts.append('(%d)%s' % (v.numerator, '*' + mono if mono else ''))
    return '+'.join(ts) if ts else '0'


tops, nxt = [], []
for q in F:
    d, lay = layers(q)
    a, b = specialise(lay[0], p), specialise(lay.get(1, {}), p)
    mult = 1
    for c in list(a.values()) + list(b.values()):
        mult = mult * c.denominator // gcd(mult, c.denominator)
    tops.append(rowtxt(a, mult))          # the SAME multiplier for both layers of a row
    nxt.append(rowtxt(b, mult))
PSUB = {h0: 1, g0: -2, s0: sp.Rational(3, 2)}
fam = families()


def st(e):
    """polynomial in t with rational coefficients -> Singular text '(integer polynomial)*(1/den)'"""
    P = sp.Poly(sp.expand(e), t)
    den = sp.ilcm(1, 1, *[sp.Rational(c).q for c in P.all_coeffs()])
    num = sp.expand(P.as_expr() * den)
    return '(%s)*(1/%d)' % (str(num).replace('**', '^'), den)      # 1/den is a rational literal; (int)/int would be integer division


curves = {}
for name in ('C5', 'C6', 'C2'):
    S = [sp.cancel(sp.sympify(e).subs(PSUB)) for e in fam[name]]
    curves[name] = [st(S[0]), st(S[1]), '1', st(S[2]), st(S[3])]
curves['C1'] = ['-1', 't', '0', '0', '1']
pts = {'C1nC5': '-1,1/2,0,0,1', 'z6': '-30/29,472/841,0,0,1', 'z2': '12,40,0,8/3,-14', 'Qinf': '0,1,0,0,0',
       'C3': '8/3,64/27,1,16/27,-4/3', 'C4': '4,-3,1,1/3,-3', 'z5': '4,8,1,4/3,-2', 'Ostar': '16,0,1,0,-16',
       'z_axis': '0,0,1,0,0', 'C5 at I2=1': '-1,17/2,1,0,1', 'C1 at t=3': '-1,3,0,0,1'}
scr = 'LIB "matrix.lib";\nring r = 0,(t,s1v,s2v,nr2,nr3,ni2),dp;\n'
scr += 'ideal T = %s;\n' % ',\n'.join(tops)
scr += 'ideal N = %s;\n' % ',\n'.join(nxt)
scr += 'matrix Jx = jacob(T);\n'
scr += '''proc am(poly a, poly b, poly c, poly d, poly e)
{
  int i; int j;
  matrix A[19][6];
  for (i = 1; i <= 19; i++)
  {
    if (subst(T[i], s1v, a, s2v, b, nr2, c, nr3, d, ni2, e) != 0) { print("NOT A BOUNDARY POINT, row " + string(i)); }
    A[i,1] = subst(N[i], s1v, a, s2v, b, nr2, c, nr3, d, ni2, e);
    for (j = 1; j <= 5; j++) { A[i,j+1] = subst(Jx[i,j+1], s1v, a, s2v, b, nr2, c, nr3, d, ni2, e); }
  }
  return(A);
}
proc curve(string nm, poly a, poly b, poly c, poly d, poly e)
{
  matrix A = am(a, b, c, d, e);
  def R0 = basering;
  ring r1 = 0,t,dp;
  matrix A1 = imap(R0, A);
  ideal m4 = std(minor(A1, 4));
  print(nm + ": generator of the ideal of 4x4 minors of A(t): " + string(factorize(m4[1])));
  setring R0;
}
proc pt(string nm, poly a, poly b, poly c, poly d, poly e)
{
  matrix A = am(a, b, c, d, e);
  matrix J[19][5] = submat(A, 1..19, 2..6);
  print(nm + ": rank A " + string(rank(A)) + ", rank J0 " + string(rank(J)));
}
'''
for name, co in curves.items():
    scr += 'curve("%s", %s);\n' % (name, ', '.join(co))
for name, co in pts.items():
    scr += 'pt("%s", %s);\n' % (name, co)
scr += 'quit;\n'
out, why, sec, peak = run_sing(scr, timeout=1500)
print('killed', why, '%.1fs %dMB' % (sec, peak))
print(out[-3000:])
