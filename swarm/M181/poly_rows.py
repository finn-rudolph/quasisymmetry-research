"""M181: the closed system P Z = M(D) Z and the constraint row C(D) Z = 0 of swarm/X155/determinant.md, (12)-(15),
rebuilt with the rules of swarm/X155/check_rows.py (free differential algebra; n stands for D).
Imported by poly_jets.py.  Run alone to list the generated jet symbols and the sizes of the rows:
    swarm/sw run M181 swarm/M181/poly_rows.py
"""
from sympy import Symbol, symbols, expand, diff, Add, sympify

rho, c, q, t, k, z, A, Ap, n = symbols("rho c q t k z A Ap n")
g = -q - t
ell = -c
b = -1 / (c * rho)
L = A / b
omega = L / rho**2
eta = L * omega
a0 = ell * k
T_tab = {n: 0, c: q * c, A: 0, Ap: 0, rho: t * rho}
X_tab = {n: 0, A: Ap, rho: -c * z * rho}


def deriv(x, tab, label):
    terms = []
    for s in x.free_symbols:
        if s not in tab:
            tab[s] = Symbol(label + str(s))
        if tab[s] != 0:
            terms.append(diff(x, s) * tab[s])
    return expand(sum(terms))


def T(x): return deriv(x, T_tab, "T")
def X(x): return deriv(x, X_tab, "X")


m = X(omega) - a0 * omega
y, d, u, e, s, w, h, r = vars8 = symbols("y d u e s w h r")
a = y - L * u
Dv = t * a + z * d + n * u
Tu = -n * a / rho**2 - 2 * omega * Dv
Ta = k * d + eta * Dv
Pu = expand(Tu + omega * n * u)
Py = expand(Ta + omega * n * a + T(L) * u + L * Pu)
Xd = expand(-ell * (q * a + Dv + eta * Dv))
Xy = expand(-ell * (e + k * a - q * d + rho * h) + X(L) * u)
B0 = -rho**-2
s0 = s + c * B0 * n * d
Ptab = dict(T_tab)
Xtab = dict(X_tab)
def PP(x): return deriv(x, Ptab, "T")
def XX(x): return deriv(x, Xtab, "X")
Ptab.update({y: Py, d: e, u: Pu, h: 0})
Xtab.update({y: Xy, d: Xd, u: s0, h: r / A, s: (w - r / A) / A})
Xe = expand(PP(Xd) + a0 * e + m * n * d)
Xtab[e] = Xe
Pe = expand((XX(Py) - PP(Xy - c * e) - T(c) * e - a0 * Py - m * n * y) / c)
Ptab[e] = Pe
Ps = expand(XX(Pu) - a0 * Pu - m * n * u - PP(c * B0 * n * d))
Ptab[s] = Ps
Pw = expand(-m * n * h + A * (XX(Ps) - a0 * Ps - m * n * s))
Ptab[w] = Pw
Pr = -A * m * n * h
Ptab[r] = Pr
C = expand(XX(Pe) - PP(Xe) - a0 * Pe - m * n * e)
rows = [sympify(Ptab[v]) for v in vars8]          # P Z = M Z
base = (rho, c, q, t, k, z, A, Ap)

if __name__ == "__main__":
    syms = set()
    for ex in rows + [C]:
        syms |= ex.free_symbols
    gen = sorted(str(x) for x in syms - set(vars8) - set(base) - {n})
    print("generated jet symbols:", gen)
    for name, ex in zip([str(v) for v in vars8] + ["C"], rows + [C]):
        degs = [term.as_powers_dict()[n] for term in Add.make_args(ex) if term != 0]
        print(name, "terms:", len(Add.make_args(ex)), "max degree in n:", max(degs) if degs else 0)
