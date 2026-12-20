"""M295: three line-time harmonics, circle case, the order-n tangential equations along C (closes the circle case).

Setting of k3_circle.py at a point s0 of C (frame e1, e2, e3 at s0; n+ = (1,-i,0), n- = (1,i,0)):
  c_1 = (R/2) n+,  c_2 = c_3 = 0 on C,  d_s c_1 = alpha_s c_1 + gamma_s e3,  d_s c_0 = l e3,
  b_k = d_n c_k on C:  b_0 = (Re B0, Im B0, b3),  b_1 = A n+ + nu3 n- + D e3,  b_2 = (conj(B0)/2) n+ + eps2 e3,
  b_3 = nu3 n+.
On the open set U1 = {gamma_s != 0} of C the volume harmonic 3 gives nu3 = 0 (k3_circle.py), so b_3 = 0 and
d_s b_3 = 0 there.  The s-derivatives d_s b_k at s0 are unknowns subject to the s-derivatives of the identities that
hold along C:  b_2.c_1 = 0,  b_1.c_1 = 0 (as b_3 = 0),  b_0.c_1 = b_2.conj(c_1).
The order-n part of the tangential equation X_s.X_tau = beta_s |X_tau|^2 involves only these data and
beta_s = Im(alpha_s) (its value on C).  We compute its harmonics 1..4 and check:
  harmonic 3 = -(R/2) gamma_s eps2  (times a nonzero constant),
  harmonic 1 = c (a R conj(B0) - gamma_s b3 + l D + 3 conj(gamma_s) eps2),  a = Re(alpha_s).
Then with the volume equations of k3_circle.py (nu3 = 0):
  H2: 2 conj(B0) gamma_s - 2 a R eps2 = 0,   H1: 2 Re(A) gamma_s + conj(B0) l - a R D = 0,
  mean: mu R = 2 Re(A) l + 2 Re(B0 gamma_s) - a R b3,
we verify the elimination  gamma_s = 0 or mu = 0  in three explicit steps (polynomial identities).
Exit status 0 iff every check passes.
"""
import sys
import sympy as sp

t = sp.symbols("t")
I = sp.I
R, l, b3, a, bb, b3p = sp.symbols("R l b3 a b b3p", real=True)    # alpha_s = a + i b
names = "gamma_s A D eps2 B0 x1 y1 z1 x2 y2 z2 B0p"
z = sp.symbols(names)
zb = sp.symbols(" ".join(n + "b" for n in names.split()))
ga, A, D, eps2, B0, x1, y1, z1, x2, y2, z2, B0p = z
gab, Ab, Db, eps2b, B0b, x1b, y1b, z1b, x2b, y2b, z2b, B0pb = zb
al, alb = a + I * bb, a - I * bb
NP, NM, E3 = sp.Matrix([1, -I, 0]), sp.Matrix([1, I, 0]), sp.Matrix([0, 0, 1])
ok = True


def check(name, cond):
    global ok
    print(("PASS  " if cond else "FAIL  ") + name, flush=True)
    ok = ok and bool(cond)


def dot(u, v):
    return sp.expand((u.T * v)[0])


def lc(e, k, shift=10):
    return sp.expand(sp.Poly(sp.expand(e * t**shift), t).coeff_monomial(t ** (shift + k)))


# data on C at s0 (index k -> coefficient of t^k; conjugates for -k)
c = {1: R / 2 * NP, -1: R / 2 * NM, 0: sp.zeros(3, 1), 2: sp.zeros(3, 1), -2: sp.zeros(3, 1), 3: sp.zeros(3, 1), -3: sp.zeros(3, 1)}
dsc = {1: al * c[1] + ga * E3, -1: alb * c[-1] + gab * E3, 0: l * E3,
       2: sp.zeros(3, 1), -2: sp.zeros(3, 1), 3: sp.zeros(3, 1), -3: sp.zeros(3, 1)}
b = {0: sp.Matrix([(B0 + B0b) / 2, (B0 - B0b) / (2 * I), b3]),
     1: A * NP + D * E3, -1: Ab * NM + Db * E3,                    # nu3 = 0 on U1
     2: B0b / 2 * NP + eps2 * E3, -2: B0 / 2 * NM + eps2b * E3,
     3: sp.zeros(3, 1), -3: sp.zeros(3, 1)}
dsb = {0: sp.Matrix([(B0p + B0pb) / 2, (B0p - B0pb) / (2 * I), b3p]),
       1: x1 * NP + y1 * NM + z1 * E3, -1: x1b * NM + y1b * NP + z1b * E3,
       2: x2 * NP + y2 * NM + z2 * E3, -2: x2b * NM + y2b * NP + z2b * E3,
       3: sp.zeros(3, 1), -3: sp.zeros(3, 1)}
