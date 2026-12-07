"""Exact checks (Fractions, no floats) of the structural identities quoted in result.md.

Run:  python3 check_identities.py        (from this directory; reads rows/)
"""
import sys
from fractions import Fraction as Fr
sys.path.insert(0, "rows")
import laurent, qform

# ---------------------------------------------------------------- (I1) divergence of the chart field
L = laurent.load("rows")
ALL = laurent.ALL
def lvar(name, e=1):
    ex = [0] * len(ALL); ex[ALL.index(name)] = e
    return {tuple(ex): Fr(1)}
def ldiff(f, name):
    i = ALL.index(name); out = {}
    for ex, co in f.items():
        if ex[i]:
            k = list(ex); k[i] -= 1
            out[tuple(k)] = out.get(tuple(k), 0) + co * ex[i]
    return out
def lsum(*fs):
    out = {}
    for f in fs:
        out = laurent.add(out, f)
    return out
def lscale(f, s):
    return {k: s * v for k, v in f.items()}
div = lsum(*[ldiff(L.field[x], x) for x in laurent.CHART])
rhs = lsum(laurent.mul(L.field["t"], lvar("t", -1)),
           lscale(laurent.mul(L.field["c"], lvar("c", -1)), Fr(-3)),
           lscale(laurent.mul(L.field["d"], lvar("d", -1)), Fr(-3)),
           lscale(laurent.mul(lvar("t", -1), lvar("d", -1)), Fr(1, 8)),
           lscale(laurent.mul(lvar("t", -1), lvar("c", -1)), Fr(1, 8)))
assert laurent.add(div, rhs, -1) == {}, "divergence identity fails"
print("(I1) div D = D(t)/t - 3 D(c)/c - 3 D(d)/d + (c+d)/(8 t c d)   : exact")

# ---------------------------------------------------------------- q-form helpers
Q = qform.load("rows")
V, IDX = qform.VARS, qform.IDX
add, mul, var, scale = qform.add, qform.mul, qform.var, qform.scale
def psum(*fs):
    out = {}
    for f in fs:
        out = add(out, f)
    return out
def coeff(f, name):
    i = IDX[name]; co = {}
    for ex, c in f.items():
        if ex[i]:
            assert ex[i] == 1
            k = list(ex); k[i] = 0
            co[tuple(k)] = c
    return co
a, t, dl, hF = var("a"), var("t"), var("dl"), var("hF")
ti = var("t", -1)
b = add(a, mul(dl, t))                      # b = a + delta t  (= conj(a) on real data)
one = {tuple([0] * len(V)): Fr(1)}

# ---------------------------------------------------------------- (I2) how the constants enter
def sym3(x, y, z):                          # coefficients of (mFFF, mFFG, mFGG, mGGG) in m((1,x),(1,y),(1,z))
    return [one, psum(x, y, z), psum(mul(x, y), mul(y, z), mul(z, x)), mul(mul(x, y), z)]
names = ("mFFF", "mFFG", "mFGG", "mGGG")
pre1 = scale(mul(dl, ti), Fr(-1))           # -delta/t
pre2 = scale(mul(dl, var("t", -2)), Fr(-1)) # -delta/t^2
for nm, c1, c2 in zip(names, sym3(a, a, b), sym3(a, b, b)):
    assert add(coeff(Q["R1_W12"], nm), mul(pre1, c1), -1) == {}, nm
    assert add(coeff(Q["R2_W21"], nm), mul(pre2, c2), -1) == {}, nm
assert coeff(Q["R1_W12"], "hFFFF") == {} and coeff(Q["R2_W21"], "hFFFF") == {}
print("(I2a) R1_W12 = -(delta/t) m(a,a,b) + ..., R2_W21 = -(delta/t^2) m(a,b,b) + ...   : exact")
pre = scale(mul(dl, ti), Fr(-2))            # -2 delta/t
for nm, cc in zip(("lFF", "lFG", "lGG"), (one, add(a, b), mul(a, b))):
    assert add(coeff(Q["W11"], nm), mul(pre, cc), -1) == {}, nm
