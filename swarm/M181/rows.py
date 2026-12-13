"""M181: structure of the fixed-mode rows for general pairing A (used in swarm/M181/proof.md, section 5).

Run from the repository root:  swarm/sw run M181 swarm/M181/rows.py

The free differential algebra and the rows are those of swarm/X155/check_rows.py (same rules, same names;
n stands for D).  Here A is a free symbol, so nothing is specialised to the zero-pairing join.  Checked:
 1. Pe = (J n + c_u) u + H (h + A s0) + alpha e + (M n + c_y) y + c_d d, with no other variable; H = rho (g - eta t).
 2. P s0 = (n I' + p_y delta) h + p_u s0 + terms in (y, d, u, e) only; p_y delta = 2 omega t / b.
 3. X e involves (y, d, u, e) only.  X y = c e + delta h + j Y, X d = f n u + j_* Y (no s0, no h in X d).
 4. T F = 2 b^2 (g - eta t) for F = b^2 + A^2/rho^2, hence H = rho T F / (2 b^2) and p_u - 2 g = -2 H / rho.
 5. c_u (the u coefficient of [Y] in Pe) is real and free of n; printed for the record.
 6. X(Pe) = P(Xe) + ell k Pe + m n e, with Pe kept as a symbol pe, involves (y, d, u, e, pe) only: no s0, no h.
    Degrees in n of the rows used in the Gronwall step of proof.md, section 4, are printed.
Exit 3 if a check fails.
"""
import sys
from sympy import Symbol, symbols, expand, diff, cancel, Add, factor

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
y, d, u, e, s0, h = symbols("y d u e s0 h")
a = y - L * u
Dv = t * a + z * d + n * u
Tu = -n * a / rho**2 - 2 * omega * Dv
Ta = k * d + eta * Dv
Pu = expand(Tu + omega * n * u)
Py = expand(Ta + omega * n * a + T(L) * u + L * Pu)
Xd = expand(-ell * (q * a + Dv + eta * Dv))
Xy = expand(-ell * (e + k * a - q * d + rho * h) + X(L) * u)
B0 = -rho**-2
delta = -ell * rho
f = c * (1 + eta)
alpha = -eta * t
beta = k - eta * z
chi = (eta * t - g) / b
H = chi / c
J = beta * f / c
pu = 2 * eta * t
Ip = B0 * delta
M = -2 * (k + z) * omega

Ptab = dict(T_tab)
Xtab = dict(X_tab)
def PP(x): return deriv(x, Ptab, "T")
def XX(x): return deriv(x, Xtab, "X")
Ptab.update({y: Py, d: e, u: Pu, h: 0})
Xtab.update({y: Xy, d: Xd, u: s0})
Xe = expand(PP(Xd) + a0 * e + m * n * d)
Pe = expand((XX(Py) - PP(Xy - c * e) - T(c) * e - a0 * Py - m * n * y) / c)
Ps0 = expand(XX(Pu) - a0 * Pu - m * n * u)

ok = True
def check(val, name):
    global ok
    good = expand(val) == 0 or cancel(val) == 0
    print(("OK   " if good else "FAIL ") + name)
    ok &= good

state = (y, d, u, e, s0, h)
for name, row in (("Pe", Pe), ("Ps0", Ps0), ("Xe", Xe), ("Xy", Xy), ("Xd", Xd)):
    lin = all(sum(term.as_powers_dict()[v] for v in state) == 1 for term in Add.make_args(row))
    reg = all(term.as_powers_dict()[A] >= 0 for term in Add.make_args(row))
    used = [str(v) for v in state if diff(row, v) != 0]
    print(f"{name}: linear {lin}, regular in A {reg}, variables {used}")
    ok &= lin and reg

# 1
cu = cancel(diff(Pe, u).subs(n, 0))
check(diff(Pe, u) - J * n - cu, "Pe: u coefficient = J n + c_u, c_u free of n")
check(diff(Pe, s0) - H * A, "Pe: s0 coefficient = H A")
check(diff(Pe, h) - H, "Pe: h coefficient = H")
check(diff(Pe, e) - alpha, "Pe: e coefficient = alpha")
check(diff(Pe, y) - M * n - diff(Pe, y).subs(n, 0), "Pe: y coefficient = M n + c_y")
check(diff(Pe, d, n), "Pe: d coefficient free of n")
check(H - rho * (g - eta * t), "H = rho (g - eta t)")
# 2
check(diff(Ps0, h) - n * Ip - (-2 * omega * t) * delta, "Ps0: h coefficient = n I' + p_y delta")
check((-2 * omega * t) * delta - 2 * omega * t / b, "p_y delta = 2 omega t / b")
check(diff(Ps0, s0) - pu, "Ps0: s0 coefficient = p_u")
# 3
check(diff(Xe, s0), "Xe: no s0"); check(diff(Xe, h), "Xe: no h")
check(diff(Xd, s0), "Xd: no s0"); check(diff(Xd, h), "Xd: no h"); check(diff(Xd, e), "Xd: no e")
check(diff(Xy, s0), "Xy: no s0")
# 4
F = b**2 + A**2 / rho**2
check(T(F) - 2 * b**2 * (g - eta * t), "T F = 2 b^2 (g - eta t)")
check(pu - 2 * g + 2 * H / rho, "p_u - 2 g = -2 H / rho")
check(1 + eta - F / b**2, "1 + eta = F / b^2")
# 6
pe = Symbol("pe")
Ptab2 = dict(Ptab); Ptab2[e] = pe
XPe = expand(deriv(Xe, Ptab2, "T") + a0 * pe + m * n * e)
used = [str(v) for v in (y, d, u, e, s0, h, pe) if diff(XPe, v) != 0]
print("X(Pe): variables", used)
check(diff(XPe, s0), "X(Pe): no s0"); check(diff(XPe, h), "X(Pe): no h")
lin = all(sum(term.as_powers_dict()[v] for v in (y, d, u, e, pe)) == 1 for term in Add.make_args(XPe))
print("X(Pe): linear", lin); ok &= lin
for name, row, vs in (("Xy", Xy, (y, d, u, e, h)), ("Xd", Xd, (y, d, u)), ("Xe", Xe, (y, d, u, e)),
                      ("X(Pe)", XPe, (y, d, u, e, pe)), ("Pe", Pe, (y, d, u, e, s0, h)),
                      ("Pu", Pu, (y, d, u)), ("Ps0", Ps0, (y, d, u, e, s0, h))):
    degs = {str(v): max([term.as_powers_dict()[n] for term in Add.make_args(expand(diff(row, v))) if term != 0],
                        default=None) for v in vs}
    print(f"degree in n of the coefficients of {name}:", degs)
# 5
print("c_u =", factor(cu))
if not ok:
    print("a check failed"); sys.exit(3)
print("all checks passed")
