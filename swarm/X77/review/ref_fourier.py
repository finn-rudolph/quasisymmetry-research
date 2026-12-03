"""Referee check of the Fourier reduction in X77 flux_tori.md, derived independently.

Independent of the lane's check_flux.py: the strain tensor is built from the covariant derivative of W^flat
(Christoffel symbols), not from the Lie derivative formula, and the Codazzi defect is the general tensor
expression nabla_i H_jk - nabla_j H_ik, not the lane's reduced equations (3).
"""
import sympy as sp

u, t = sp.symbols("u t", real=True)
k, c = sp.symbols("k c", real=True, nonzero=True)
X = (u, t)
N = sp.Function("N", positive=True)(u)
l = sp.Function("l", positive=True)(u)
w = sp.Function("w")(u)
q = sp.diag(1, l**2)
qi = q.inv()


def Gam(a, b, cc):
    return sum(qi[a, d]*(q[d, b].diff(X[cc]) + q[d, cc].diff(X[b]) - q[b, cc].diff(X[d])) for d in range(2))/2


G = [[[sp.simplify(Gam(a, b, cc)) for cc in range(2)] for b in range(2)] for a in range(2)]


def cov_covector(om):
    # (nabla om)_{ij} = d_i om_j - Gam^k_{ij} om_k
    return sp.Matrix(2, 2, lambda i, j: om[j].diff(X[i]) - sum(G[kk][i][j]*om[kk] for kk in range(2)))


def cov_sym2(H):
    # (nabla H)_{i,jk}
    return [[[H[j, kk].diff(X[i]) - sum(G[m][i][j]*H[m, kk] + G[m][i][kk]*H[j, m] for m in range(2))
              for kk in range(2)] for j in range(2)] for i in range(2)]


def codazzi(H):
    D = cov_sym2(H)
    # defect C_k = nabla_u H_{t k} - nabla_t H_{u k}
    return [sp.simplify(D[0][1][kk] - D[1][0][kk]) for kk in range(2)]


def zero(e, tag):
    e = sp.simplify(sp.expand(e))
    assert e == 0, (tag, e)


# F != 0: W = e^{ikt} w (d_u - m d_t), m = Q/l, Q = c/N  (N l b = c, F absorbed into c)
Q = c/N
m = Q/l
Wvec = sp.Matrix([w, -m*w])*sp.exp(sp.I*k*t)
Wflat = q*Wvec
H = (cov_covector(Wflat) + cov_covector(Wflat).T)/(2*N)
C_t, C_u = codazzi(H)[1], codazzi(H)[0]   # k = t-slot: meridional equation; k = u-slot: circle equation
n1 = N.diff(u)/N
p1 = l.diff(u)/l
d = l*(l.diff(u, 2) - n1*l.diff(u))
M = (k**2 + 2*d)/(k*l*Q)
growth = 3*n1 - p1 - sp.I*M
# meridional equation (slot t) is a first-order ODE for w; solve it for w' and compare
sol = sp.solve(sp.Eq(C_t, 0), w.diff(u))
assert len(sol) == 1
zero(sol[0]/w - growth, "meridional ODE")
print("meridional Codazzi component <=> w' = (3n - p - iM) w  [independent derivation]")
# substitute into the circle equation
e1 = C_u.subs(w.diff(u, 2), (growth.diff(u) + growth**2)*w).subs(w.diff(u), growth*w)
e1 = sp.simplify(e1*sp.exp(-sp.I*k*t)/w)
conj = e1.xreplace({sp.I: -sp.I})
re, im = sp.simplify((e1 + conj)/2), sp.simplify((e1 - conj)/(2*sp.I))
# imaginary part proportional to d' + (4n - 2p) d
ratio = sp.simplify(im/(d.diff(u) + (4*n1 - 2*p1)*d))
print("Im(circle eq)/(d' + (4n-2p)d) =", ratio)
assert not ratio.has(w)
zero(ratio - 1/(k*N), "imaginary part is (d' + (4n-2p)d)/(kN)")
# d' + (4n-2p) d = 0  <=>  (d N^4 / l^2)' = 0
zero((d*N**4/l**2).diff(u) - (d.diff(u) + (4*n1 - 2*p1)*d)*N**4/l**2, "integrating factor")
zero((l.diff(u)/N).diff(u) - d/(l*N), "(l'/N)' = d/(lN)")
# real part with l constant (then d = 0): proportional to N''
L0 = sp.symbols("L0", positive=True)
re_l = sp.simplify(re.subs(l, L0).doit())
print("Re(circle eq) at constant l:", sp.factor(re_l))
assert sp.simplify(re_l.subs(N.diff(u, 2), 0)) == 0
print("F != 0: imaginary part gives d' + (4n-2p)d = 0; at l' = 0 the real part is a multiple of N''.")

# F = 0: W = e^{ikt} w d_t
Wvec0 = sp.Matrix([0, w])*sp.exp(sp.I*k*t)
Wflat0 = q*Wvec0
H0 = (cov_covector(Wflat0) + cov_covector(Wflat0).T)/(2*N)
C0 = codazzi(H0)
print("F = 0 circle-slot defect:", sp.factor(sp.simplify(C0[0]*sp.exp(-sp.I*k*t))))
zero(C0[0]*sp.exp(-sp.I*k*t) - (l**3*w.diff(u)/N).diff(u)/(2*l), "F=0 first eq")
print("F = 0: circle Codazzi equation is (l^3 w'/N)' = 0, as in flux_tori.md.")
print("ALL REFEREE FOURIER CHECKS PASSED")