print("(I2b) W11 = -(2 delta/t) (lFF + (a+b) lFG + a b lGG) + ...   : exact")
for j, nm in enumerate(("R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40")):
    binom = (1, 4, 6, 4, 1)[j]
    assert add(coeff(Q[nm], "hFFFF"), scale(var("t", -j), Fr(-binom, 24)), 0 - 1) == {}, nm
print("(I2c) coefficient of hFFFF in H_{j,4-j} is -binom(4,j)/(24 t^j)   : exact")
for nm in ("C3", "W11", "R0_Xi"):
    for cst in ("hFFFF",) + names:
        assert all(ex[IDX[cst]] == 0 for ex in Q[nm]), (nm, cst)
assert coeff(Q["R0_Xi"], "hFFF") == scale(one, Fr(-1))
assert coeff(Q["C3"], "hFF") == scale(var("t", -2), Fr(-1))

# ---------------------------------------------------------------- (I3) C3 at q = 0 is a linear form in N = (1, x, |a|^2)/t
jets = [IDX[f"q{j}"] for j in range(qform.NJ)] + [IDX[f"qb{j}"] for j in range(qform.NJ)]
C3_0 = {ex: c for ex, c in Q["C3"].items() if all(ex[i] == 0 for i in jets)}
omF, omG, hFF = var("omF"), var("omG"), var("hFF")
ab = mul(a, b)
want = psum(scale(ab, Fr(4)), scale(mul(omF, ab), Fr(-1)), scale(mul(mul(hF, omG), add(a, b)), Fr(-1)),
            scale(hF, Fr(5)), scale(hFF, Fr(-1)))
assert add(mul(C3_0, var("t", 2)), want, -1) == {}
print("(I3) t^2 C3 |_{q=0} = (4-omF) a b - hF omG (a+b) + 5 hF - hFF   : exact")

# ---------------------------------------------------------------- (I4) top jets of the rows
def top(nm, j):
    return coeff(Q[nm], f"q{j}"), coeff(Q[nm], f"qb{j}")
q0, qb0 = var("q0"), var("qb0")
assert top("C3", 2) == (scale(mul(ti, qb0), Fr(8)), scale(mul(ti, q0), Fr(8)))
assert top("W11", 3) == (scale(qb0, Fr(16)), scale(q0, Fr(-16)))
assert top("R0_Xi", 4) == (scale(mul(var("t", 2), qb0), Fr(-8)), {})
print("(I4) top jets: C3 ~ (8/t)(qb0 q2 + q0 qb2), W11 ~ 16 (qb0 q3 - q0 qb3), R0 ~ -8 t^2 qb0 q4   : exact")

# ---------------------------------------------------------------- (I5) (K2) is the integral of a pointwise identity
# kappa^2 (4|q|^2 - tau^2 - hF) = kappa'^2 - (x kappa^2)',  kappa^2 = 1/t, x = a + delta t/2, tau = i sigma/2,
# using only D t and D a (item 1).  Multiplied by t^3:
q0, qb0 = var("q0"), var("qb0")
sig = psum(mul(dl, t), scale(q0, Fr(2)), scale(qb0, Fr(-2)))
Dt, Da = qform.FIELD["t"], qform.FIELD["a"]
xx = add(a, scale(mul(dl, t), Fr(1, 2)))
Dx = add(Da, scale(mul(dl, Dt), Fr(1, 2)))
lhs5 = mul(mul(t, t), psum(scale(mul(q0, qb0), Fr(4)), scale(mul(sig, sig), Fr(1, 4)), scale(hF, Fr(-1))))
rhs5 = psum(scale(mul(Dt, Dt), Fr(1, 4)), scale(mul(mul(t, t), Dx), Fr(-1)), mul(mul(t, xx), Dt))
assert add(lhs5, rhs5, -1) == {}, "(I5) fails"
print("(I5) (1/t)(4 q0 qb0 + sigma^2/4 - hF) = (Dt)^2/(4t^3) - D((a + delta t/2)/t)   : exact")

