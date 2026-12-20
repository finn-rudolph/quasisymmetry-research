"""M294. The radial force equation at ZERO transform, degrees 1..5, own code (X162 disk (1), b29712d1):

    (D + omega R) beta = G_psi + omega I_psi + p_psi S,   S = (G + omega I)/b^2,   psi = q/2,
    G_psi + omega I_psi = -p_psi <S>_theta   (two-angle mean; b independent of l through degree 5 here).

n = 0: omega = j2 q + j4 q^2.  Profiles p_psi = pp + pp2 q + pp4 q^2, I = I2 q + I4 q^2 + I6 q^3.
beta_j (j = 1..5) are general homogeneous polynomials whose coefficients are functions of l.
H = G + omega I is obtained from H_psi = -p_psi H <1/b^2>_theta + omega_psi I, H(0) = 1.
The axis does not enter: this equation is the same over any axis.
Prints, degree by degree, the residual  D beta_d + [omega R beta]_d - [rhs]_d  and the reading at n = 0.
"""
from math import comb
from flint import fmpq_mpoly_ctx, fmpq

TOP = 5
LEV = 3
bcoef = {m: [f"s{m}{m-i}{i}" for i in range(m + 1)] for m in range(2, TOP + 1)}
bet = {d: [f"B{d}_{i}" for i in range(d + 1)] for d in range(1, TOP + 1)}
jets = [s + "p"*i for d in bet for s in bet[d] for i in range(LEV + 1)]
prof = "pp pp2 pp4 j2 j4 I2 I4 I6".split()
names = ["u", "v"] + [s for m in bcoef for s in bcoef[m]] + jets + prof
ring = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, ring.gens()))
zero, one = ring.constant(0), ring.constant(1)
u, v = g["u"], g["v"]
q = u*u + v*v


def hom_parts(f, top):
    out = {d: zero for d in range(top + 1)}
    for e, c in zip(f.monoms(), f.coeffs()):
        d = e[0] + e[1]
        if d <= top:
            mon = one
            for s, ei in zip(names, e):
                if ei:
                    mon *= g[s]**ei
            out[d] += c*mon
    return out


def dfact(n):
    r = 1
    while n > 1:
        r *= n
        n -= 2
    return r


def mean(f):
    """theta-mean at fixed q: u^a v^b -> (a-1)!!(b-1)!!/(a+b)!! q^((a+b)/2) for a, b even."""
    out = zero
    for e, c in zip(f.monoms(), f.coeffs()):
        a, b_ = e[0], e[1]
        if a % 2 or b_ % 2:
            continue
        mon = one
        for s, ei in zip(names[2:], e[2:]):
            if ei:
                mon *= g[s]**ei
        out += c*fmpq(int(dfact(int(a) - 1)*dfact(int(b_) - 1)), int(dfact(int(a) + int(b_))))*mon*q**(int(a + b_)//2)
    return out


def R(f):
    return u*f.derivative("v") - v*f.derivative("u")


def D(f):
    deg = dict(zip(names, f.degrees()))
    out = zero
    for s in jets:
        if deg[s] > 0:
            assert not s.endswith("p"*LEV)
            out += f.derivative(s)*g[s + "p"]
    return out


b = one + u + sum((sum((g[c]*u**(m - i)*v**i for i, c in enumerate(bcoef[m])), zero) for m in bcoef), zero)
# 1/b^2 through degree TOP + 1 (not needed beyond TOP)
U = b - one
inv = zero
for j in range(TOP + 1):
    inv += (-1)**j*(j + 1)*U**j
invp = hom_parts(inv, TOP)
inv = sum(invp.values(), zero)
mb = mean(inv)                           # <1/b^2>_theta, a polynomial in q (even degrees)
mbp = hom_parts(mb, TOP)
pps = g["pp"] + g["pp2"]*q + g["pp4"]*q*q
om = g["j2"]*q + g["j4"]*q*q
I = g["I2"]*q + g["I4"]*q*q + g["I6"]*q**3


# H = sum_k h_k q^k; H_psi = 2 dH/dq = -p_psi H <1/b^2> + omega_psi I, omega_psi = 2 domega/dq
# work with coefficients in q directly
def qcoeffs(f, top):
    """f radial polynomial (function of q only) -> list of coefficients of q^k, k <= top."""
    parts = hom_parts(f, 2*top)
    out = []
    for k_ in range(top + 1):
        h = parts.get(2*k_, zero)
        c = h.subs({"u": 1, "v": 0})
        assert h == c*q**k_, "not radial"
        out.append(c)
    return out


K = 3
mbq = qcoeffs(mb, K)
ppq = [g["pp"], g["pp2"], g["pp4"], zero]
omq = [zero, g["j2"], g["j4"], zero]
Iq = [zero, g["I2"], g["I4"], g["I6"]]
h = [one] + [zero]*K
for k_ in range(K):
    # coefficient of q^k in H_psi: 2 (k+1) h_{k+1} = -[pp * h * mb]_k + [2 omega' * I]_k
    s = zero
    for a in range(k_ + 1):
        for c in range(k_ + 1 - a):
            s -= ppq[a]*h[c]*mbq[k_ - a - c]
    for a in range(1, k_ + 2):
        if k_ + 1 - a < len(Iq):
            s += 2*a*omq[a]*Iq[k_ + 1 - a] if a < len(omq) else zero
    h[k_ + 1] = s/(2*(k_ + 1))
H = sum((h[k_]*q**k_ for k_ in range(K + 1)), zero)
Gf = H - om*I
# G_psi = 2 dG/dq on the radial polynomial: use q-coefficients
Gq = qcoeffs(Gf, K + 1)
Gpsi = sum((2*k_*Gq[k_]*q**(k_ - 1) for k_ in range(1, K + 2)), zero)
Ipsi = 2*(g["I2"] + 2*g["I4"]*q + 3*g["I6"]*q*q)
S = H*inv
rhs = hom_parts(Gpsi + om*Ipsi + pps*S, TOP)
# check the mean identity through TOP: <rhs> = 0
for d in range(TOP + 1):
    assert mean(rhs[d]) == 0, ("mean identity", d)
beta = {d: sum((g[c + ""]*u**(d - i)*v**i for i, c in enumerate(bet[d])), zero) for d in bet}
lhs = {d: D(beta.get(d, zero)) + sum((hom_parts(om*R(beta[e]), TOP)[d] for e in beta if e < d), zero)
       for d in range(1, TOP + 1)}
print("radial equation at n = 0; residual_d = D beta_d + [omega R beta]_d - [rhs]_d")
for d in range(1, TOP + 1):
    res = lhs[d] - rhs[d]
    print(f"degree {d}: {res}")
print()
print("reading (each D beta_d = F_d is solvable on the circle iff the l-mean of F_d vanishes):")
print(" d=1: D beta_1 = -2 pp u                       => pp = 0, beta_1 constant")
r2 = rhs[2].subs({"pp": 0})
print(" d=2 at pp=0: rhs_2 =", r2, "        => beta_2 constant")
r3 = rhs[3].subs({"pp": 0})
print(" d=3 at pp=0: D beta_3 = rhs_3 - j2 q R beta_1, rhs_3 =", r3)
r4 = rhs[4].subs({"pp": 0})
print(" d=4 at pp=0 (R4)_0: rhs_4 - j2 q R beta_2 = 0, rhs_4 =", r4)
r5 = rhs[5].subs({"pp": 0})
print(" d=5 at pp=0 (R5_0)_0: rhs_5 - j2 q R beta_3 - j4 q^2 R beta_1 = 0, rhs_5 =", r5)
print("PASS radial0")
