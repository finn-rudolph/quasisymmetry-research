"""M278. The fourth-order jet over a circular axis at ZERO transform (n = w_0/g = 0): structure of the recurrence.

Same disk equations as swarm/X162/cartesian.py (ACCEPTED, b29712d1), rewritten without any division by n:
  * sigma = sg is a variable (cartesian.py uses sigma = -x/n);
  * omega = j2 q; beta_1, beta_2, beta_3 are homogeneous polynomials with coefficients that are FUNCTIONS of l
    (symbols with one derivative symbol each), beta_2 mean-free;
  * the free binormal coefficient f_m u^m (m = 2, 3, 4) is a function of l with derivative symbols.
Axis: circle, k constant, tau = 0, sg constant (forced for a closed circle by (1) of X166 core.md: D sg = 2 I2/k^2).
Output: (a) the radial force equation degree by degree; (b) for m = 2, 3, 4 the terminal polynomial
sum_i c_i u^(m-1-i) v^i: how each c_i depends on f_m and D f_m.
"""
import sys
from flint import fmpq_mpoly_ctx

fun = ["B10", "B01", "B2c", "B2d", "B30", "B21", "B12", "B03", "F2", "F3", "F4"]
LEV = 8
jets = [f + "p"*i for f in fun for i in range(LEV + 1)]
profiles = "b20 b11 b02 c30 c21 c12 c03 e40 e31 e22 e13 e04 I2 I4 pp pp2 j2".split()
names = "u v k ki sg".split() + jets + profiles
ring = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, ring.gens()))
zero, one = ring.constant(0), ring.constant(1)
u, v, k, ki, sg = ring.gens()[:5]
q = u*u + v*v
rates = {}
for f in fun:
    for i in range(LEV):
        rates[f + "p"*i] = g[f + "p"*(i + 1)]


def red(f):
    return f % (k*ki - 1)


def D(f):
    deg = dict(zip(names, f.degrees()))
    assert all(deg[x + "p"*LEV] <= 0 for x in fun)
    return red(sum((f.derivative(s)*v0 for s, v0 in rates.items() if deg[s] > 0), zero))


def R(f):
    return u*f.derivative("v") - v*f.derivative("u")


def coeff(f, m, j):
    h = f.subs({"u": 1})
    for i in range(1, j + 1):
        h = h.derivative("v")/i
    return h.subs({"v": 0})


def conv(s, t, m):
    return red(sum((w*t[m - i] for i, w in s.items() if m - i in t), zero))


top = 4
b = {0: one, 1: u}
for m, prefix in zip(range(2, top + 1), "bce"):
    b[m] = sum((u**(m - i)*v**i*g[f"{prefix}{m-i}{i}"] for i in range(m + 1)), zero)
U = {i: b[i] for i in range(1, top + 1)}
inv = {i: zero for i in U}
inv[0] = one
power = {0: one}
for j in range(1, top + 1):
    power = {i: conv(power, U, i) for i in range(j, top + 1)}
    for i, z in power.items():
        inv[i] += (-1)**j*(j + 1)*z
j2 = g["j2"]
om = {2: j2*q}
I = {2: g["I2"]*q, 4: g["I4"]*q*q}
pp, pp2 = g["pp"], g["pp2"]
H = {0: one, 2: -pp*q/2}
s2 = conv(inv, H, 2)
mean2 = (coeff(s2, 2, 0) + coeff(s2, 2, 2))/2
H[4] = (2*j2*g["I2"] - pp*mean2 - pp2)*q**2/4
S = {j: conv(inv, H, j) for j in range(top + 1)}
G = {i: red(h0 - conv(om, I, i)) for i, h0 in H.items()}
beta = {1: g["B10"]*u + g["B01"]*v,
        2: g["B2c"]*(u*u - v*v) + 2*g["B2d"]*u*v,
        3: g["B30"]*u**3 + g["B21"]*u*u*v + g["B12"]*u*v*v + g["B03"]*v**3}
