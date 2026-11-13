"""Certificate for the classification of perfectly harmonic functions on R^3
(Laplace chi = 0 and grad chi . grad |grad chi|^2 = 0), i.e. of vacuum fields B = grad chi with B.grad|B| = 0.
Every step is exact (sympy over Q).  The text of the proof is in resonant_vacuum_lemma.md; step numbers match.

Run: swarm/sw run C7 swarm/C7/ph_proof.py      (about 2 minutes)
"""
import sympy as sp

k, b1, b2, p, q, r, s, a, c = sp.symbols("k b1 b2 p q r s a c")
r1, r2, r3 = sp.symbols("r1 r2 r3")
OK = []


def check(name, cond):
    OK.append(bool(cond))
    print(("PASS  " if cond else "FAIL  ") + name, flush=True)


def is_zero(e):
    return sp.cancel(sp.together(e)) == 0


# ---------------------------------------------------------------- step 1: flatness tables from d omega = omega ^ omega
def step1():
    funcs = [k, b1, b2, p, q, r]
    ds = {f: sp.symbols(f"{f}_1 {f}_2 {f}_3") for f in funcs}
    wedge = lambda A, B: [A[1] * B[2] - A[2] * B[1], A[2] * B[0] - A[0] * B[2], A[0] * B[1] - A[1] * B[0]]
    add = lambda *L: [sum(x) for x in zip(*L)]
    w31, w32, w12 = [k, 0, b1], [0, -k, b2], [p, q, r]            # coefficients on (th1, th2, th3)
    neg = lambda A: [-x for x in A]
    th = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    # d th^a = th^c ^ w_c^a ;  w_2^1 = -w12, w_1^3 = -w31, w_2^3 = -w32
    dth = [add(wedge(th[1], neg(w12)), wedge(th[2], w31)), add(wedge(th[0], w12), wedge(th[2], w32)),
           add(wedge(th[0], neg(w31)), wedge(th[1], neg(w32)))]

    def dform(A):
        out = [0, 0, 0]
        for i in range(3):
            if A[i] == 0:
                continue
            grad = [sum(sp.diff(A[i], f) * ds[f][j] for f in funcs) for j in range(3)]
            out = add(out, wedge(grad, th[i]), [A[i] * x for x in dth[i]])
        return out

    E = []
    E += add(dform(w31), neg(wedge(w32, neg(w12))))               # d w_3^1 = w_3^2 ^ w_2^1
    E += add(dform(w32), neg(wedge(w31, w12)))                    # d w_3^2 = w_3^1 ^ w_1^2
    E += add(dform(w12), neg(wedge(neg(w31), w32)))               # d w_1^2 = w_1^3 ^ w_3^2
    E += dform([b1, b2, 0])                                       # d(d ln B) = 0
    table = {ds[k]: (-2 * k * q, 2 * k * p, s),
             ds[b1]: (s + k**2 + b1**2 + b2 * p, 2 * k * r + b1 * b2 + b2 * q, r * b2 - k * b1),
             ds[b2]: (2 * k * r + b1 * b2 - b1 * p, -s + k**2 + b2**2 - b1 * q, k * b2 - r * b1),
             ds[p]: (a, c + p**2 + q**2 - k**2, r1 - p * k + q * r - r * b1 + k * b2),
             ds[q]: (c, -a, r2 - p * r + q * k - r * b2 + k * b1),
             ds[r]: (r1, r2, r3)}
    sub = {}
    for syms, vals in table.items():
        sub.update(dict(zip(syms, vals)))
    resid = [sp.expand(e.subs(sub)) for e in E]
    # the table leaves s = e3(k), a = e1(p) (= -e2(q)), c = e1(q), r1, r2, r3 free; with it all 12 equations hold
    # except the single relation p_1 + q_2 = 0, which is the [e1,e2]-commutator on k (checked in step 2)
    check("1. flatness (12 component equations) holds identically with the derivative table", all(x == 0 for x in resid))
    # and the table is forced: the 12 equations are solvable for exactly these derivatives
    unknown = [ds[k][0], ds[k][1], *ds[b1], *ds[b2], ds[p][2], ds[q][2]]
    sol = sp.solve(E, unknown, dict=True)
    good = len(sol) == 1 and all(is_zero(sol[0][u] - sub[u].subs({s: ds[k][2], a: ds[p][0], c: ds[q][0], r1: ds[r][0],
                                                                 r2: ds[r][1], r3: ds[r][2]})) for u in unknown if u in sol[0])
    gauss = [e for e in (sp.expand(x.subs(sol[0])) for x in E) if e != 0]
    check("1'. the 12 equations determine e_a(b1), e_a(b2), e1(k), e2(k), e3(p), e3(q) as in the table "
          f"(+ Gauss equation, {len(gauss)} residual eq.)", good and len(gauss) == 1)


