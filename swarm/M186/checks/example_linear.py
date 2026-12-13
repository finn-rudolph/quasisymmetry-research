"""M186 check 11: leading strength variation of the closing example of shells.md, by a route that does not use
the normal-flow system (4) of shells.md.

Unit isodynamic shell (Phi = 1): psi_rho = f = rho (K - P rho^2/2), psi_Z = sqrt(c), c = rho^2 - a - f^2, profiles from
    P' = 3P^2/2,  K' = P(-6K^2+3KPa-2)/(2(Pa-2K)),  a' = (4K^2-8KPa+3P^2a^2-4)/(Pa-2K).
Grad-Shafranov:  Delta* psi = -rho^2 p'(psi) - a'(psi)/2,  p' = P.
Perturbation ahat = a + eps psi^m (analytic stand-in for the flat delta; the claim tested is the coefficient of
int_0^psi delta).  First order in eps:  psi = psi0 + eps psi1,
    Delta* psi1 + (rho^2 P'(psi0) + a''(psi0)/2) psi1 = -(m/2) psi0^(m-1),   psi1 = O(psi0^2) on the join psi0 = 0
(Cauchy data psi = 0, |grad psi| = G kept on the join), and
    |B|^2 - 1 = eps E / rho^2,   E = 2 grad psi0 . grad psi1 + a'(psi0) psi1 + psi0^m.
Claim of shells.md (last display):  |B|^2 - 1 = -(2K0 - a0 P0)/(rho_J^2 - a0)^2 * eps psi^(m+1)/(m+1) + O(psi^(m+2)),
rho_J the radius of the foot point on the join.  Checked as an identity of power series in (s, Z), s = psi0, at a base
point of the join: coefficients of s^j Z^i, j <= m, vanish, and the coefficient of s^(m+1) is the claimed function of Z.
Exact rational arithmetic (truncated polynomials over QQ).  The base point need not lie on a closed meridian: the
statement is local.
"""
import sympy as sp
from sympy import Rational as R, QQ
from sympy.polys.rings import ring

NT = 8                                   # total degree kept
Rg, x, Z = ring("x,Z", QQ)               # in (x, Z) the first generator is x = rho - rho0; in (s, Z) it is s
out = []
def say(*a):
    t = " ".join(str(v) for v in a); print(t, flush=True); out.append(t)

def tr(p, n=NT):
    return Rg.from_dict({mon: cf for mon, cf in p.items() if sum(mon) <= n})
def mul(a, b, n=NT): return tr(Rg(a)*Rg(b), n)
def c0(p): return Rg(p).get((0, 0), QQ(0))
def ser_fun(coeffs, u, n=NT):
    """sum coeffs[k] u^k for u without constant term (Horner, truncated)"""
    r = Rg(0)
    for cf in reversed(coeffs):
        r = mul(r, u, n) + cf
    return r
def inv(p, n=NT):
    k0 = c0(p); u = tr(p*(1/k0) - 1, n)
    return ser_fun([QQ((-1)**k) for k in range(n + 1)], u, n)*(1/k0)
def sqrt(p, r0, n=NT):
    k0 = c0(p); assert r0**2 == k0
    u = tr(p*(1/k0) - 1, n)
    return ser_fun([QQ.from_sympy(sp.binomial(R(1, 2), k)) for k in range(n + 1)], u, n)*r0
def d(p, i): return Rg(p).diff(Rg.gens[i])
def integ(p, i):
    r = {}
    for mon, cf in Rg(p).items():
        m2 = list(mon); m2[i] += 1; r[tuple(m2)] = cf/m2[i]
    return Rg.from_dict(r)
def at_Z0(p): return Rg.from_dict({mon: cf for mon, cf in Rg(p).items() if mon[1] == 0})
def subs_first(p, X, n=NT):
    """p(first generator -> X, Z), truncated"""
    byk = {}
    for (i, j), cf in Rg(p).items():
        byk.setdefault(i, {})[(0, j)] = cf
    r = Rg(0)
    for k in range(max(byk) if byk else 0, -1, -1):
        r = mul(r, X, n) + Rg.from_dict(byk.get(k, {}))
    return tr(r, n)

def profiles(K0, P0, a0, n=NT):
    """Taylor coefficients of K, P, a in psi by Picard iteration in a univariate ring"""
    R1, t = ring("t", QQ)
    t1 = lambda p: R1.from_dict({mon: cf for mon, cf in p.items() if mon[0] <= n})
    def inv1(p):
        k0 = p.get((0,), QQ(0)); u = t1(p*(1/k0) - 1); r = R1(0)
        for k in range(n, -1, -1): r = t1(r*u) + QQ((-1)**k)
        return r*(1/k0)
    int1 = lambda p: R1.from_dict({(mon[0] + 1,): cf/(mon[0] + 1) for mon, cf in p.items()})
    K, P, a = R1(K0), R1(P0), R1(a0)
    for _ in range(n + 1):
        den = inv1(t1(P*a - 2*K))
        dK = t1(t1(P*t1(-6*K*K + 3*t1(K*P)*a - 2))*den)*QQ(1, 2)
        dP = t1(P*P)*QQ(3, 2)
        da = t1(t1(4*K*K - 8*t1(K*P)*a + 3*t1(t1(P*P)*t1(a*a)) - 4)*den)
        K, P, a = int1(dK) + K0, int1(dP) + P0, int1(da) + a0
    cf = lambda p: [p.get((k,), QQ(0)) for k in range(n + 1)]
    return cf(K), cf(P), cf(a)
dser = lambda c: [(k + 1)*c[k + 1] for k in range(len(c) - 1)] + [QQ(0)]

