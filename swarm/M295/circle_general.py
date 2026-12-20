"""M295: the circle case for K harmonics (generalises k3_circle.py, k3_circle2.py).  Usage: circle_general.py K

Class-K chart with harmonics <= K; C a curve of lines that are circles run uniformly; at a point of C (frame e1, e2,
e3; n+ = (1,-i,0), n- = (1,i,0); t = e^{i tau}):
  c_1 = (R/2) n+, c_k = 0 (k >= 2) on C;  d_s c_0 = l e3, d_s c_1 = alpha_s c_1 + gamma_s e3, alpha_s = a + i b;
  b_k = d_n c_k = x_k n+ + y_k n- + z_k e3 (k >= 1),  b_0 = (B0/2) n+ + (conj B0/2) n- + b3 e3.
(a) Harmonics 1..K+1 of X_n . X_tau vanish  <=>  y_{m-1} = x_{m+1} (m = 1..K+1; y_0 := conj(B0)/2, x_j = 0, j > K).
    Nullity of c_K (Lemma KK) at second order: b_K . b_K = 0, i.e. z_K = 0.
On U1 = {gamma_s != 0} we run the induction of result.md (Theorem K-circle), each step checked exactly:
  level k = K, ..., 2:  volume harmonic k  = const * gamma_s * x_k              -> x_k = 0, so b_k = 0 on U1;
                        k >= 3: tangential order-n harmonic k (direction s) = const * gamma_s * z_{k-1}
                                                                              -> z_{k-1} = 0;
  final: tangential order-n harmonic 1 = i (l z_1 - gamma_s b3); volume harmonic 1 = H1, mean = mu R, and
         l * H1 + a R * (l z_1 - gamma_s b3) = gamma_s * (mu R)   identically            -> gamma_s mu = 0.
The order-n tangential equation uses d_s b_j with: d_s b_j = 0 for b_j = 0 on U1, and the s-derivatives of the
identities c_1 . b_{k-1} = 0 (level k) and b_0 . c_1 = 0 (final step), which hold on U1.
Exit status 0 iff every step checks; 3 if the run ends without its answer.
"""
import sys
import sympy as sp

K = int(sys.argv[1]) if len(sys.argv) > 1 else 4
t = sp.symbols("t")
I = sp.I
R, l, b3, a, bb = sp.symbols("R l b3 a b", real=True)
NP, NM, E3 = sp.Matrix([1, -I, 0]), sp.Matrix([1, I, 0]), sp.Matrix([0, 0, 1])
ga, gab, B0, B0b = sp.symbols("gamma_s gamma_sb B0 B0b")
X = {k: sp.symbols(f"x{k} x{k}b") for k in range(1, K + 1)}
Y = {k: sp.symbols(f"y{k} y{k}b") for k in range(1, K + 1)}
Z = {k: sp.symbols(f"z{k} z{k}b") for k in range(1, K + 1)}
al, alb = a + I * bb, a - I * bb
ok = True


def check(name, cond):
    global ok
    print(("PASS  " if cond else "FAIL  ") + name, flush=True)
    ok = ok and bool(cond)


def dot(u, v):
    return sp.expand((u.T * v)[0])


def lc(e, k, shift=None):
    shift = shift if shift is not None else 3 * K + 6
    return sp.expand(sp.Poly(sp.expand(e * t**shift), t).coeff_monomial(t ** (shift + k)))


# substitutions: (a) relations and nullity
sub = {}
for m in range(1, K + 2):
    xm1 = (X[m + 1] if m + 1 <= K else (0, 0))
    if m - 1 == 0:
        continue  # y_0 = conj(B0)/2 = x_2: handled below
    if m - 1 <= K:
        sub[Y[m - 1][0]] = xm1[0]
        sub[Y[m - 1][1]] = xm1[1]
x2 = X[2] if K >= 2 else (0, 0)
sub[Z[K][0]] = 0
sub[Z[K][1]] = 0


def vecs(sub):
    b = {0: (B0 / 2 * NP + B0b / 2 * NM + b3 * E3)}
    for k in range(1, K + 1):
        x, xb = X[k]
        y, yb = Y[k]
        zz, zzb = Z[k]
        b[k] = (x * NP + y * NM + zz * E3).subs(sub)
        b[-k] = (xb * NM + yb * NP + zzb * E3).subs(sub)
    return b


# B0 relation y_0 = x_2: conj(B0)/2 = x2  -> substitute x2 = conj(B0)/2, x2b = B0/2
if K >= 2:
    sub[X[2][0]] = B0b / 2
    sub[X[2][1]] = B0 / 2
    # y-relations that referred to x2 must be updated
    for key, val in list(sub.items()):
        sub[key] = sp.sympify(val).subs({X[2][0]: B0b / 2, X[2][1]: B0 / 2})

c1, c1b = R / 2 * NP, R / 2 * NM
Xtau = I * c1 * t - I * c1b / t
dsc1, dsc1b = al * c1 + ga * E3, alb * c1b + gab * E3
Xs0 = l * E3 + dsc1 * t + dsc1b / t
b = vecs(sub)
Xn = sum((b[k] * t**k for k in b), sp.zeros(3, 1))
check(f"K = {K}: harmonics 1..{K + 1} of X_n . X_tau vanish under the (a) relations",
      all(lc(dot(Xn, Xtau), m) == 0 for m in list(range(1, K + 2)) + list(range(-K - 1, 0))))
check(f"K = {K}: b_K . b_K = 0 under z_K = 0", sp.expand(dot(b[K], b[K])) == 0)
check(f"K = {K}: X_s solves (1) and (2) of K3", all(lc(dot(Xs0, Xtau), m) == 0 for m in (1, 2, -1, -2))
      and all(lc(dot(I * t * Xs0.diff(t), Xtau), m) == 0 for m in (1, 2, -1, -2)))
