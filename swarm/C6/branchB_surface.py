"""Branch B on ONE flux surface.  Frame (N,u,B), N = grad psi/|grad psi|^2, [u,B]=[u,N]=0, [B,N] = -a u - c B
(a = alpha_t, c = beta_t).  I = U ds^2 + 2C ds dt + b dt^2, II = (sqrt(Delta)/2)(l,m,n), l = -N(U),
m = a U + c C - C1, n = P + a C + c b = 2P + N(b).  Profile functions of t: a,b,c,a1=N(a),c1=N(c); constants
C, C1=C', C2=C'', P, P1=P'.  Equations: Gauss, Cod_a, Cod_b, E_tt, E_st (evolution L_N II = DD N0 - N0 II h^-1 II).
Validation: exact comparison with the Riemann tensor of the 3D metric for explicit polynomial data."""
import sympy as sp, pickle, random
s, t = Y = sp.symbols('s t')
C, C1, C2, P, P1 = sp.symbols('C C1 C2 P P1')
def system(U, l, a, b, c, a1, c1, dN_extra=None):
    Dl = U * b - C**2; sq = sp.sqrt(Dl); N0 = 1 / sq
    m = a * U + c * C - C1; n = P + a * C + c * b
    h = sp.Matrix([[U, C], [C, b]]); hi = h.inv()
    II = sq / 2 * sp.Matrix([[l, m], [m, n]])
    Gam = lambda k, i, j: sum(hi[k, q] * (sp.diff(h[q, i], Y[j]) + sp.diff(h[q, j], Y[i]) - sp.diff(h[i, j], Y[q])) for q in range(2)) / 2
    # Gauss curvature via R_stst
    Gl = lambda q, i, j: (sp.diff(h[q, i], Y[j]) + sp.diff(h[q, j], Y[i]) - sp.diff(h[i, j], Y[q])) / 2
    R0101 = (sp.diff(Gl(0, 1, 1), s) - sp.diff(Gl(0, 0, 1), t)
             + sum(Gl(q, 0, 1) * Gam(q, 0, 1) - Gl(q, 0, 0) * Gam(q, 1, 1) for q in range(2)))  # = R_{stst} sign fixed below
    KG = R0101 / Dl
    cov = lambda i, j, k: sp.diff(II[i, j], Y[k]) - sum(Gam(q, i, k) * II[q, j] + Gam(q, j, k) * II[i, q] for q in range(2))
    cod_a = cov(1, 1, 0) - cov(0, 1, 1)
    cod_b = cov(0, 0, 1) - cov(0, 1, 0)
    NU = -l; Nb = n - 2 * P; NDl = NU * b + U * Nb - 2 * C * C1
    Nn = P1 + a1 * C + a * C1 + c1 * b + c * Nb; Nm = a1 * U + a * NU + c1 * C + c * C1 - C2
    NII = lambda f, Nf: sq / 2 * (Nf + f * NDl / (2 * Dl))
    hess = lambda i, j: sp.diff(N0, Y[i], Y[j]) - sum(Gam(q, i, j) * sp.diff(N0, Y[q]) for q in range(2))
    quad = lambda i, j: N0 * sum(II[i, q] * hi[q, r] * II[r, j] for q in range(2) for r in range(2))
    e_tt = NII(n, Nn) - 2 * (a * II[0, 1] + c * II[1, 1]) - hess(1, 1) + quad(1, 1)
    e_st = NII(m, Nm) - (a * II[0, 0] + c * II[0, 1]) - hess(0, 1) + quad(0, 1)
    return dict(KG=KG, gauss=II.det() - KG * Dl, cod_a=cod_a, cod_b=cod_b, e_tt=e_tt, e_st=e_st)