# ---------------------------------------------------------------- generic machinery for steps 2-7
class Sys:
    """derivative table on the variables Z, with p, q (and possibly r) given as functions of Z."""

    def __init__(self, Z, D, pz, qz, rz):
        self.Z, self.D, self.p, self.q, self.r = Z, D, pz, qz, rz

    def d(self, e, i):
        return sum(sp.diff(e, z) * self.D[z][i] for z in self.Z)

    def comm(self, f1, f2, f3):
        p_, q_, r_ = self.p, self.q, self.r
        d = self.d
        return [d(f3, 1) - d(f2, 2) - (r_ * f1 - k * f2 + b2 * f3),
                d(f1, 2) - d(f3, 0) - (-k * f1 + r_ * f2 - b1 * f3),
                d(f2, 0) - d(f1, 1) - (-p_ * f1 - q_ * f2)]


def rtable(p_, q_, r_):
    R1 = -(-3*b1**2*b2 + 4*b1**2*p_ - 8*b1*b2*q_ - 24*b1*k*r_ + 3*b2**3 - 4*b2**2*p_ + 20*b2*k**2 - 32*k**2*p_)/(16*k)
    R2 = -(3*b1**3 + 4*b1**2*q_ - 3*b1*b2**2 + 8*b1*b2*p_ + 20*b1*k**2 - 4*b2**2*q_ - 24*b2*k*r_ + 32*k**2*q_)/(16*k)
    R3 = -(b1**2*r_ + 2*b1*k*p_ - b2**2*r_ + 2*b2*k*q_)/(2*k)
    return R1, R2, R3


def tables(p_, q_, r_):
    s_ = (b1**2 - b2**2) / 4
    return {k: [-2 * k * q_, 2 * k * p_, s_],
            b1: [s_ + k**2 + b1**2 + b2 * p_, 2 * k * r_ + b1 * b2 + b2 * q_, r_ * b2 - k * b1],
            b2: [2 * k * r_ + b1 * b2 - b1 * p_, -s_ + k**2 + b2**2 - b1 * q_, k * b2 - r_ * b1]}


def numer(e):
    return sp.numer(sp.cancel(sp.together(e)))


def real_positive_definite(f, gens):
    """crude certificate: all monomials have even exponents and positive coefficients, constant term or not."""
    P = sp.Poly(f, *gens)
    return all(co > 0 and all(e % 2 == 0 for e in mon) for mon, co in P.terms())


N_ = b1**2 + b2**2
X_ = b1**2 - b2**2
Y_ = 2 * b1 * b2


def step2():
    """stage A: commutators on k, b1, b2 with unknown p, q, r, s (as in ph_frame.py)."""
    D = {k: [-2 * k * q, 2 * k * p, s],
         b1: [s + k**2 + b1**2 + b2 * p, 2 * k * r + b1 * b2 + b2 * q, r * b2 - k * b1],
         b2: [2 * k * r + b1 * b2 - b1 * p, -s + k**2 + b2**2 - b1 * q, k * b2 - r * b1],
         p: [a, c + p**2 + q**2 - k**2, r1 - p * k + q * r - r * b1 + k * b2],
         q: [c, -a, r2 - p * r + q * k - r * b2 + k * b1],
         r: [r1, r2, r3], s: list(sp.symbols("s1 s2 s3"))}
    S = Sys((k, b1, b2, p, q, r, s), D, p, q, r)
    eqs = [sp.expand(e) for f in (k, b1, b2) for e in S.comm(*D[f])]
    check("2a. [e1,e2] k = ... holds identically (uses e2(q) = -e1(p))", eqs[2] == 0)
    check("2b. (C2): commutators on b1, b2 give 8 k s = 2 k (b1^2 - b2^2)",
          sp.expand(eqs[4] - eqs[6] - 2 * k * (-b1**2 + b2**2 + 4 * s)) == 0)
    sC2 = X_ / 4
    D[k][2] = sC2
    for f in (b1, b2):
        D[f] = [e.subs(s, sC2) for e in D[f]]
    del D[s]
    S = Sys((k, b1, b2, p, q, r), D, p, q, r)
    eqs = [sp.expand(e) for f in (k, b1, b2) for e in S.comm(*D[f])]
    sol = sp.solve([eqs[0], eqs[1], eqs[3]], [r1, r2, r3], dict=True)[0]
    R1, R2, R3 = rtable(p, q, r)
    check("2c. e_a(r) = (r1, r2, r3) as in rtable()", all(is_zero(sol[x] - y) for x, y in zip((r1, r2, r3), (R1, R2, R3))))
    left = {sp.factor(numer(e.subs(sol))) for e in eqs} - {0}
    C3 = -k * N_ + r * Y_ - 4 * k * (b1 * q - b2 * p) + 4 * k**3 - 8 * k * r**2
    check("2d. the only remaining condition is (C3)", all(is_zero(e / C3 - sp.cancel(e / C3)) and sp.cancel(e / C3).is_number for e in left))
    # e3-derivative of C3 with the now complete e3-table
    D[r] = [R1, R2, R3]
    D[p] = [a, D[p][1], D[p][2].subs(r1, R1)]
    D[q] = [c, -a, D[q][2].subs(r2, R2)]
    S = Sys((k, b1, b2, p, q, r), D, p, q, r)
    C4 = numer(S.d(C3, 2))
    return C3, C4