beta_s = bb
zero_sub = {}  # quantities shown to vanish on U1


def volume_harm(k):
    bv = vecs({**sub, **zero_sub})
    Xn_ = sum((bv[j] * t**j for j in bv), sp.zeros(3, 1)).subs(zero_sub)
    J = sp.expand(sp.Matrix.hstack(Xs0, Xn_, Xtau).det() / R)
    return sp.factor(lc(J, k).subs(zero_sub))


def tangential_harm(m, dsb_free, extra_cons):
    """order-n tangential equation, harmonic m; dsb_free: dict j -> (vector, conj vector) of unknown d_s b_j"""
    bv = vecs({**sub, **zero_sub})
    Xt1 = sum((I * j * bv[j] * t**j for j in bv), sp.zeros(3, 1))
    Xs1 = sp.zeros(3, 1)
    for j, (v, vb) in dsb_free.items():
        Xs1 += v * t**j + (vb * t ** (-j) if j != 0 else 0)
    e = sp.expand(dot(Xs0, Xt1) + dot(Xs1, Xtau) - beta_s * 2 * dot(Xtau, Xt1))
    h = lc(e, m)
    if extra_cons:
        unknowns = list(extra_cons.keys())
        sol = sp.solve(list(extra_cons.values()), unknowns, dict=True)
        assert len(sol) == 1, sol
        h = h.subs(sol[0])
    return sp.factor(sp.expand(h.subs(zero_sub)))


def free_vec(name):
    p, q, r = sp.symbols(f"{name}p {name}q {name}r")
    pb, qb, rb = sp.symbols(f"{name}pb {name}qb {name}rb")
    return p * NP + q * NM + r * E3, pb * NM + qb * NP + rb * E3, (p, q, r, pb, qb, rb)


for k in range(K, 1, -1):
    hv = volume_harm(k)
    xk, xkb = (X[k] if k >= 3 else (B0b / 2, B0 / 2))
    ratio = sp.simplify(hv / (ga * xk)) if xk != 0 else None
    check(f"level {k}: volume harmonic {k} = {ratio} * gamma_s * x_{k}" + (" (x_2 = conj(B0)/2)" if k == 2 else ""),
          ratio is not None and ratio != 0 and ratio.free_symbols <= {R})
    if k >= 3:
        zero_sub[X[k][0]] = 0
        zero_sub[X[k][1]] = 0
    else:
        zero_sub[B0] = 0
        zero_sub[B0b] = 0
    if k >= 3:
        # d_s b_j = 0 for j >= k (b_j = 0 on U1); d_s b_{k-1} free with d_s(c_1 . b_{k-1}) = 0
        v, vb, syms = free_vec(f"db{k - 1}_")
        bv = vecs({**sub, **zero_sub})
        bkm1, bkm1b = bv[k - 1].subs(zero_sub), bv[-(k - 1)].subs(zero_sub)
        cons = {syms[1]: dot(v, c1) + dot(bkm1, dsc1)}          # q-component fixed by the identity
        cons_b = {syms[4]: dot(vb, c1b) + dot(bkm1b, dsc1b)}
        dsb = {k - 1: (v, vb)}
        # other d_s b_j (j < k - 1) cannot enter harmonic k: they multiply c_{+-1} into harmonics j +- 1 < k
        hk = tangential_harm(k, dsb, {**cons, **cons_b})
        zk = Z[k - 1][0]
        r2 = sp.simplify(hk / (ga * zk))
        check(f"level {k}: tangential order-n harmonic {k} = {r2} * gamma_s * z_{k - 1}",
              r2 != 0 and r2.free_symbols <= {R})
        zero_sub[Z[k - 1][0]] = 0
        zero_sub[Z[k - 1][1]] = 0

# final step: b_j = 0 for j >= 2 on U1, B0 = 0
v0 = sp.Matrix(sp.symbols("db0_1 db0_2 db0_3"))   # d_s b_0, real
v1, v1b, s1 = free_vec("db1_")
bv = vecs({**sub, **zero_sub})
b0v = bv[0].subs(zero_sub)
Xt1 = sum((I * j * bv[j].subs(zero_sub) * t**j for j in bv), sp.zeros(3, 1))
Xs1 = v0 + v1 * t + v1b / t
e = sp.expand(dot(Xs0, Xt1) + dot(Xs1, Xtau) - beta_s * 2 * dot(Xtau, Xt1))
h1 = sp.expand(lc(e, 1).subs(zero_sub))
# reduce with d_s(b_0 . c_1) = 0: replace dot(v0, c1) by -dot(b0, dsc1)
h1r = sp.expand(h1.subs(v0[0], sp.solve(sp.expand(dot(v0, c1) + dot(b0v, dsc1)), v0[0])[0]))
T1 = l * Z[1][0] - ga * b3
check(f"final: tangential order-n harmonic 1 = i (l z_1 - gamma_s b3)  [got {sp.factor(h1r)}]",
      sp.simplify(h1r - I * T1) == 0)
H1 = volume_harm(1)
M0 = volume_harm(0)
check(f"final: l * (volume harmonic 1) + a R (l z_1 - gamma_s b3) = gamma_s * (volume mean)  [H1 = {H1}, mean = {M0}]",
      sp.expand(l * H1 + a * R * T1 - ga * M0) == 0)
print(f"K = {K}: on U1 = {{gamma_s != 0}} the equations force gamma_s * mu = 0" if ok else "SOME CHECK FAILED")
print("ALL OK" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
