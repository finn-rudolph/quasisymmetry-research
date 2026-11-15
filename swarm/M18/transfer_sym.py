"""M18: the transfer T_L : K_{L-1} -> P_{L-4} in closed form (from Lemma 1), symbolic in X3's stage-2 normal form.

Normal form (X3 Lemma 4): B0 = e_z, u0 = (a,0,1),
  H = [[h11,h12,h13],[h12,-h11+a h13,h23],[h13,h23,-a h13]],
  U = [[s,t+w,a h11+h13],[t-w,-s,a h12+h23],[-a h11-h13,-a h12-h23,0]].
Symbol kernel K_n at level n (= chi_n, u_{n-1}), derived by hand (D = a d_x + d_z):
  stream:  chi = 0, u = (psi_y, -psi_x, 0), psi(x,y) of degree n            (n+1 dims)
  A:       chi = f(x,y) 2D-harmonic of degree n, u = (a z f_xx, a z f_xy, -a f_x)   (2 dims)
  B:       chi = g, harmonic, D g = 0 (g depends on y and xi = x - a z only), u = 0 (2 dims)
Transfer (Lemma 1, Remark 2):  T(chi, u) = Delta[ 2 u0.grad(grad chi . H x) + 2 (U x).grad(d_z chi) + 2 u.(H e_z) ],
a polynomial of degree n-3 (level n+1 condition).  This script (i) checks that the listed elements solve the
symbol equations, (ii) computes rank T on K_n, the image of the stream part, and the 4 -> P/P(x,y) map of A, B
symbolically, (iii) prints its 2x2 minors / rank-drop conditions.
usage: transfer_sym.py n"""
import sys
import sympy as sp

n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
x, y, z = sp.symbols('x y z')
a, h11, h12, h13, h23, s, t, w = sp.symbols('a h11 h12 h13 h23 s t w')
H = sp.Matrix([[h11, h12, h13], [h12, -h11 + a * h13, h23], [h13, h23, -a * h13]])
U = sp.Matrix([[s, t + w, a * h11 + h13], [t - w, -s, a * h12 + h23], [-a * h11 - h13, -a * h12 - h23, 0]])
X = sp.Matrix([x, y, z])
u0 = sp.Matrix([a, 0, 1])
B0 = sp.Matrix([0, 0, 1])


def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in (x, y, z)])


def lap(f):
    return sum(sp.diff(f, v, 2) for v in (x, y, z))


def D(f):
    return a * sp.diff(f, x) + sp.diff(f, z)


def symbol_residual(chi, u):
    """symbol equations at the constant background: Delta chi, div u, D grad chi - d_z u, D chi + u_z"""
    r = [lap(chi), sum(sp.diff(u[i], v) for i, v in enumerate((x, y, z)))]
    gc = grad(chi)
    r += [D(gc[i]) - sp.diff(u[i], z) for i in range(3)]
    r += [D(chi) + u[2]]
    return [sp.expand(e) for e in r]


def T(chi, u):
    gc = grad(chi)
    e = 2 * (u0.T * grad((gc.T * H * X)[0]))[0] + 2 * ((U * X).T * grad(sp.diff(chi, z)))[0] \
        + 2 * (u.T * (H * B0))[0]
    return sp.expand(lap(sp.expand(e)))


# kernel elements
I = sp.I