def step3(C3, C4):
    """P + i Q = conj(beta)(p + i q): Q from C3, P from C4."""
    P, Q = sp.symbols("P Q")
    sub = {p: (b1 * P - b2 * Q) / N_, q: (b2 * P + b1 * Q) / N_}
    Qs = sp.solve(sp.together(C3.subs(sub)), Q)[0]
    c4 = sp.expand(numer(C4.subs(sub).subs(Q, Qs)))
    coef, rest = sp.factor(c4.coeff(P, 1)), sp.factor(c4.coeff(P, 0))
    coefP = N_ * r + b1 * b2 * k
    check("3a. C3 is linear in Q;  C4 = (const k^n) * coefP * P + rest, coefP = N r + b1 b2 k",
          sp.degree(c4, P) == 1 and is_zero(coef / coefP - sp.cancel(coef / coefP)) and
          sp.cancel(coef / coefP).free_symbols <= {k})
    Ps = sp.cancel(-rest / coef)
    check("3b. rest (hence P) has the factor X = b1^2 - b2^2", is_zero(rest - X_ * sp.cancel(rest / X_))
          and sp.denom(sp.cancel(rest / X_)) == 1)
    return Qs, Ps, sub, rest, coefP


def conditions(S, with_r):
    """all compatibility conditions for a system in which p, q (and r if not with_r) are functions of Z."""
    p_, q_, r_ = S.p, S.q, S.r
    R1, R2, R3 = rtable(p_, q_, r_)
    cs = {"E_p3": S.d(p_, 2) - (R1 - p_ * k + q_ * r_ - r_ * b1 + k * b2),
          "E_q3": S.d(q_, 2) - (R2 - p_ * r_ + q_ * k - r_ * b2 + k * b1),
          "E_div": S.d(p_, 0) + S.d(q_, 1),
          "E_gauss": S.d(p_, 1) - S.d(q_, 0) - (p_**2 + q_**2 - k**2)}
    for f in S.Z:
        for j, e in enumerate(S.comm(*S.D[f])):
            cs[f"comm_{f}_{j}"] = e
    if not with_r:
        for j, Rj in enumerate((R1, R2, R3)):
            cs[f"E_r{j + 1}"] = S.d(r_, j) - Rj
    return {nm: numer(e) for nm, e in cs.items()}


def factors(e, gens):
    return [f for f, m in sp.factor_list(e, *gens)[1]]


def finite_common_zeros(polys, gens, harmless):
    """True if the polynomials in two variables have only finitely many common real zeros outside the zero sets of
    the 'harmless' factors (X, b1^2+b2^2, positive definite factors): after removing those factors from each
    polynomial, the gcd of what remains must be 1 and none may vanish identically."""
    rem = []
    for e in polys:
        if e == 0:
            continue
        fs = [f for f in factors(e, gens) if not any(sp.cancel(f / h).is_number for h in harmless)
              and not real_positive_definite(f, gens)]
        rem.append(sp.Mul(*fs) if fs else sp.Integer(1))
    g = 0
    for e in rem:
        g = sp.gcd(g, e)
    return sp.Poly(g, *gens).total_degree() == 0, rem


