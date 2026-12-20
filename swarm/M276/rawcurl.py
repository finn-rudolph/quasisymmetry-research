"""M276. The curl polynomial of step m before the free binormal term is solved (X162's engine, plateau).

Run from the repository root:  swarm/sw run M276 swarm/M276/rawcurl.py
The body of `raw_with_hooks` is X162/cartesian.py `raw` with two additions: it records the terminal polynomial
h_m = C_m(V) before the free term f u^m is added (`before[m]`) and the free coefficient itself (`free[m]`).
The returned rows are asserted equal to X162's.
Nothing is written to disk.
"""
import sys

sys.path.insert(0, "swarm/X162")
import cartesian as C  # noqa: E402

zero, one = C.zero, C.one
u, v, k, ki, n, ni, x = C.u, C.v, C.k, C.ki, C.n, C.ni, C.x
q = C.q
red, D, R, coeff, convolution, dot, volume = C.red, C.D, C.R, C.coeff, C.convolution, C.dot, C.volume
tau = C.tau


def raw_with_hooks(top=4, *, plateau=True):
    S, beta, I, G, om = C.data(top, plateau)
    X, V, Xu, Xv, rot = {}, {0: (zero, zero, one)}, {}, {}, {}
    rows, before, free = {}, {}, {}

    def put(m, N, L, T):
        X[m] = (N, L, T)
        Xu[m] = tuple(f.derivative("u") for f in X[m])
        Xv[m] = tuple(f.derivative("v") for f in X[m])
        rot[m] = tuple(R(f) for f in X[m])
        frame = (k*T - tau*L, tau*N, -k*N)
        V[m] = tuple(red(D(f) + h + sum((a*rot[m-i][j] for i, a in om.items() if m-i in rot), zero))
                     for j, (f, h) in enumerate(zip(X[m], frame)))

    def euler(m):
        return red(sum((i*dot(val, V[m-i]) for i, val in X.items() if m-i in V), zero)
                   - q*convolution(S, beta, m-2))

    def angular(m):
        return red(sum((dot(val, V[m-i]) for i, val in rot.items() if m-i in V), zero)
                   - convolution(S, I, m))

    def longitudinal(m):
        return red(sum((dot(val, V[m-i]) for i, val in V.items() if m-i in V), zero)
                   - sum((a*(angular(m-i) + convolution(S, I, m-i)) for i, a in om.items() if i <= m), zero)
                   - convolution(S, G, m))

    def jac(m):
        return red(sum((volume(A, B, V[m+2-i-j]) for i, A in Xu.items()
                        for j, B in Xv.items() if m+2-i-j in V), zero) - S[m])

    def terminal(m):
        f = red(angular(m+1) - R(euler(m+1))/(m+1))
        h, rem = divmod(f, q)
        assert not rem and u*h.derivative("u") + v*h.derivative("v") == (m-1)*h
        return h

    put(1, u*ki, k*(v - x*ni*u), zero)
    for m in range(2, top+1):
        T = -euler(m)/m
        put(m, zero, zero, T)
        N = red(ki*longitudinal(m)/2)
        put(m, N, zero, T)
        L = red(-k*jac(m-1)).integral("v")
        put(m, N, L, T)
        before[m] = terminal(m)
        f = red(ki*ni*coeff(before[m], m-1, 1)*(m+1)/(m*(m-1)))
        free[m] = f
        put(m, N, L + u**m*f, T)
        h = terminal(m)
        assert not coeff(h, m-1, 1)
        rows["Q"+str(m)] = red((m-1)*n*coeff(h, m-1, 0))
        for i in range(2, m):
            rows[f"C{m}{i}"] = coeff(h, m-1, i)
    return rows, before, free, X


if __name__ == "__main__":
    rows, before, free, X = raw_with_hooks(4)
    ref = C.raw(4, plateau=True)
    assert all(rows[s] == ref[s] for s in ref), "rows differ from X162"
    print("rows equal X162's: PASS")
    c0, c1 = coeff(before[2], 1, 0), coeff(before[2], 1, 1)
    print("m=2 raw c0 (coefficient of u), terms", len(c0), ":", c0)
    print("m=2 raw c1 (coefficient of v), terms", len(c1), ":", c1)
    # the stated compatibility  Q2 = n c0 + (D - 2p) c1
    p = C.g["P0"]
    assert red(n*c0 + D(c1) - 2*p*c1 - rows["Q2"]) == 0
    print("Q2 = n c0 + (D - 2p) c1: PASS")
    print("second-order shape, N:", X[2][0])
    print("second-order shape, L:", X[2][1])
    print("second-order shape, T:", X[2][2])
    for m in (3, 4):
        h = before[m]
        cs = [coeff(h, m-1, i) for i in range(m)]
        print("m=%d raw coefficient term counts" % m, [len(c) for c in cs])
        qm = red((m-1)*n*cs[0] + D(cs[1]) - 2*p*cs[1])
        print("  Q%d = (m-1) n c0 + (D-2p) c1:" % m, "PASS" if qm == rows["Q%d" % m] else "FAIL")
        for i in range(2, m):
            print("  C%d%d equals raw c%d:" % (m, i, i), "PASS" if cs[i] == rows["C%d%d" % (m, i)] else "differs")