def reim(p_, q_, n_):
    """real and imaginary parts of (p + i q)^n for real polynomial p, q"""
    re_ = sum(sp.binomial(n_, k) * p_**(n_ - k) * q_**k * (-1)**(k // 2) for k in range(0, n_ + 1, 2))
    im_ = sum(sp.binomial(n_, k) * p_**(n_ - k) * q_**k * (-1)**(k // 2) for k in range(1, n_ + 1, 2))
    return [sp.expand(re_), sp.expand(im_)]

xi = x - a * z
elems = []
for k in range(n + 1):                                     # stream: psi = x^k y^(n-k)
    psi = x**k * y**(n - k)
    elems.append(('stream', 0, sp.Matrix([sp.diff(psi, y), -sp.diff(psi, x), 0])))
for f in reim(x, y, n):
    elems.append(('A', f, sp.Matrix([a * z * sp.diff(f, x, 2), a * z * sp.diff(f, x, y), -a * sp.diff(f, x)])))
c = sp.symbols('c', positive=True)                     # c^2 = 1 + a^2; (y, xi/c) orthonormal on u0-perp
for g in reim(c * y, xi, n):                             # = c^n * Re/Im (y + i xi/c)^n
    elems.append(('B', sp.expand(g), sp.Matrix([0, 0, 0])))

csym = sp.symbols('c', positive=True)
for name, chi, u in elems:
    res = symbol_residual(chi, u)
    res = [sp.simplify(e.subs(csym**2, 1 + a**2)) if e != 0 else 0 for e in res]
    assert all(e == 0 for e in res), (name, res)
print(f"n={n}: all {len(elems)} listed kernel elements solve the symbol equations (dim K_n should be n+5 = {n + 5})")

monos = [x**i * y**j * z**(n - 3 - i - j) for i in range(n - 2) for j in range(n - 2 - i)]


def coeffs(p):
    P = sp.Poly(sp.expand(p), x, y, z)
    return [P.coeff_monomial(m) for m in monos]


rows = [coeffs(sp.expand(T(chi, u).subs(csym**2, 1 + a**2))) for name, chi, u in elems]
M = sp.Matrix(rows).T                                      # columns = kernel elements
print("matrix T: %d x %d" % M.shape)
# generic rank at random rational parameters
import random
random.seed(1)
vals = {v: sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for v in (a, h11, h12, h13, h23, s, t, w)}
vals[a] = sp.Rational(3, 2)
Mn = M.subs(vals).subs(csym, sp.sqrt(1 + vals[a]**2))
print("generic rank:", Mn.rank(), "(expected n =", n, ")")
nst = n + 1
print("rank of stream part:", Mn[:, :nst].rank(), "(expected n-2 =", n - 2, "when (h13,h23) != 0)")
# z-free rows: monomials without z
zfree = [i for i, m in enumerate(monos) if sp.degree(m, z) == 0]
zrows = [i for i in range(len(monos)) if i not in zfree]
Mz = M[zrows, nst:]                                        # A, B contributions modulo z-free polynomials
Mzn = Mz.subs(vals).subs(csym, sp.sqrt(1 + vals[a]**2))
print("rank of (A,B) part modulo z-free polynomials:", Mzn.rank())
# symbolic: the 4 columns restricted to z-rows
Mz = Mz.applyfunc(lambda e: sp.factor(e.subs(csym, sp.sqrt(1 + a**2))))
nzr = [i for i in range(Mz.shape[0]) if any(Mz[i, j] != 0 for j in range(4))]
print(f"(A,B) z-part: {len(nzr)} non-zero rows of {Mz.shape[0]}")
for i in nzr[:12]:
    print("  row", monos[zrows[i]], ":", [Mz[i, j] for j in range(4)])

# structure: A columns in z-rows, B columns at zero strain, and B columns as polynomials in (s, t)
Azero = all(Mz[i, j] == 0 for i in range(Mz.shape[0]) for j in (0, 1))
Bst = Mz[:, 2:].subs({s: 0, t: 0}).applyfunc(sp.simplify)
print("A-part has zero z-part:", Azero, "| B-part vanishes at s=t=0:", all(e == 0 for e in Bst))
# B-part linear in (s,t)? check second derivatives
lin = all(sp.simplify(sp.diff(Mz[i, j], v1, v2)) == 0 for i in range(Mz.shape[0]) for j in (2, 3)
          for v1 in (s, t) for v2 in (s, t))
indep = all(sp.simplify(sp.diff(Mz[i, j], v)) == 0 for i in range(Mz.shape[0]) for j in (2, 3)
            for v in (h11, h12, h13, h23, w))
print("B-part linear in (s,t):", lin, "| independent of h11,h12,h13,h23,w:", indep)
# real rank-1 test: the 2x2 Gram determinant of the B columns as a quadratic form in (s, t)
Bc = Mz[:, 2:]
G2 = (Bc.T * Bc)
detG = sp.factor(sp.simplify(G2.det()))
print("det(Gram of B z-columns) =", detG)