# ---------------------------------------------------------------- (I6) compact form of C3
# t C3 = 8 D^2(q0 qb0) + 16 (q0+qb0) D(q0 qb0) + 4 (a q0 qb1 + b q1 qb0) - 8 q0 qb0 (a qb0 + b q0) - 4 hF q0 qb0
#        - [ (q1+qb1) + (3/2)(a+b)(q0+qb0) + 2 (q0-qb0)^2 ]/t - (10 - 2 omF) dl (q0-qb0) + 2 dl omG (b q0 - a qb0)
#        + [ (4-omF) a b - hF omG (a+b) + 5 hF - hFF ]/t
q1, qb1, q2, qb2 = var("q1"), var("qb1"), var("q2"), var("qb2")
omF, omG, hFF = var("omF"), var("omG"), var("hFF")
rho2 = mul(q0, qb0)
Drho2 = add(mul(q1, qb0), mul(q0, qb1))                                   # D(q0 qb0): sigma cancels
D2rho2 = psum(mul(q2, qb0), scale(mul(q1, qb1), Fr(2)), mul(q0, qb2))
assert add(qform.D(rho2), Drho2, -1) == {} and add(qform.D(Drho2), D2rho2, -1) == {}
S0, dq = add(q0, qb0), add(q0, qb0, -1)
c3 = psum(scale(D2rho2, Fr(8)), scale(mul(S0, Drho2), Fr(16)),
          scale(add(mul(a, mul(q0, qb1)), mul(b, mul(q1, qb0))), Fr(4)),
          scale(mul(rho2, add(mul(a, qb0), mul(b, q0))), Fr(-8)), scale(mul(hF, rho2), Fr(-4)),
          scale(mul(ti, psum(add(q1, qb1), scale(mul(add(a, b), S0), Fr(3, 2)), scale(mul(dq, dq), Fr(2)))), Fr(-1)),
          mul(mul(dl, dq), add(scale(omF, Fr(2)), scale(one, Fr(-10)))),
          scale(mul(mul(dl, omG), add(mul(b, q0), mul(a, qb0), -1)), Fr(2)),
          mul(ti, psum(mul(mul(a, b), add(scale(one, Fr(4)), omF, -1)), scale(mul(mul(hF, omG), add(a, b)), Fr(-1)),
                       scale(hF, Fr(5)), scale(hFF, Fr(-1)))))
assert add(mul(t, Q["C3"]), c3, -1) == {}, "(I6) fails"
print("(I6) t C3 = 8 D^2(q0 qb0) + 16 (q0+qb0) D(q0 qb0) + ... (compact form, see the comment in the script)   : exact")

# ---------------------------------------------------------------- (A1), (A2): a syzygy and a Bianchi identity on the chart
R = L.chart
def lsc(f, s): return {k: s * v for k, v in f.items()}
lmul = laurent.mul
T, C, Dd, A_, U, Vv, DL, OMG = (lvar(n) for n in ("t", "c", "d", "a", "u", "v", "dl", "omG"))
B_ = laurent.add(A_, lmul(DL, T))                      # b = a + delta t
mu = lsum(lmul(C, U), lsc(lmul(C, Dd), Fr(-2)), lsc(lmul(DL, OMG), Fr(-1, 6)))
mub = lsum(lmul(Dd, Vv), lsc(lmul(C, Dd), Fr(-2)), lsc(lmul(DL, OMG), Fr(1, 6)))
A1 = lsum(R["R4_H13"], lsc(lmul(lvar("t", -1), R["R3_H04"]), Fr(-4)), lsc(lmul(lmul(T, C), R["R1_W12"]), Fr(-1)),
          lmul(mu, R["R0_Xi"]))
assert A1 == {}, "A1 fails"
A1b = lsum(R["R6_H31"], lsc(lmul(T, R["R7_H40"]), Fr(-4)), lmul(Dd, R["R2_W21"]),
           lmul(lmul(mub, lvar("t", -2)), R["R0_Xi"]))