if __name__ == '__main__':
    # ---- validation on explicit data (not a solution: compare component by component with Riemann)
    random.seed(3); psi = sp.Symbol('psi'); X = [psi, s, t]
    rp = lambda vs, d: sum(sp.Rational(random.randint(-3, 3), random.randint(1, 3)) * vs[0]**i * vs[1]**j for i in range(d + 1) for j in range(d + 1 - i))
    Phi = 5 * t + rp([psi, t], 3) / 4; pp = 1 + psi / 3 + psi**2 / 5; Cc = 2 + psi / 2 - psi**2 / 7; be = rp([psi, t], 2) / 3
    bb = sp.diff(Phi, t) - pp; al = (sp.diff(Phi, psi) - be * bb) / Cc
    Uu = 3 + rp([psi, s], 2) / 5 + rp([s, t], 2) / 5 + psi * s * t / 3
    Dl = Uu * bb - Cc**2
    g = sp.Matrix([[1 / Dl + al**2 * Uu + 2 * al * be * Cc + be**2 * bb, al * Uu + be * Cc, al * Cc + be * bb], [al * Uu + be * Cc, Uu, Cc], [al * Cc + be * bb, Cc, bb]])
    gi = g.inv()
    Gl3 = [[[(sp.diff(g[q, i], X[j]) + sp.diff(g[q, j], X[i]) - sp.diff(g[i, j], X[q])) / 2 for j in range(3)] for i in range(3)] for q in range(3)]
    pt = {psi: sp.Rational(1, 5), s: sp.Rational(-1, 4), t: sp.Rational(1, 3)}
    G0 = [[[Gl3[q][i][j].subs(pt) for j in range(3)] for i in range(3)] for q in range(3)]
    gi0 = gi.subs(pt)
    Gu0 = [[[sum(gi0[k, q] * G0[q][i][j] for q in range(3)) for j in range(3)] for i in range(3)] for k in range(3)]
    def Rl(i, j, k, l):   # R_{ijkl} = d_k Gam_{i,jl} - d_l Gam_{i,jk} + Gam_{m,ik}... (lowered, standard)
        return (sp.diff(Gl3[i][j][l], X[k]).subs(pt) - sp.diff(Gl3[i][j][k], X[l]).subs(pt)
                - sum(G0[m][i][k] * Gu0[m][j][l] - G0[m][i][l] * Gu0[m][j][k] for m in range(3)))
    Nv = [1, -al.subs(pt), -be.subs(pt)]; uv = [0, 1, 0]; Bv = [0, 0, 1]
    con = lambda A, Bq, Cq, Dq: sum(A[i] * Bq[j] * Cq[k] * Dq[l] * Rl(i, j, k, l) for i in range(3) for j in range(3) for k in range(3) for l in range(3) if A[i] != 0 and Bq[j] != 0 and Cq[k] != 0 and Dq[l] != 0)
    Nop = lambda f: sp.diff(f, psi) - al * sp.diff(f, s) - be * sp.diff(f, t)
    a_, c_ = sp.diff(al, t), sp.diff(be, t)
    sysx = system(Uu, -Nop(Uu), a_, bb, c_, Nop(a_), Nop(c_))
    cst = {C: Cc, C1: sp.diff(Cc, psi), C2: sp.diff(Cc, psi, 2), P: sp.diff(pp, psi), P1: sp.diff(pp, psi, 2)}
    ev = lambda e: sp.nsimplify(sp.N(e.subs(cst).subs(pt), 60), rational=False) if False else sp.N(e.subs(cst).doit().subs(pt), 50)
    sq0 = sp.sqrt(Dl.subs(pt))
    R = {'gauss': con(uv, Bv, uv, Bv), 'cod_a': con(Nv, Bv, uv, Bv), 'cod_b': con(Nv, uv, uv, Bv), 'e_tt': con(Nv, Bv, Nv, Bv), 'e_st': con(Nv, uv, Nv, Bv)}
    for k in R:
        print(k, ' surface-eq / Riemann component =', sp.N(ev(sysx[k]) / sp.N(R[k], 50), 30), '  [sqrtDelta =', sp.N(sq0, 12), ']')