if __name__ == "__main__":
    step1()
    C3, C4 = step2()
    Qs, Ps, sub, rest, coefP = step3(C3, C4)
    pz = sp.cancel(sub[p].subs({sp.Symbol("P"): Ps, sp.Symbol("Q"): Qs}))
    qz = sp.cancel(sub[q].subs({sp.Symbol("P"): Ps, sp.Symbol("Q"): Qs}))

    # ------------------------------------------------------------ step 4: generic branch coefP != 0
    Z = (k, b1, b2, r)
    D = tables(pz, qz, r)
    D[r] = list(rtable(pz, qz, r))
    S = Sys(Z, D, pz, qz, r)
    cs = conditions(S, True)
    F4 = 32 * k**2 * r**2 - (N_ + 4 * k**2) ** 2 - Y_**2 / 2
    F4 = sp.expand(2 * F4)
    fl_p3, fl_q3 = factors(cs["E_p3"], Z), factors(cs["E_q3"], Z)
    G9 = [f for f in fl_p3 if sp.Poly(f, *Z).total_degree() == 9][0]
    check("4a. E_p3 = b1 F4 G9, E_q3 = b2 F4 G9 (up to constants and powers of k)",
          is_zero(cs["E_p3"] * b2 - cs["E_q3"] * b1) and
          sp.cancel(cs["E_p3"] / (b1 * F4 * G9)).free_symbols <= {k})
    # X == 0 branch (step 5 of the text): helicoid values
    for sg in (1, -1):
        on = {b2: sg * b1, r: sg * k}
        check(f"4b. sigma={sg:+d}: all conditions vanish on W1 = {{b2 = sigma b1, r = sigma k}}, and W1 is invariant",
              all(sp.expand(e.subs(on)) == 0 for e in cs.values()) and
              all(is_zero(S.d(b2 - sg * b1, i).subs(on)) and is_zero(S.d(r - sg * k, i).subs(on)) for i in range(3)))
        check(f"4c. sigma={sg:+d}: on W1  p = sigma k^2/(2 b1), q = -k^2/(2 b1)",
              is_zero(pz.subs(on) - sg * k**2 / (2 * b1)) and is_zero(qz.subs(on) + k**2 / (2 * b1)))
    check("4d. e3(b1 - sigma b2) = (sigma r - k)(b1 + sigma b2)  (so X = 0 forces r = sigma k)",
          all(sp.expand((r * b2 - k * b1) - sg * (k * b2 - r * b1) - (sg * r - k) * (b1 + sg * b2)) == 0 for sg in (1, -1)))
    check("4e. Lemma R: b1 e3(b1/k) + b2 e3(b2/k) = -X (1 + N/(4 k^2))",
          is_zero(b1 * S.d(b1 / k, 2) + b2 * S.d(b2 / k, 2) + X_ * (1 + N_ / (4 * k**2))))
    one = {k: 1}
    harmless = [X_, N_, b1 - b2, b1 + b2]
    # case B: G9 = 0, F4 != 0, X != 0  =>  G11 = 0 (E_gauss) and G13 = 0 (E_div)
    G11 = [f for f in factors(cs["E_gauss"], Z) if sp.Poly(f, *Z).total_degree() == 11][0]
    G13 = [f for f in factors(cs["E_div"], Z) if sp.Poly(f, *Z).total_degree() == 13][0]
    check("4f. E_gauss = F4 G11 and E_div = X G13 (up to constants and powers of k)",
          sp.cancel(cs["E_gauss"] / (F4 * G11)).free_symbols <= {k} and sp.cancel(cs["E_div"] / (X_ * G13)).free_symbols <= {k})
    RB = [sp.resultant(G9.subs(one), g.subs(one), r) for g in (G11, G13)]
    fin, rem = finite_common_zeros(RB, (b1, b2), harmless)
    check("4g. case B: Res_r(G9,G11), Res_r(G9,G13) have finitely many common real zeros off {X N = 0}", fin)
    # case A: F4 = 0, X != 0
    G14 = [f for f in factors(cs["comm_r_2"], Z) if sp.Poly(f, *Z).total_degree() == 14][0]
    RA = [sp.resultant(F4.subs(one), g.subs(one), r) for g in (G13, G14, cs["comm_r_0"], cs["comm_r_1"])]
    g6 = 9 * N_**3 - 60 * N_**2 - 128 * N_ + 1024 - 168 * Y_**2
    cand = []
    for e in RA:
        fs = [f for f in factors(e, (b1, b2)) if not any(sp.cancel(f / h).is_number for h in harmless + [b1, b2])
              and not real_positive_definite(f, (b1, b2))]
        cand.append(fs)
    check("4h. case A: Res_r(F4, G13) vanishes at real points with X N != 0 only on g6 = 0",
          len(cand[0]) == 1 and sp.cancel(cand[0][0] / sp.expand(g6)).is_number)
    g6h = 9 * N_**3 - 60 * N_**2 * k**2 - 128 * N_ * k**4 + 1024 * k**6 - 168 * Y_**2 * k**2
    T = 24 * k * r * Y_ - 3 * N_**2 - 3 * Y_**2 + 4 * k**2 * N_ + 64 * k**4
    check("4i. e3(g6) = 28 k X T", is_zero(S.d(g6h, 2) - 28 * k * X_ * T))
    # T = 0, Y != 0 gives r; then e1(T) must vanish on g6 = 0
    rT = sp.solve(T, r)[0]
    E1 = numer(S.d(T, 0).subs(r, rT)).subs(one)
    E2 = numer(S.d(T, 1).subs(r, rT)).subs(one)
    fin2, _ = finite_common_zeros([sp.expand(g6), E1], (b1, b2), harmless + [b1, b2])
    fin3, _ = finite_common_zeros([sp.expand(g6), E2], (b1, b2), harmless + [b1, b2])
    check("4j. case A: g6 and the numerator of e1(T) (or e2(T)) at T = 0 have finitely many common zeros", fin2 or fin3)
    check("4k. case A, Y = 0: then T = -3N^2 + 4k^2 N + 64 k^4 fixes N/k^2 (finitely many values)",
          sp.expand(T.subs({b2: 0}) - (-3 * b1**4 + 4 * k**2 * b1**2 + 64 * k**4)) == 0)

    # ------------------------------------------------------------ step 6: branch coefP == 0
    Z3 = (k, b1, b2)
    rz = -k * b1 * b2 / N_
    Psym, Qsym = sp.symbols("P Q")
    Qz = sp.cancel(Qs.subs(r, rz))
    # P from e3(coefP) = 0, i.e. e3(r(z)) = r3
    pP = sub[p].subs(Qsym, Qz)
    qP = sub[q].subs(Qsym, Qz)
    D3 = tables(pP, qP, rz)
    S3 = Sys(Z3, D3, pP, qP, rz)
    eqP = numer(S3.d(rz, 2) - rtable(pP, qP, rz)[2])
    Pz = sp.solve(eqP, Psym)
    check("6a. coefP = 0: e3(r) = r3 is linear in P with solution P = 3 X Y (4k^2 + N)/(8 N^2)",
          len(Pz) == 1 and is_zero(Pz[0] - 3 * X_ * Y_ * (4 * k**2 + N_) / (8 * N_**2)))
    p3, q3 = sp.cancel(pP.subs(Psym, Pz[0])), sp.cancel(qP.subs(Psym, Pz[0]))
    D3 = tables(p3, q3, rz)
    S3 = Sys(Z3, D3, p3, q3, rz)
    cs3 = conditions(S3, False)
    cs3["C4"] = numer(C4.subs({p: p3, q: q3, r: rz}))
    polys = [sp.expand(e.subs(one)) for e in cs3.values()]
    fin4, rem4 = finite_common_zeros(polys, (b1, b2), harmless)
    check("6b. coefP = 0: the compatibility conditions have finitely many common real zeros off {X N = 0}", fin4)
    check("6c. coefP = 0 and X = 0 are incompatible (r = -sigma k/2 but X = 0 needs r = sigma k)",
          all(is_zero(rz.subs(b2, sg * b1) + sg * k / 2) for sg in (1, -1)))

    # ------------------------------------------------------------ step 7: the helicoid chi = phi + lam z, exactly
    rho, lam = sp.symbols("rho lambda", positive=True)
    h = 1 + lam**2 * rho**2
    kh, bh = lam / h, -1 / (sp.sqrt(2) * rho * h)
    ph, qh, rh = -lam**2 * rho / (sp.sqrt(2) * h), lam**2 * rho / (sp.sqrt(2) * h), lam / h
    dr = lambda f: sp.diff(f, rho) / sp.sqrt(2)          # e1 f = e2 f = f'(rho)/sqrt2, e3 f = 0 on the helicoid
    val = {k: kh, b1: bh, b2: bh, r: rh}
    ok = True
    for f, fh in ((k, kh), (b1, bh), (b2, bh), (r, rh)):
        for i in range(3):
            ok &= is_zero(D[f][i].subs(val) - (dr(fh) if i < 2 else 0))
    ok &= is_zero(pz.subs(val) - ph) and is_zero(qz.subs(val) - qh)
    check("7. helicoid chi = phi + lambda z (invariants computed by hand from the function): on W1, tables exact", ok)
    print("ALL PASS" if all(OK) else "SOME FAILED")
