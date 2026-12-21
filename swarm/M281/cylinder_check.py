"""Exact-profile check of the cylinder compatibility (M281, linear.md Section 3), in 40-digit arithmetic.
Claim: for b = sin a e_theta + cos a e_z and W = (u, v, w)(r) e^{i(m theta + k z)} with k_par != 0, the system
sigma(W) b = 0, div W = 0 has a nonzero solution on an interval iff, with rho = k r cot a,
      (m + rho)^4 = (m + 2 rho)^2 + (k r)^2        on the interval,
and then u = exp(int alpha), alpha = -k^2/(r k_par^2), v = i S (mu S + 2 k C) u/(r k_par^2), w = -i k S^2 u/(r k_par^2).
We build a(r) from a real root rho(r) and evaluate the four residuals from the raw formulas (no reduced algebra)."""
import mpmath as mp
mp.mp.dps = 40
I = mp.mpc(0, 1)


def run(m, k, r0, rs, root_guess):
    def rho(r):
        return mp.findroot(lambda x: (m + x)**4 - (m + 2*x)**2 - (k*r)**2, root_guess(r))
    def a(r):
        return mp.acot(rho(r) / (k*r))
    def S(r): return mp.sin(a(r))
    def Cc(r): return mp.cos(a(r))
    def kpar(r): return m*S(r)/r + k*Cc(r)
    def alpha(r): return -k**2 / (r*kpar(r)**2)
    def u(r): return mp.exp(mp.quad(alpha, [r0, r]))
    def v(r): return I*S(r)*(m*S(r)/r + 2*k*Cc(r))*u(r)/(r*kpar(r)**2)
    def w(r): return -I*k*S(r)**2*u(r)/(r*kpar(r)**2)
    out = []
    for r in rs:
        up, vp, wp = mp.diff(u, r), mp.diff(v, r), mp.diff(w, r)
        U, Vv, Ww = u(r), v(r), w(r)
        T = [[up, vp, wp], [(I*m*U - Vv)/r, (I*m*Vv + U)/r, I*m*Ww/r], [I*k*U, I*k*Vv, I*k*Ww]]
        b = [0, S(r), Cc(r)]
        sb = [sum(b[i]*(T[i][j] + T[j][i]) for i in range(3)) for j in range(3)]
        div = T[0][0] + T[1][1] + T[2][2]
        scale = abs(U) + abs(Vv) + abs(Ww)
        out.append((r, [abs(x)/scale for x in sb + [div]], scale, a(r)))
    return out


if __name__ == "__main__":
    # mode (m, k) = (0, 2): rho^4 = 4 rho^2 + 4 r^2 -> rho ~ 2 near r = 0; and (2, 1)
    for (m, k, guess) in [(0, 2, lambda r: 2.0), (2, 1, lambda r: 0.5), (3, 1, lambda r: -1.0)]:
        res = run(m, k, mp.mpf('0.3'), [mp.mpf('0.35'), mp.mpf('0.5'), mp.mpf('0.7')], guess)
        for r, rr, sc, ar in res:
            print(f"m={m} k={k} r={float(r):.2f} a={float(ar):+.5f} |W|={float(sc):.3e} residuals " +
                  " ".join(mp.nstr(x, 3) for x in rr))
    # a generic profile is NOT compatible: report (m+rho)^4 - (m+2rho)^2 - (kr)^2 for a = 0.3 + r
    for (m, k) in [(2, 1), (0, 2)]:
        vals = []
        for r in [0.35, 0.5, 0.7]:
            rho = k*r/mp.tan(0.3 + r)
            vals.append((m + rho)**4 - (m + 2*rho)**2 - (k*r)**2)
        print(f"generic a = 0.3 + r, m={m} k={k}: compatibility defect", " ".join(mp.nstr(x, 5) for x in vals))
