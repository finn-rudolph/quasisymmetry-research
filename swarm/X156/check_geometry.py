"""Exact internal algebra checks for moments.md, starting with the DT matrix.

All expressions represent the retained jet order in that proof. No use
of the pilot code. Arclength jets are free except for k'=kx, lambda'=0.
"""

import sys
import traceback

import sympy as s


def check(name, *residuals):
    for expression in residuals:
        diff = s.cancel(expression)
        if diff != 0:
            raise ValueError(f"{name} gave {diff}")
    print("OK", name, flush=True)


def frame():
    k, x, y, x1, y1, x2, y2 = s.symbols("k x y x1 y1 x2 y2")
    lam, gamma, vl = s.symbols("lambda gamma Vlambda")
    flow = {k: k*x, x: x1, y: y1, x1: x2, y1: y2}

    def prime(f):
        return sum(speed*f.diff(z) for z, speed in flow.items())

    t, n, ell = [s.eye(3).col(i) for i in range(3)]
    tau = y+lam/2
    w = k**2
    r = x**2+y**2
    energy = r+w/4
    dt = s.Matrix.hstack(k*n, -x*n+(lam-tau)*ell, -tau*n+x*ell)
    ot = s.Matrix.hstack(k*n, -k*t+tau*ell, -tau*n)

    def along(vec):
        return vec.applyfunc(prime) + ot*vec

    def bracket(vec):
        return dt*vec - along(vec)

    def acceleration_derivative(vec):
        return along(dt*vec)+dt*bracket(vec)

    # The two normal derivatives of kN follow from flatness.
    kn_n = acceleration_derivative(n)
    kn_l = acceleration_derivative(ell)
    nk, lk, kq = n.dot(kn_n), n.dot(kn_l), ell.dot(kn_l)
    check("flatness applied to T",
          nk-(w-x1+x**2+3*tau**2-2*lam*tau),
          lk+y1+2*x*tau, kq-x1-x**2+tau**2)

    # Columns of the Hessian in evaluation order.
    ht = along(k*n)
    hn = kn_n
    hl = kn_l
    hess = s.Matrix.hstack(ht, hn, hl)
    check("Hessian and divergence", *list(hess-hess.T),
          hess.trace()-(dt*dt).trace())

    # Compute curl(curl(T)) from derivatives of lambda*T + T cross grad f.
    basis = (t, n, ell)
    grad_f = k*n
    grad_lam = k*gamma*n + vl/k*ell
    curlcurl = s.zeros(3, 1)
    for v in basis:
        d_curl = (grad_lam.dot(v)*t + lam*(dt*v)
                  + (dt*v).cross(grad_f) + t.cross(hess*v))
        curlcurl += v.cross(d_curl)
    lap_xi = prime(hess.trace()) + 2*(dt.T*hess).trace() - curlcurl.dot(grad_f)
    check("Cartesian trace (3)", lap_xi - 4*prime(energy) + vl)

    # Frame connection matrices for covariant differentiation along N,L.
    on = s.Matrix.hstack(dt*n, x*t+lk/k*ell, (tau-lam)*t-lk/k*n)
    ol = s.Matrix.hstack(dt*ell, tau*t+kq/k*ell, -x*t-kq/k*n)
    check("metric connection", *list(on+on.T), *list(ol+ol.T),
          *list(k*on*n+nk*n - hn))

    def connection(vec):
        return vec[0]*ot + vec[1]*on + vec[2]*ol

    v, u = k*ell, n/k  # V and W in the proof
    check("commutators", *list(bracket(v)),
          *list(bracket(u)-t+2*y/w*v))
    grad_logk = x*t + nk/k*n + lk/k*ell

    def energy_derivative(vec):
        # Differentiate <nabla_T N,L> using flatness and the product rule.
        dk = vec.dot(grad_logk)
        dx = prime(dk)+bracket(vec).dot(grad_logk)
        dtn = along(connection(vec)*n)+connection(bracket(vec))*n
        dtau = ell.dot(dtn)+(ot*n).dot(connection(vec)*ell)
        dy = dtau - vec.dot(grad_lam)/2
        return 2*x*dx+2*y*dy+w*dk/2

    S = x*y1-y*x1+(energy+r)*y
    H = 2*energy**2+w**2/16-(x1-2*y**2)**2-(y1+2*x*y)**2
    G = H-lam*S-lam**2*energy/2
    C = lam-gamma/2
    ep = prime(energy)
    check("V derivative, keeping E' and Vlambda",
          energy_derivative(v)+2*prime(S)-(4*y-lam)*ep+y*vl)
    check("W derivative, keeping E' and E''",
          energy_derivative(u)-(7*energy/2-3*lam**2/8-2*G/w+2*C*y
                                +(4*x*ep-prime(ep))/w))


def quartic():
    k, m, a1, b1, A0 = s.symbols("k m a1 b1 A0")
    a, b, c, d, e = s.symbols("a b c d e")
    u, v = k*a1, b1/k+m*k*a1
    form = a*u**4+4*b*u**3*v+6*c*u**2*v**2+4*d*u*v**3+e*v**4

    def V(f):
        return k*f.diff(b1)

    def Z(f):
        return f.diff(a1)/k-m*V(f)

    xi = -V(form)/A0
    lap = xi.diff(a1, 2)+xi.diff(b1, 2)
    check("physical normal traces (7)",
          V(lap) + 24*k**2*(c+2*d*m+e*(m**2+k**-4))/A0,
          Z(lap) + 24*k**2*(b+2*c*m+d*(m**2+k**-4))/A0)

    # Unit circle. Compute curl B from Psi_4, since A=1 in (87).
    # The sign may be reversed in the poloidal components of B.
    eps = s.Symbol("eps")
    rho, z = 1-a1, b1
    psi = eps*(a1**2+z**2)**2
    b_r, b_phi, b_z = psi.diff(z)/rho, 1/rho, psi.diff(a1)/rho
    j_phi = b_r.diff(z)+b_z.diff(a1)
    parallel = j_phi*b_phi/(b_phi**2+b_z**2+b_r**2)
    plap = -V(psi.diff(a1, 2)+psi.diff(b1, 2))
    core = {a1: 0, b1: 0, k: 1}
    vv = V(V(parallel)).subs(core)
    zv = Z(V(parallel)).subs(core)
    check("signed rotational control in every constant shear gauge",
          vv-32*eps, zv+32*m*eps, vv+V(plap).subs(core), zv+Z(plap).subs(core))


if __name__ == "__main__":
    try:
        frame()
        quartic()
        print("PASS geometry")
    except Exception:
        traceback.print_exc()
        print("INCOMPLETE", file=sys.stderr)
        sys.exit(3)