assert A1b == {}, "A1' fails"
print("(A1)  R4 - (4/t) R3 - t c R1 + (c u - 2 c d - delta omG/6) R0 = 0   : exact")
print("(A1') R6 - 4 t R7 + d R2 + (d v - 2 c d + delta omG/6) R0 / t^2 = 0   : exact")
nu = lmul(lvar("t", -1), lsum(lsc(lmul(C, U), Fr(10)), lsc(lmul(Dd, Vv), Fr(-2)), lsc(lmul(C, Dd), Fr(-16)),
                              lsc(lmul(DL, OMG), Fr(-2))))
nub = lmul(lvar("t", -1), lsum(lsc(lmul(Dd, Vv), Fr(10)), lsc(lmul(C, U), Fr(-2)), lsc(lmul(C, Dd), Fr(-16)),
                               lsc(lmul(DL, OMG), Fr(2))))
A2 = lsum(L.D(R["R1_W12"]), lmul(laurent.add(A_, lsc(C, Fr(4))), R["R1_W12"]), lsc(lmul(lmul(T, C), R["R2_W21"]), Fr(4)),
          lsc(lmul(lvar("t", -2), R["R3_H04"]), Fr(24)), lsc(R["R5_H22"], Fr(-4)), lsc(lmul(nu, R["R0_Xi"]), Fr(-1)))
assert A2 == {}, "A2 fails"
print("(A2)  D R1 + (a + 4c) R1 + 4 t c R2 + (24/t^2) R3 - 4 R5 - ((10cu - 2dv - 16cd - 2 delta omG)/t) R0 = 0   : exact")
# image of (A2) under iota (R1 -> -t R2, R2 -> -R1/t, R3 -> t^4 R7, a -> b, c <-> d, u <-> v, delta -> -delta), checked directly
A2b = lsum(lsc(lmul(T, L.D(R["R2_W21"])), Fr(-1)), lsc(lmul(L.field["t"], R["R2_W21"]), Fr(-1)),
           lsc(lmul(lmul(T, laurent.add(B_, lsc(Dd, Fr(4)))), R["R2_W21"]), Fr(-1)), lsc(lmul(Dd, R["R1_W12"]), Fr(-4)),
           lsc(lmul(lvar("t", 2), R["R7_H40"]), Fr(24)), lsc(R["R5_H22"], Fr(-4)), lsc(lmul(nub, R["R0_Xi"]), Fr(-1)))
assert A2b == {}, "A2' fails"
print("(A2') -t D R2 - D(t) R2 - t (b + 4d) R2 - 4 d R1 + 24 t^2 R7 - 4 R5 - ((10dv - 2cu - 16cd + 2 delta omG)/t) R0 = 0   : exact")
# ---------------------------------------------------------------- (I7) the constants in R5_H22
# With lambda = log w and h_G = G lambda_F + h lambda_G (div B = 0 in the coordinates (F,G,chi)), the part of the
# fourth derivative of h at the axis that contains level-5 constants is
#   (h_FFFF, h_FFFG, h_FFGG, h_FGGG, h_GGGG) ~ (hFFFF, 3 hF mFFG, mFFF + 2 hF mFGG, 2 mFFG + hF mGGG, 3 mFGG),
# and R5_H22 = -(1/(4 t^2)) h4(l_a, l_a, l_b, l_b) + (terms free of the five constants), l_a = (1,a), l_b = (1,b).
la, lb_, lt, lhF = lvar("a"), lsum(lvar("a"), lmul(lvar("dl"), lvar("t"))), lvar("t"), lvar("hF")
lone = {tuple([0] * len(ALL)): Fr(1)}
def lpow(f, n):
    out = lone
    for _ in range(n):
        out = lmul(out, f)
    return out