def run(rho0, f0, rc0, P0, a0, mlist):
    rho0, f0, rc0, P0, a0 = (QQ.from_sympy(sp.Rational(v)) for v in (rho0, f0, rc0, P0, a0))
    K0 = f0/rho0 + P0*rho0**2/2
    assert rho0**2 - a0 - f0**2 == rc0**2
    say("base point: rho0 = %s, a0 = %s, P0 = %s, K0 = %s, psi_rho = %s, psi_Z = %s, 2K0 - a0 P0 = %s"
        % (rho0, a0, P0, K0, f0, rc0, 2*K0 - a0*P0))
    Kc, Pc, ac = profiles(K0, P0, a0)
    rho = x + rho0; rho2 = rho*rho
    def fc(psi):
        f = mul(rho, ser_fun(Kc, psi) - mul(ser_fun(Pc, psi), rho2)*QQ(1, 2))
        return f, tr(rho2 - ser_fun(ac, psi) - mul(f, f))
    psi = Rg(0)
    for _ in range(NT + 2):
        f, c = fc(psi)
        psi = tr(integ(at_Z0(f), 0) + integ(sqrt(c, rc0), 1))
    f, c = fc(psi)
    irho = inv(rho)
    dst = lambda u, n: tr(d(d(u, 0), 0) - mul(irho, d(u, 0)) + d(d(u, 1), 1), n)
    say("  psi0: psi_rho = f and psi_Z = sqrt(c) to degree %d: %s | Grad-Shafranov Delta* psi0 = -rho^2 P - a'/2 to degree %d: %s"
        % (NT - 2, tr(d(psi, 0) - f, NT - 2) == 0 and tr(d(psi, 1) - sqrt(c, rc0), NT - 2) == 0,
           NT - 3, tr(dst(psi, NT - 3) + mul(rho2, ser_fun(Pc, psi)) + ser_fun(dser(ac), psi)*QQ(1, 2), NT - 3) == 0))
    # inverse coordinate: first generator now read as s; X(s, Z) with psi0(X, Z) = s
    px0 = d(psi, 0).get((0, 0)); X = Rg(0)
    for _ in range(NT + 2):
        X = tr(X + (x - subs_first(psi, X))*(1/px0))
    say("  inversion psi0(X(s,Z), Z) = s to degree %d:" % NT, tr(subs_first(psi, X) - x) == 0)
    rhoJ = Rg.from_dict({mon: cf for mon, cf in (X + rho0).items() if mon[0] == 0})   # radius along the join, series in Z
    q = tr(mul(rho2, ser_fun(dser(Pc), psi)) + ser_fun(dser(dser(ac)), psi)*QQ(1, 2))
    psi_pow = [Rg(1)]
    for _ in range(4): psi_pow.append(mul(psi_pow[-1], psi))
    for m in mlist:
        dX = NT - 4                                                # degree of the unknown factor Xi
        mons = [(i, j) for i in range(dX + 1) for j in range(dX + 1 - i)]
        L = lambda u: tr(dst(u, dX) + mul(q, u, dX), dX)
        cols = [L(tr(psi_pow[2]*Rg.from_dict({mon: QQ(1)}), NT - 2)) for mon in mons]
        rhs = tr(psi_pow[m - 1]*QQ(-m, 2), dX)
        M = sp.Matrix([[QQ.to_sympy(col.get(mon, QQ(0))) for col in cols] for mon in mons])
        b = sp.Matrix([QQ.to_sympy(rhs.get(mon, QQ(0))) for mon in mons])
        assert M.rank() == len(mons), "linearized Cauchy problem not uniquely solvable at this truncation"
        sol = M.LUsolve(b)
        Xi = Rg.from_dict({mon: QQ.from_sympy(v) for mon, v in zip(mons, sol) if v != 0})
        psi1 = tr(psi_pow[2]*Xi, NT - 2)
        nE = NT - 3                                                # E is exact to this total degree
        E = tr(2*(mul(d(psi, 0), d(psi1, 0), nE) + mul(d(psi, 1), d(psi1, 1), nE))
               + mul(ser_fun(dser(ac), psi), psi1, nE) + psi_pow[m], nE)
        Bs = subs_first(mul(E, mul(irho, irho, nE), nE), X, nE)             # (|B|^2 - 1)/eps in (s, Z)
        low = all(cf == 0 for (i, j), cf in Bs.items() if i <= m)
        nz = nE - (m + 1)
        lead = [Bs.get((m + 1, j), QQ(0)) for j in range(nz + 1)]
        gJ = tr(rhoJ*rhoJ - a0, nz)
        predp = inv(mul(gJ, gJ, nz), nz)*(-(2*K0 - a0*P0)/(m + 1))
        pred = [predp.get((0, j), QQ(0)) for j in range(nz + 1)]
        say("  m = %d: psi1 unique (%d unknowns, full rank) | residual of the linearized equation to degree %d: %s | coefficients of s^j, j <= %d, in |B|^2 - 1 vanish: %s"
            % (m, len(mons), dX, L(psi1) - rhs == 0, m, low))
        say("         coefficient of s^%d through Z^%d equals -(2K0 - a0 P0)/((m+1)(rho_J^2 - a0)^2): %s"
            % (m + 1, nz, lead == pred))
        say("         its first terms:", lead[:3], "(nonconstant along the join)")

run(R(5, 4), R(9, 20), R(3, 5), 1, 1, [1, 2, 3])
run(R(5, 4), R(3, 5), R(9, 20), 2, 1, [1, 2])
open(__file__.replace('.py', '.txt'), 'w').write("\n".join(out) + "\n")
