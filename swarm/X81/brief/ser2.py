"""Truncated power series in two variables (x, y), total degree <= N, mod p (dense numpy arrays).

Brief-writer test code for X81 (not part of qslib). a[i, j] is the coefficient of x^i y^j; entries with
i + j > N are kept zero.
"""
import numpy as np


class S2:
    def __init__(self, N, p):
        self.N, self.p = N, p
        i, j = np.indices((N + 1, N + 1))
        self.mask = (i + j <= N)
        self.deg = i + j

    def zero(self):
        return np.zeros((self.N + 1, self.N + 1), dtype=np.int64)

    def const(self, c):
        z = self.zero(); z[0, 0] = c % self.p; return z

    def mono(self, i, j, c=1):
        z = self.zero()
        if i + j <= self.N:
            z[i, j] = c % self.p
        return z

    def red(self, a):
        a = a % self.p
        a[~self.mask] = 0
        return a

    def add(self, *xs):
        out = self.zero()
        for x in xs:
            out = out + x
        return self.red(out)

    def scal(self, c, a):
        return self.red((c % self.p) * a)

    def mul(self, a, b):
        N, p = self.N, self.p
        out = self.zero()
        nz = np.argwhere(a != 0)
        for (k, l) in nz:
            if k + l > N:
                continue
            out[k:, l:] = (out[k:, l:] + int(a[k, l]) * b[:N + 1 - k, :N + 1 - l]) % p
        return self.red(out)

    def shift(self, a, i, j, c=1):
        """c x^i y^j * a"""
        N = self.N
        out = self.zero()
        if i > N or j > N:
            return out
        out[i:, j:] = a[:N + 1 - i, :N + 1 - j]
        return self.red((c % self.p) * out)

    def inv(self, a):
        p = self.p
        c0 = pow(int(a[0, 0]), -1, p)
        x = self.const(c0)
        prec = 1
        while prec <= self.N:
            ax = self.mul(a, x)
            two = (-ax) % p; two[0, 0] = (two[0, 0] + 2) % p
            x = self.mul(x, two)
            prec *= 2
        assert (self.mul(a, x) == self.const(1)).all()
        return x

    def sqrt1(self, a):
        """square root of a series with constant term 1 (root with constant term 1)"""
        p = self.p
        assert a[0, 0] % p == 1
        x = self.const(1)
        inv2 = pow(2, -1, p)
        for _ in range(2 * (self.N + 2).bit_length() + 2):
            x = self.scal(inv2, self.add(x, self.mul(a, self.inv(x))))
        assert (self.mul(x, x) == self.red(a.copy())).all()
        return x

    def dx(self, a):
        N, p = self.N, self.p
        out = self.zero()
        out[:N, :] = (a[1:, :] * np.arange(1, N + 1)[:, None]) % p
        return self.red(out)

    def dy(self, a):
        N, p = self.N, self.p
        out = self.zero()
        out[:, :N] = (a[:, 1:] * np.arange(1, N + 1)[None, :]) % p
        return self.red(out)

    def integrate_grad(self, gx, gy):
        """q with q_x = gx, q_y = gy, q(0) = 0 (assumes compatibility through the available degree)"""
        N, p = self.N, self.p
        q = self.zero()
        for i in range(N):
            for j in range(N - i):
                # coefficient of x^(i+1) y^j from gx
                q[i + 1, j] = (gx[i, j] * pow(i + 1, -1, p)) % p
        for j in range(N):
            q[0, j + 1] = (gy[0, j] * pow(j + 1, -1, p)) % p
        q = self.red(q)
        # check the y-derivative (compatibility) below the top degree
        chk = (self.dy(q) - gy) % p
        bad = chk[self.deg < N - 1]
        assert not bad.any(), 'gradient not compatible'
        return q

    def compose_powers(self, s, m):
        """[s^0, ..., s^m] for s with zero constant term"""
        assert s[0, 0] % self.p == 0
        out = [self.const(1)]
        for _ in range(m):
            out.append(self.mul(out[-1], s))
        return out

    def coeffs(self, a, D):
        """flattened coefficients of degree <= D (graded order)"""
        return np.array([a[i, d - i] for d in range(D + 1) for i in range(d, -1, -1)], dtype=np.int64)