# symmetric functions of the second components (a, a, b, b): e_k
vals = [la, la, lb_, lb_]
import itertools
def esym(k):
    out = {}
    for idx in itertools.combinations(range(4), k):
        term = lone
        for i in idx:
            term = lmul(term, vals[i])
        out = lsum(out, term)
    return out
e1, e2, e3, e4 = esym(1), esym(2), esym(3), esym(4)
# h4(l_a,l_a,l_b,l_b) = h_FFFF + h_FFFG e1 + h_FFGG e2 + h_FGGG e3 + h_GGGG e4
expect = {"hFFFF": lone,
          "mFFF": e2,
          "mFFG": lsum(lsc(lmul(lhF, e1), Fr(3)), lsc(e3, Fr(2))),
          "mFGG": lsum(lsc(lmul(lhF, e2), Fr(2)), lsc(e4, Fr(3))),
          "mGGG": lmul(lhF, e3)}
def lcoeff(f, name):
    i = ALL.index(name); co = {}
    for ex, c in f.items():
        if ex[i]:
            assert ex[i] == 1
            k = list(ex); k[i] = 0; co[tuple(k)] = c
    return co
for name, poly in expect.items():
    got = lcoeff(R["R5_H22"], name)
    want = lsc(lmul(lvar("t", -2), poly), Fr(-1, 4))
    assert laurent.add(got, want, -1) == {}, "(I7) fails at " + name
print("(I7) R5_H22 = -(1/(4t^2)) h4(l_a,l_a,l_b,l_b) + ..., h4 = 4th derivative of h with h_G = G lam_F + h lam_G   : exact")

# ---------------------------------------------------------------- (I8) the constants in R4_H13 and R3_H04
def h4part(vs):
    """coefficients of (hFFFF, mFFF, mFFG, mFGG, mGGG) in h4(l_v1,..,l_v4)"""
    def es(k):
        out = {}
        for idx in itertools.combinations(range(4), k):
            term = lone
            for i in idx:
                term = lmul(term, vs[i])
            out = lsum(out, term)
        return out
    f1, f2, f3, f4 = es(1), es(2), es(3), es(4)
    return {"hFFFF": lone, "mFFF": f2, "mFFG": lsum(lsc(lmul(lhF, f1), Fr(3)), lsc(f3, Fr(2))),
            "mFGG": lsum(lsc(lmul(lhF, f2), Fr(2)), lsc(f4, Fr(3))), "mGGG": lmul(lhF, f3)}
def m3part(vs):
    """coefficients of (mFFF, mFFG, mFGG, mGGG) in m(l_v1, l_v2, l_v3)"""
    x1, x2, x3 = vs
    return {"hFFFF": {}, "mFFF": lone, "mFFG": lsum(x1, x2, x3),
            "mFGG": lsum(lmul(x1, x2), lmul(x1, x3), lmul(x2, x3)), "mGGG": lmul(lmul(x1, x2), x3)}
lc_, ld_, ldl = lvar("c"), lvar("d"), lvar("dl")
Da_ = L.field["a"]
h_aaab, h_aaaa = h4part([la, la, la, lb_]), h4part([la, la, la, la])
m_aaa, m_aab = m3part([la, la, la]), m3part([la, la, lb_])
alpha3 = lsum(lmul(lmul(ldl, lt), lsum(lsc(lc_, Fr(1, 4)), lsc(ld_, Fr(-1, 12)), lsc(la, Fr(-1, 8)))), lsc(Da_, Fr(1, 8)))
for name in ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG"):
    want4 = lsum(lsc(lmul(lvar("t", -1), h_aaab[name]), Fr(-1, 6)), lsc(lmul(lmul(ldl, ld_), m_aaa[name]), Fr(-1, 3)))
    assert laurent.add(lcoeff(R["R4_H13"], name), want4, -1) == {}, "(I8) R4 fails at " + name
    want3 = lsum(lsc(h_aaaa[name], Fr(-1, 24)), lsc(lmul(Da_, m_aab[name]), Fr(-1, 8)), lmul(alpha3, m_aaa[name]))
    assert laurent.add(lcoeff(R["R3_H04"], name), want3, -1) == {}, "(I8) R3 fails at " + name
