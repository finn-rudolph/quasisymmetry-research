"""Internal numerical check using Cartesian derivatives from the vacuum map.

SW_MEM_GB=2 swarm/sw run X147 swarm/X147/cartesian.py > swarm/X147/cartesian.txt
"""
import sys
from mpmath import mp

mp.dps = 55
vec = mp.matrix


def jacobian(fun, q):
    cols = [mp.diff(lambda t: fun(q[:i]+(t,)+q[i+1:]), q[i]) for i in range(3)]
    return vec([[v for v in col] for col in cols]).T


def check_case(values):
    m, R0, S0, a, b, lam, offset = map(mp.mpf, values.split())
    mc = 1-m
    Kc = mp.ellipk(mc)
    c = mp.ellipe(mc)/Kc

    def jac(u, param=m):
        return tuple(mp.ellipfun(fn, u, param) for fn in ("sn", "cn", "dn"))

    # All arguments here are strictly between the corresponding -K and K.
    def Gp(S):
        return (c-1)*S+mp.ellipe(mp.asin(jac(S)[0]), m)

    def Fp(R):
        sn, cn, dn = jac(R)
        return -Gp(R)-cn*dn/sn

    def H(t):
        return c*t - mp.ellipe(mp.asin(jac(t, mc)[0]), mc) + offset

    def web(q):
        u, v, z = q
        return (u+v)/4, (u-v)/4, (z+Kc)/2

    def X(q):
        R, S, t = web(q)
        sr, cr, dr = jac(R)
        ss, cs, ds = jac(S)
        st, ct, dt = jac(t, mc)
        return vec([cr*st*ds, dr*ct*cs, dt*ss])/sr

    def data(q):
        R, S, t = web(q)
        U, V = Fp(R)-Fp(R0), Gp(S)-Gp(S0)
        A1, A2 = a*mp.exp(-lam*H(t)), b*mp.exp(lam*H(t))
        L = A1*mp.cos(lam*(U-V))+A2*mp.cos(lam*(U+V))
        b1 = A1*mp.sin(lam*(U-V))
        b2 = -A2*mp.sin(lam*(U+V))
        psi = (A1+A2)**2-L**2
        return b1, b2, L, psi

    def field_and_label(q):
        b1, b2, L, psi = data(q)
        B = mp.lu_solve(jacobian(X, q).T, vec([b1, b2, -L]))
        return vec([*B, psi])

    # q=(u,v,zeta). Columns are coordinate displacements for R,S,tau.
    A = vec([[2, 2, 0], [2, -2, 0], [0, 0, 2]])
    print("m R0 S0 a b lambda h0", values, flush=True)
    errors = []
    for R, S, t in [(R0+mp.mpf(".07"), S0-mp.mpf(".08"), Kc/3),
                    (R0-mp.mpf(".04"), S0, -Kc/2)]:
        q = (2*(R+S), 2*(R-S), 2*t-Kc)
        dx = jacobian(X, q)
        det = mp.det(dx)
        if not det > 0:
            raise ValueError("orientation")
        B = field_and_label(q)[:3, :]
        dq = jacobian(field_and_label, q)
        cart = dq*dx**-1
        curl = vec([cart[2, 1]-cart[1, 2], cart[0, 2]-cart[2, 0],
                    cart[1, 0]-cart[0, 1]])
        div = sum(cart[i, i] for i in range(3))
        ell, nu, mu = 1/jac(R)[0]**2, m*jac(S)[0]**2, jac(t, mc)[2]**2
        P, E, D = (ell-nu)/4, (ell+nu-2*mu)/4, (ell-mu)*(mu-nu)/4
        b1, b2, L, psi = data(q)
        errors += [mp.norm(curl-lam*B), abs(div), abs(mp.fdot(cart[3, :], B)),
                   abs(det-P*D), abs(mp.fdot(B, B)-(b1**2+b2**2-2*E*b1*b2/P+L**2)/D)]
        # Check (6) by contracting the raw Cartesian volume, using
        # a transversal with dpsi=1 and the two tangents with dpsi=0.
        tangents = dx*A
        ds = dq[3, :]*A
        transverse = tangents[:, 0]/ds[0, 0]
        beta = [(ell-nu)/(lam*(ell-c)*(b1-b2)), (ell-mu)/(lam*(ell-c)*L)]
        for i in (1, 2):
            tangent = tangents[:, i]-ds[0, i]*transverse
            volume = mp.det(vec([list(B), list(transverse), list(tangent)]))
            errors.append(abs(volume-beta[i-1]))
        print("  det", mp.nstr(det, 8), "psi", mp.nstr(psi, 8), flush=True)
    print("  max absolute discrepancy", mp.nstr(max(errors), 8), flush=True)
    if not max(errors) < mp.mpf("1e-45"):
        raise ValueError("residual above 1e-45")


if __name__ == "__main__":
    try:
        print("mpmath decimal precision", mp.dps)
        check_case(".5 .9 .5 1 1 2.25 0")
        check_case(".31 .64 -.3 1.1 .7 -3.4 .22")
        check_case(".78 .81 0 .44 1.8 1.25 -.1")
        print("PASS")
    except Exception as exc:
        print("INCONCLUSIVE", repr(exc))
        sys.exit(3)
