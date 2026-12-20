"""M311: exact check of the level structure of the linearised cylinder operator (proof.md 7.1, 'Solvability').

Operator as in helical_order.py (equations multiplied by r^2 F1, harmonic l != 0), lam1 = -48/125 (rho = 12, k = 3).
Level n unknowns: (b_r[n+1], b_theta[n], b_z[n]); level n rows: theta, z at x^{n+1}; r at x^{n+2}; div at x^n.
For n = 1..10 and l = 1..4 we check exactly:
  (a) triangularity: the level-n unknowns enter no row of a lower level;
  (b) the level-n block equals M(n): theta (lam1 Bt0/(il), 0, -n f2), z (lam1 Bz0/(il), n f2, 0),
      r (0, -il kap f2, il f2), div (n+1, il, il kap);
  (c) its {z, r, div} minor is (l f2/i)(lam1 Bz0 (1+kap^2) - n(n+1) f2), zero only at n = 3;
  (d) the rows satisfy theta + kap z + (n/(il)) r = 0.
"""
import sympy as sp
I = sp.I
N = 16
kap = sp.Rational(-1, 2)
Bt0, Bz0 = sp.Rational(1, 2), sp.Integer(1)
lam0 = sp.Rational(4, 5)
lam1 = sp.Rational(-48, 125)
Z0 = sp.Integer(0)
def z(): return [Z0]*N
def add(*a): return [sp.expand(sum((t[i] for t in a), Z0)) for i in range(N)]
def sc(c, a): return [sp.expand(c*t) for t in a]
def mul(a, b): return [sp.expand(sum((a[i]*b[n-i] for i in range(n+1)), Z0)) for n in range(N)]
def dx(a): return [sp.expand((i+1)*a[i+1]) for i in range(N-1)] + [Z0]
def inv(a):
    r = z(); r[0] = sp.Integer(1)/a[0]
    for n in range(1, N):
        r[n] = sp.expand(-sum((a[i]*r[n-i] for i in range(1, n+1)), Z0)/a[0])
    return r
X1 = z(); X1[0] = sp.Integer(1); X1[1] = sp.Integer(1)
lamS = z(); lamS[0] = lam0; lamS[1] = lam1
Bt = z(); Bz = z(); Bt[0] = Bt0; Bz[0] = Bz0
for n in range(N-1):
    s = sum((lamS[j]*Bz[n-j] for j in range(n+1)), Z0) + sum((lamS[j]*Bz[n-1-j] for j in range(n)), Z0)
    Bt[n+1] = sp.expand((s - Bt[n] - n*Bt[n])/(n+1))
    Bz[n+1] = sp.expand(-sum((lamS[j]*Bt[n-j] for j in range(n+1)), Z0)/(n+1))
B0 = [z(), Bt, Bz]
F1 = add(mul(Bt, inv(X1)), sc(kap, Bz))
assert F1[0] == 0 and F1[1] == 0
f2 = F1[2]
print('f2 =', f2, ' rho = lam1 Bz0 (1+kap^2)/f2 =', lam1*Bz0*(1+kap**2)/f2, flush=True)

def rows(b, l):
    br, bt, bzz = b
    rc = [add(sc(I*l, bzz), sc(-I*l*kap, mul(X1, bt))),
          mul(X1, add(sc(I*l*kap, br), sc(-1, dx(bzz)))),
          add(dx(mul(X1, bt)), sc(-I*l, br))]
    e = []
    for i in range(3):
        e.append(add(mul(F1, mul(X1, rc[i])), sc(-1, mul(mul(mul(X1, X1), F1), mul(lamS, b[i]))),
                     sc(lam1/(I*l), mul(mul(X1, X1), mul(b[0], B0[i])))))
    div = add(dx(mul(X1, br)), sc(I*l, bt), sc(I*l*kap, mul(X1, bzz)))
    return e, div

def level_rows(e, div, m):   # rows of level m: theta[m+1], z[m+1], r[m+2], div[m]
    return [e[1][m+1], e[2][m+1], e[0][m+2], div[m]]

ok = True
for l in range(1, 5):
    for n in range(1, 11):
        block = []
        tri = True
        for j in range(3):          # unit vector in unknown j of level n
            b = [z(), z(), z()]
            if j == 0:
                b[0][n+1] = sp.Integer(1)
            else:
                b[j][n] = sp.Integer(1)
            e, div = rows(b, l)
            for m in range(0, n):   # lower levels must not see it
                if any(sp.expand(v) != 0 for v in level_rows(e, div, m)):
                    tri = False
            block.append(level_rows(e, div, n))
        Mx = sp.Matrix(block).T     # 4 x 3: rows (theta, z, r, div), columns (b_r[n+1], b_t[n], b_z[n])
        Mpred = sp.Matrix([[lam1*Bt0/(I*l), 0, -n*f2], [lam1*Bz0/(I*l), n*f2, 0],
                           [0, -I*l*kap*f2, I*l*f2], [n+1, I*l, I*l*kap]])
        same = sp.simplify(Mx - Mpred) == sp.zeros(4, 3)
        minor = sp.simplify(Mx.extract([1, 2, 3], [0, 1, 2]).det())
        minor_pred = sp.simplify((l*f2/I)*(lam1*Bz0*(1+kap**2) - n*(n+1)*f2))
        dep = sp.simplify(Mx.row(0) + kap*Mx.row(1) + (n/(I*l))*Mx.row(2)) == sp.zeros(1, 3)
        good = tri and same and sp.simplify(minor - minor_pred) == 0 and dep and ((minor == 0) == (n == 3))
        ok = ok and good
        print(f'l={l} n={n}: triangular {tri}, block = M(n) {same}, minor {minor} (zero: {minor == 0}), '
              f'dependency {dep}, ok {good}', flush=True)
print('FINAL: level structure as stated for l = 1..4, n = 1..10:', ok, flush=True)