# (a) radial force equation (D + omega R) beta = G_psi + omega I_psi + p_psi S, degrees 0..3
Ipsi = {i - 2: i*f//q for i, f in I.items()}
Gpsi = {i - 2: i*f//q for i, f in G.items() if i}
pres = {0: pp, 2: pp2*q}
turns = {j: R(t) for j, t in beta.items()}
print("(a) radial force equation, residual = D beta_j + [omega R beta]_j - [G_psi + omega I_psi + p_psi S]_j")
for j in range(4):
    f = Gpsi.get(j, zero) + conv(om, Ipsi, j) + conv(pres, S, j)
    res = red(D(beta.get(j, zero)) + conv(om, turns, j) - f)
    print(f"   degree {j}: {res}")

tau = zero


def dot(A, B):
    return sum((a*b_ for a, b_ in zip(A, B)), zero)


def volume(A, B, C):
    a, b_, c = A
    d, e, f = B
    return dot((b_*f - c*e, c*d - a*f, a*e - b_*d), C)


X, V, Xu, Xv, rot = {}, {0: (zero, zero, one)}, {}, {}, {}


def put(m, N, L, T):
    X[m] = (N, L, T)
    Xu[m] = tuple(f.derivative("u") for f in X[m])
    Xv[m] = tuple(f.derivative("v") for f in X[m])
    rot[m] = tuple(R(f) for f in X[m])
    frame = (k*T - tau*L, tau*N, -k*N)
    V[m] = tuple(red(D(f) + h + sum((a*rot[m - i][j] for i, a in om.items() if m - i in rot), zero))
                 for j, (f, h) in enumerate(zip(X[m], frame)))


def euler(m):
    return red(sum((i*dot(val, V[m - i]) for i, val in X.items() if m - i in V), zero) - q*conv(S, beta, m - 2))


def angular(m):
    return red(sum((dot(val, V[m - i]) for i, val in rot.items() if m - i in V), zero) - conv(S, I, m))


def longitudinal(m):
    return red(sum((dot(val, V[m - i]) for i, val in V.items() if m - i in V), zero)
               - sum((a*(angular(m - i) + conv(S, I, m - i)) for i, a in om.items() if i <= m), zero) - conv(S, G, m))


def jac(m):
    return red(sum((volume(A, B, V[m + 2 - i - j]) for i, A in Xu.items() for j, B in Xv.items()
                    if m + 2 - i - j in V), zero) - S[m])


def terminal(m):
    f = red(angular(m + 1) - R(euler(m + 1))/(m + 1))
    h, rem = divmod(f, q)
    assert not rem and u*h.derivative("u") + v*h.derivative("v") == (m - 1)*h
    return h


put(1, u*ki, k*(v + sg*u), zero)
print("degree 1: euler, longitudinal, jac(0):", euler(1), longitudinal(1), jac(0))
print("degree 1 terminal (the curl pairing 2 tau + k^2 D sg - 2 I2 at n = 0, tau = 0, D sg = 0):", terminal(1))
print("(b) terminal polynomials")
for m in range(2, top + 1):
    T = -euler(m)/m
    put(m, zero, zero, T)
    N = red(ki*longitudinal(m)/2)
    put(m, N, zero, T)
    L = red(-k*jac(m - 1)).integral("v")
    put(m, N, L + u**m*g[f"F{m}"], T)
    assert not any([euler(m), longitudinal(m), jac(m - 1)])
    h = terminal(m)
    for i in range(m):
        c = coeff(h, m - 1, i)
        dF, dFp = c.derivative(f"F{m}"), c.derivative(f"F{m}p")
        rest = c - dF*g[f"F{m}"] - dFp*g[f"F{m}p"]
        assert not rest.derivative(f"F{m}") and not rest.derivative(f"F{m}p")
        deps = sorted({s for s in jets if rest.degrees()[names.index(s)] > 0})
        assert all(not s.startswith(f"F{m}") for s in deps)
        const = rest.subs({s: 0 for s in jets if s.endswith("p")})
        print(f"   m = {m}, c_{i}: coefficient of D f_{m} = {dFp}; of f_{m} = {dF}; rest has {len(rest)} terms, "
              f"functions of l in the rest: {deps}")
        print(f"        on l-independent lower data c_{i} - (coefficient) D f_{m} = {str(const)[:300]}{' ...' if len(str(const)) > 300 else ''}  [{len(const)} terms]")
print("PASS structure at n = 0")