print("(I8) R4_H13 = -(1/(6t)) h4(a,a,a,b) - (delta d/3) m(a,a,a) + ...;  R3_H04 = -(1/24) h4(a,a,a,a) - (Da/8) m(a,a,b)"
      " + (delta t (c/4 - d/12 - a/8) + Da/8) m(a,a,a) + ...   : exact")

# ---------------------------------------------------------------- (I9) the constants in 4 R5 - (24/t^2) R3
def m3vec(X, Y, Z):
    """coefficients of (mFFF, mFFG, mFGG, mGGG) in m(X, Y, Z) for vectors X = (X1, X2) etc."""
    (x1, x2), (y1, y2), (z1, z2) = X, Y, Z
    P3 = lambda p, q, r: lmul(lmul(p, q), r)
    return {"mFFF": P3(x1, y1, z1),
            "mFFG": lsum(P3(x1, y1, z2), P3(x1, y2, z1), P3(x2, y1, z1)),
            "mFGG": lsum(P3(x1, y2, z2), P3(x2, y1, z2), P3(x2, y2, z1)),
            "mGGG": P3(x2, y2, z2)}
va, vb = (lone, la), (lone, lb_)
Vva, Vvb = (la, lhF), (lb_, lhF)                       # V l_x = (x, hF)
LV = m3vec(Vva, va, vb); LV2 = m3vec(va, va, Vvb); maab = m3vec(va, va, vb); maaa = m3vec(va, va, va)
X9 = lsum(lsc(R["R5_H22"], Fr(4)), lsc(lmul(lvar("t", -2), R["R3_H04"]), Fr(-24)))
assert lcoeff(X9, "hFFFF") == {}
for name in ("mFFF", "mFFG", "mFGG", "mGGG"):
    inner = lsum(lsc(LV[name], Fr(2)), LV2[name], lsc(lmul(lc_, maab[name]), Fr(6)), lsc(lmul(ld_, maaa[name]), Fr(-2)))
    want = lsc(lmul(lmul(ldl, lvar("t", -1)), inner), Fr(-1))
    assert laurent.add(lcoeff(X9, name), want, -1) == {}, "(I9) fails at " + name
print("(I9) constants in 4 R5 - (24/t^2) R3: -(delta/t) [ (L_V m)(l_a,l_a,l_b) + 6 c m(l_a,l_a,l_b) - 2 d m(l_a,l_a,l_a) ]   : exact")

# ---------------------------------------------------------------- (I10) reversal grading of the q-form rows
# weight mod 2:  a, delta, omG, lFG, mFFG, mGGG -> 1;  q_j, qb_j -> j+1;  t and the other constants -> 0.
# Every monomial of a row has the same parity, i.e. the substitution  a -> -a, delta -> -delta, q_j -> (-1)^(j+1) q_j,
# qb_j -> (-1)^(j+1) qb_j, (omG, lFG, mFFG, mGGG) -> -(omG, lFG, mFFG, mGGG)  multiplies the row by +1 or -1.
wt10 = []
for name_ in V:
    if name_ in ("a", "dl", "omG", "lFG", "mFFG", "mGGG"):
        wt10.append(1)
    elif name_.startswith("qb"):
        wt10.append(int(name_[2:]) + 1)
    elif name_.startswith("q"):
        wt10.append(int(name_[1:]) + 1)
    else:
        wt10.append(0)
par10 = {}
for name_ in qform.ROWS:
    ps = {sum(e * w_ for e, w_ in zip(ex, wt10)) % 2 for ex in Q[name_]}
    assert len(ps) == 1, "(I10) fails at " + name_
    par10[name_] = "even" if ps == {0} else "odd"
print("(I10) reversal grading: every q-form row is homogeneous:", ", ".join(f"{k} {v}" for k, v in par10.items()), "  : exact")

print("all identity checks passed")
