"""Normal series along the line l = x-axis: f = sum_{i+j<=N} c_ij(x) y^i z^j, coefficients sympy expressions in x.
Small helper for the M26 checks (own code)."""
import sympy as sp

x = sp.Symbol('x', real=True)


class NS:
    __slots__ = ('c', 'N')

    def __init__(self, c=None, N=6):
        self.c = {k: v for k, v in (c or {}).items() if v != 0 and k[0] + k[1] <= N}
        self.N = N

    @staticmethod
    def const(v, N):
        return NS({(0, 0): sp.sympify(v)}, N)

    @staticmethod
    def Y(N):
        return NS({(1, 0): sp.Integer(1)}, N)

    @staticmethod
    def Z(N):
        return NS({(0, 1): sp.Integer(1)}, N)

    def __add__(self, o):
        if not isinstance(o, NS):
            o = NS.const(o, self.N)
        N = min(self.N, o.N)
        c = dict(self.c)
        for k, v in o.c.items():
            c[k] = c.get(k, 0) + v
        return NS({k: sp.expand(v) for k, v in c.items()}, N)

    __radd__ = __add__

    def __neg__(self):
        return NS({k: -v for k, v in self.c.items()}, self.N)

    def __sub__(self, o):
        if not isinstance(o, NS):
            o = NS.const(o, self.N)
        return self + (-o)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, NS):
            return NS({k: sp.expand(v * o) for k, v in self.c.items()}, self.N)
        N = min(self.N, o.N)
        c = {}
        for (i, j), v in self.c.items():
            for (k, l), w in o.c.items():
                if i + j + k + l <= N:
                    c[(i + k, j + l)] = c.get((i + k, j + l), 0) + v * w
        return NS({k: sp.expand(v) for k, v in c.items()}, N)

    __rmul__ = __mul__

    def dx(self):
        return NS({k: sp.diff(v, x) for k, v in self.c.items()}, self.N)

    def dy(self):          # lowers the reliable order by one
        return NS({(i - 1, j): i * v for (i, j), v in self.c.items() if i > 0}, self.N - 1)

    def dz(self):
        return NS({(i, j - 1): j * v for (i, j), v in self.c.items() if j > 0}, self.N - 1)

    def d(self, a):
        return (self.dx, self.dy, self.dz)[a]()

    def part(self, n):
        """homogeneous normal part of degree n as a sympy polynomial expression in symbols y, z"""
        yy, zz = sp.symbols('y z', real=True)
        return sp.expand(sum(v * yy**i * zz**j for (i, j), v in self.c.items() if i + j == n))

    def order(self):
        ks = [i + j for (i, j), v in self.c.items() if sp.simplify(v) != 0]
        return min(ks) if ks else None

    def simplify(self):
        return NS({k: sp.simplify(v) for k, v in self.c.items()}, self.N)


def homog(n, name, N, funcs=True):
    """generic homogeneous polynomial of degree n in (y,z) with coefficient functions name_i(x)"""
    c = {}
    for i in range(n + 1):
        c[(i, n - i)] = sp.Function('%s_%d_%d' % (name, n, i))(x) if funcs else sp.Symbol('%s_%d_%d' % (name, n, i))
    return NS(c, N)


def grad(f):
    return [f.dx(), f.dy(), f.dz()]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def lap(f):
    return f.dx().dx() + f.dy().dy() + f.dz().dz()
