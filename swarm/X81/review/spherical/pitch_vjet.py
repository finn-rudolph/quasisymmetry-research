"""X81 referee (part S): germ dimension of V(B) on spherical fields, with X79's referee engine (Cartesian, mod p).

Field direction N = r(-y, x, 0) - k(r)(xz, yz, -(x^2+y^2))  (= r rho (e_phi - k e_theta), i.e. (s_z, 1, -s_R)
with s'(r) = -k), at centre (x, y, z) = X0 with |X0| = r0 rational.
k(r): (a) pitch family r k' = k(k^2-1)(11k^2-1)/(1+k^2), k(r0) = k0;  (b) controls: same k(r0) but the
ODE perturbed (r k' = G(k) + eps r^j), and constant k (X19's homogeneous field).
Reports dim V_n and dim W_n (image in 3-jets) for n = 4..nmax. Killing fields give 6.
"""
import sys, time, argparse
sys.path.insert(0, 'swarm/X79/review/core')
import numpy as np
from vjet import Ring, dims


def kseries(k0, r0, N, p, pert=None):
    """Taylor coefficients of k(r0 + rho) mod p for r k' = G(k) (+ pert(rho))."""
    a = [k0 % p]
    def mul(u, v, n):
        out = [0] * n
        for i, ui in enumerate(u[:n]):
            if ui:
                for j, vj in enumerate(v[:n - i]):
                    out[i + j] = (out[i + j] + ui * vj) % p
        return out
    for n in range(N):
        # unknown a[n+1]; equation at order rho^n: (r0+rho)(1+k^2) k' = k(k^2-1)(11k^2-1) + (1+k^2) pert
        L = n + 2
        aa = a + [0] * (L - len(a))
        k2 = mul(aa, aa, L)
        one_k2 = [(1 if i == 0 else 0) + k2[i] for i in range(L)]
        one_k2 = [x % p for x in one_k2]
        dk = [((i + 1) * aa[i + 1]) % p for i in range(L - 1)] + [0]
        rr = [r0 % p, 1] + [0] * (L - 2)
        lhs = mul(mul(rr, one_k2, L), dk, L)
        k3 = mul(k2, aa, L)
        t1 = [(k3[i] - aa[i]) % p for i in range(L)]
        t2 = [(11 * k2[i] - (1 if i == 0 else 0)) % p for i in range(L)]
        rhs = mul(t1, t2, L)
        if pert is not None:
            pr = [pert(i) % p for i in range(L)]
            rhs = [(rhs[i] + x) % p for i, x in enumerate(mul(one_k2, pr, L))]
        # lhs[n] currently lacks the a[n+1] contribution: r0 (1+k0^2) (n+1) a[n+1]
        coef = r0 * (1 + aa[0] * aa[0]) * (n + 1) % p
        a.append((rhs[n] - lhs[n]) * pow(coef, -1, p) % p)
    return a


def sqrt1(Rg, a):
    """sqrt of a series with constant term 1 (Newton)"""
    p = Rg.p
    assert a[0] % p == 1
    y = Rg.const(1); inv2 = pow(2, -1, p)
    for _ in range(8):
        y = (y + Rg.mul(a, Rg.inv(y))) * inv2 % p
    assert (Rg.mul(y, y) == a % p).all()
    return y


def field(Rg, X0, r0, kcoef):
    p = Rg.p
    x = Rg.var(0, X0[0]); y = Rg.var(1, X0[1]); z = Rg.var(2, X0[2])
    r2 = (Rg.mul(x, x) + Rg.mul(y, y) + Rg.mul(z, z)) % p
    a = r2 * pow(r0 * r0, -1, p) % p
    r = sqrt1(Rg, a) * r0 % p
    rho = r.copy(); rho[0] = (rho[0] - r0) % p
    k = Rg.compose1(kcoef, rho)
    N0 = (-Rg.mul(r, y) - Rg.mul(k, Rg.mul(x, z))) % p
    N1 = (Rg.mul(r, x) - Rg.mul(k, Rg.mul(y, z))) % p
    N2 = Rg.mul(k, (Rg.mul(x, x) + Rg.mul(y, y)) % p) % p
    return [N0, N1, N2]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--p', type=int, default=40009)
    ap.add_argument('--nmax', type=int, default=12)
    ap.add_argument('--centre', default='3,0,4')
    ap.add_argument('--k0', default='1/2')
    a = ap.parse_args()
    p = a.p
    X0 = [int(t) for t in a.centre.split(',')]
    r0 = int(round(sum(t * t for t in X0) ** 0.5)); assert r0 * r0 == sum(t * t for t in X0)
    num, den = map(int, a.k0.split('/'))
    k0 = num * pow(den, -1, p) % p
    N = a.nmax + 1
    cases = {
        'pitch': kseries(k0, r0, N, p),
        'pert_r1': kseries(k0, r0, N, p, pert=lambda i: 1 if i == 1 else 0),
        'pert_r3': kseries(k0, r0, N, p, pert=lambda i: 1 if i == 3 else 0),
        'const': [k0] + [0] * N,
        'linear': [k0, 1] + [0] * (N - 1),
    }
    Rg = Ring(N, p)
    for name, kc in cases.items():
        t = time.time()
        B = field(Rg, X0, r0, kc)
        out = []
        for n in range(4, a.nmax + 1):
            d = dims(B, Rg, n, ks=(3,))
            out.append((n, d['dimV'], d['dimW3']))
        print(f'p={p} centre={X0} k0={a.k0} {name:8s} (n, dimV, dimW3):', out, f'{time.time() - t:.1f}s', flush=True)


if __name__ == '__main__':
    main()