# s-derivatives of the identities along C, solved for y1, y2, x2 (and conjugates)
cons = {
    "d_s(b_2.c_1) = 0": dot(dsb[2], c[1]) + dot(b[2], dsc[1]),
    "d_s(b_1.c_1) = 0": dot(dsb[1], c[1]) + dot(b[1], dsc[1]),
    "d_s(b_0.c_1 - b_2.conj c_1) = 0": dot(dsb[0], c[1]) + dot(b[0], dsc[1]) - dot(dsb[2], c[-1]) - dot(b[2], dsc[-1]),
}
check("identities along C hold at s0: b_2.c_1 = 0, b_1.c_1 = 0, b_0.c_1 = b_2.conj(c_1)",
      dot(b[2], c[1]) == 0 and dot(b[1], c[1]) == 0 and sp.expand(dot(b[0], c[1]) - dot(b[2], c[-1])) == 0)
sol = sp.solve(list(cons.values()), [y2, y1, x2], dict=True)
check("the three derivative identities determine y2, y1, x2", len(sol) == 1)
sol = sol[0]
conj_map = dict(zip(z + zb, zb + z))
conj_map[I] = -I
solb = {k.xreplace(conj_map): v.xreplace(conj_map) for k, v in sol.items()}
allsub = {**sol, **solb}


def series(d):
    return sum((d[k] * t**k for k in d), sp.zeros(3, 1))


Xs0, Xs1 = series(dsc), series(dsb)
Xt0 = sum((I * k * c[k] * t**k for k in c), sp.zeros(3, 1))
Xt1 = sum((I * k * b[k] * t**k for k in b), sp.zeros(3, 1))
beta_s = bb
check("beta_s on C equals Im(alpha_s): mean of X_s.X_tau is b R^2, |X_tau|^2 = R^2",
      sp.expand(lc(dot(Xs0, Xt0), 0) - bb * R**2) == 0 and sp.expand(dot(Xt0, Xt0) - R**2) == 0)
order_n = sp.expand(dot(Xs0, Xt1) + dot(Xs1, Xt0) - beta_s * 2 * dot(Xt0, Xt1))
H = {k: sp.factor(sp.expand(lc(order_n, k).subs(allsub))) for k in range(1, 5)}
for k in range(4, 0, -1):
    print(f"  harmonic {k} of the order-n tangential equation (direction s): {H[k]}")
check("harmonic 3 is a nonzero multiple of gamma_s eps2", sp.simplify(H[3] / (ga * eps2)).free_symbols <= {R})
T1 = a * R * B0b - ga * b3 + l * D + 3 * gab * eps2
ratio = sp.simplify(H[1] / T1)
check(f"harmonic 1 is a nonzero multiple ({ratio}) of a R conj(B0) - gamma_s b3 + l D + 3 conj(gamma_s) eps2",
      ratio.free_symbols <= {R} and ratio != 0)

# elimination on U1 (gamma_s != 0, nu3 = 0), with the volume equations of k3_circle.py:
#   step 1: harmonic 3 above, gamma_s eps2 = 0                      -> eps2 = 0
#   step 2: volume H2, 2 conj(B0) gamma_s - 2 a R eps2 = 0          -> B0 = 0
#   step 3: l * (volume H1) + a R * T1 = gamma_s * (mu R)  identically when eps2 = B0 = 0  -> gamma_s mu = 0
reA, imA = sp.symbols("reA imA", real=True)
H1v = 2 * reA * ga + B0b * l - a * R * D
H2v = 2 * B0b * ga - 2 * a * R * eps2
Mv = 2 * reA * l + (B0 * ga + B0b * gab) - a * R * b3
z0 = {eps2: 0, eps2b: 0, B0: 0, B0b: 0}
check("step 2: with eps2 = 0, volume H2 reads 2 conj(B0) gamma_s", sp.expand(H2v.subs({eps2: 0}) - 2 * B0b * ga) == 0)
check("step 3: l*H1 + a R*T1 = gamma_s*(2 Re(A) l - a R b3) = gamma_s*(mu R) when eps2 = B0 = 0",
      sp.expand((l * H1v + a * R * T1).subs(z0) - ga * Mv.subs(z0)) == 0)
# the volume formulas themselves: recompute them here from the k3_circle.py set-up (nu3 = 0)
Xn = b[0] + sum((b[k] * t**k for k in (1, -1, 2, -2)), sp.zeros(3, 1))
Jv = sp.expand(sp.Matrix.hstack(Xs0, Xn, Xt0).det() / R)
Asub = {A: reA + I * imA, Ab: reA - I * imA}
check("volume harmonic 2 (nu3 = 0) equals H2/2", sp.expand(lc(Jv, 2).subs(Asub) - H2v / 2) == 0)
check("volume harmonic 1 (nu3 = 0) equals H1", sp.expand(lc(Jv, 1).subs(Asub) - H1v) == 0)
check("volume mean (nu3 = 0) equals mu R = 2 Re(A) l + 2 Re(B0 gamma_s) - a R b3", sp.expand(lc(Jv, 0).subs(Asub) - Mv) == 0)
check("volume harmonics 3, 4, 5 vanish when nu3 = 0", all(lc(Jv, k) == 0 for k in (3, 4, 5)))
print("ALL OK" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
