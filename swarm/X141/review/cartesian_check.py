"""Spot checks on the lane's float64 coefficients. Run with SW_THREADS=1.

Reuse the nonlinear solve to obtain the data being tested. For the second
evaluation use a scalar potential in Cartesian coordinates, Gauss functions
for the radial parts, and high precision centered differences.
"""
import mpmath as mp
import numpy as np

from swarm.X141 import branch


def coefficients(a, amp, m, n, steps):
    source = branch.Angles(a, m, n, 2*m[-1]+8, len(n)*2+6)
    basis = branch.radial_basis(a, m, n, 24)
    c, rho, solve = branch.reference_solver(source, basis)
    c *= amp
    rho *= amp
    for _ in range(steps):
        neu, g, *_ = source.residuals(c, rho, basis)
        dc, dr = solve(neu, g)
        c -= dc
        rho -= dr
    return c, rho


def check(M, N, amp, steps):
    m, n = np.arange(M+1), 2*np.arange(1, N+1)
    a = .2
    c, rho = coefficients(a, amp, m, n, steps)
    grid = branch.Angles(a, m, n, 4*M+21, 5*N+13, .317)
    _, g, normal, strength, _ = grid.residuals(c, rho, branch.radial_basis(a, m, n, 34))
    d = mp.sqrt(1-mp.mpf(a)**2)
    b = a/(1+d)
    half = mp.mpf('.5')
    step = mp.mpf('1e-16')

    # If X=b^2 r^2, the regular solution is r^m F(X) with
    # X F''+(m+1)F'=(n^2-1/4)F/(1-X)^2. Factor out (1-X)^(n+1/2).
    def radial(i, j, X):
        p = 2*j+2+half
        return (1-X)**p * mp.hyp2f1(p, p+i, 1+i, X)

    ix = [(i, j) for i in range(M+1) for j in range(N)]
    ampij = {(i, j): mp.mpf(float(c[i, j]))/radial(i, j, b*b) for i, j in ix}

    def chi(x):
        R = mp.hypot(x[0], x[1])
        t = mp.atan2(x[1], x[0])
        z = R+mp.j*x[2]
        w = (z-d)/(b*(z+d))
        X = abs(b*w)**2
        poly = [(w**i).real for i in range(M+1)]
        sn = [mp.sin((2*j+2)*t) for j in range(N)]
        return t + mp.fsum(ampij[i,j]*radial(i,j,X)*poly[i]*sn[j]
                           for i,j in ix)/mp.sqrt(R)

    def position(s, t, r):
        w = b*r*mp.exp(mp.j*s)
        z = d*(1+w)/(1-w)
        return mp.matrix([z.real*mp.cos(t), z.real*mp.sin(t), z.imag])

    def surface(s, t):
        cs = [mp.cos(i*s) for i in range(M+1)]
        ct = [mp.cos((2*j+2)*t) for j in range(N)]
        r = 1 + mp.fsum(float(rho[i,j])*cs[i]*ct[j] for i,j in ix)
        return position(s, t, r)

    def diff(fun):
        return (fun(step)-fun(-step))/(2*step)

    def cross(a, b):
        return mp.matrix([a[u]*b[v]-b[u]*a[v] for u,v in ((1,2),(2,0),(0,1))])

    axes = [mp.eye(3)[:,k] for k in range(3)]

    def field(x):
        return mp.matrix([diff(lambda e: chi(x+e*v)) for v in axes])

    print(f"M={M} N={N} seed={amp}")
    peaks = [np.unravel_index(np.argmax(np.abs(test)), test.shape) for test in (g, normal)]
    for i,j in dict.fromkeys(peaks):
        s,t = mp.mpf(float(grid.s[i])), mp.mpf(float(grid.t[j]))
        x = surface(s,t)
        xs = diff(lambda e: surface(s+e,t))
        xt = diff(lambda e: surface(s,t+e))
        nu = cross(xt, xs)
        nu /= mp.norm(nu)
        B = field(x)
        G = 2*(chi(x+step*B)-2*chi(x)+chi(x-step*B))/step**2
        vals = [G, mp.fdot(B,nu), mp.norm(B)]
        refs = [g[i,j], normal[i,j], strength[i,j]]
        print(f"  node ({i},{j})     G, B.normal, |B|")
        print("  Cartesian     ", *(mp.nstr(v,10) for v in vals))
        print("  lane          ", *(f"{v:.9g}" for v in refs))
        if not all(abs(v-float(r)) < tol for v,r,tol in
                   zip(vals, refs, (5e-16, 5e-17, 2e-15))):
            raise ArithmeticError("Inconsistent physical values")

    if M == 60:
        # For a Euclidean generator K, differentiate the scalar K(chi).
        rows = []
        for s,t,r in [(1.1,.2,.25), (2.4,.8,.6), (.4,1.4,.9)]:
            x = position(s, t, r)
            def motions(point):
                B = field(point)
                return mp.matrix(list(B)+list(cross(point, B)))
            for v in axes:
                rows.append(list(diff(lambda e: motions(x+e*v))))
        sv = mp.svd(mp.matrix(rows), compute_uv=False)
        print("  field-only ratio on three distinct interior points", mp.nstr(sv[5]/sv[0],10))
        if sv[5]/sv[0] < mp.mpf('1e-8'):
            raise ArithmeticError("Small rank margin in the three-point screen")


if __name__ == "__main__":
    mp.mp.dps = 65
    check(8, 2, .004, 20)
    check(60, 18, .004, 20)
    check(48, 14, .02, 25)
