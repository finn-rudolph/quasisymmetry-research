"""M153: the last closing of M152's alt-2 certificate (branch W0 != 0, q != 0) as a guarded modular certificate.

M152 (`swarm/M152/cert/curve_ii_alt2.json`, gen/curve_ii.py) ends the branch with
  B_k = RV_k / (W0^m q^j)  (k = 3P, 34, 45; q = 160U^2 - 1262U + 2491),
  R1 = Res_U(B_3P, B_34), R2 = Res_U(B_3P, B_45)  (exact over Z, then W0-powers stripped),
  gcd(R1, R2) = 1.
The brief (brief/gcd_modp.txt) measured that a Bezout identity over Q for the last step would take ~0.6 GB.

Here: the same conclusion from data mod p only, with *formal* guards that need no integer resultant:
  * D_i := max over permutations of the sum of the W0-degrees of the Sylvester entries (an upper bound for deg R_i),
    L_i := min over permutations of the sum of the W0-orders (a lower bound for ord_{W0} R_i, so W0^{L_i} | R_i over Z).
  * Res commutes with reduction mod p when the Sylvester matrix is taken at the formal U-degrees (det commutes with
    ring maps), so Rbar_i = Res_U(Bbar_a, Bbar_b) is computed mod p directly from the B's.
  * Sbar_i := Rbar_i / W0^{L_i}. If the binary forms of Sbar_1, Sbar_2 at the formal degrees D_i - L_i are coprime
    over F_p (affine gcd 1, and not both drop degree, and not both vanish at W0 = 0), then S_1, S_2 have no common
    root in P^1 over Qbar (a primitive common factor over Z would reduce to a nonconstant common factor), so R1, R2
    have no common root with W0 != 0. No integer of R1, R2 or Res(R1, R2) is ever formed.
Run: SW_CORES=8-11 swarm/sw run M153 swarm/M153/modchain.py scratch/M152/nz_resV.pkl [--exact]
Input: M152's intermediate RV_k (scratch, regenerable by M152's generator; read only).
"""
import pickle, re, sys, time
import flint
from scipy.optimize import linear_sum_assignment
import numpy as np

T0 = time.time()
src = sys.argv[1]
exact = "--exact" in sys.argv
d = pickle.load(open(src, "rb"))
qctx = flint.fmpq_mpoly_ctx.get(("U", "W0"), ordering="lex")
zctx = flint.fmpz_mpoly_ctx.get(("U", "W0"), ordering="lex")
TERM = re.compile(r"([+-]?)\s*(\d+(?:/\d+)?)?\*?((?:[UW0]+(?:\^\d+)?\*?)*)")


def parse(s):
    s = s.replace(" ", "").replace("**", "^")
    out = {}
    for tm in re.findall(r"[+-]?[^+-]+", s):
        m = re.fullmatch(r"([+-]?)(\d+(?:/\d+)?)?\*?(.*)", tm)
        c = flint.fmpq(m.group(2)) if m.group(2) else flint.fmpq(1)
        if m.group(1) == "-":
            c = -c
        e = [0, 0]
        if m.group(3):
            for f in m.group(3).split("*"):
                v, _, k = f.partition("^")
                e[{"U": 0, "W0": 1}[v]] += int(k) if k else 1
        out[tuple(e)] = out.get(tuple(e), flint.fmpq(0)) + c
    return qctx.from_dict(out)


def to_z(f):
    """primitive integer multiple of a rational polynomial (same zero set)"""
    import math
    dd = f.to_dict()
    den = 1
    for c in dd.values():
        den = den * int(c.q) // math.gcd(den, int(c.q))
    zi = {e: int(c.p) * (den // int(c.q)) for e, c in dd.items()}
    g = 0
    for v in zi.values():
        g = math.gcd(g, v)
    return zctx.from_dict({e: v // g for e, v in zi.items()})


U, W0 = qctx.gens()
q = 160 * U ** 2 - 1262 * U + 2491
B = {}
for k in ("3P", "34", "45"):
    f = parse(d[k])
    m = min(e[1] for e in f.to_dict())
    f = qctx.from_dict({(e[0], e[1] - m): c for e, c in f.to_dict().items()})
    j = 0
    while True:
        a, r = divmod(f, q)
        if r != 0:
            break
        f, j = a, j + 1
    B[k] = to_z(f)
    bits = max(abs(int(c)).bit_length() for c in B[k].to_dict().values())
    tot = sum(abs(int(c)).bit_length() for c in B[k].to_dict().values())
    print(f"B_{k} = RV_{k}/(W0^{m} q^{j}): {len(B[k])} terms, degrees (U, W0) = {B[k].degrees()}, "
          f"max coefficient {bits} bits, total {tot // 8 // 1024} KB", flush=True)


def coeffs_in_U(f):
    """list over U-degree i of dict W0-exponent -> int"""
    n = f.degrees()[0]
    out = [dict() for _ in range(n + 1)]
    for (i, w), c in f.to_dict().items():
        out[i][w] = int(c)
    return out


def sylvester_bounds(f, g):
    """formal bounds from the Sylvester matrix in U: D = max-weight assignment of entry W0-degrees,
    L = min-weight assignment of entry W0-orders; also the naive row-max bound."""
    a, b = coeffs_in_U(f), coeffs_in_U(g)
    m, n = len(a) - 1, len(b) - 1
    N = m + n
    NEG = -10 ** 9
    deg = np.full((N, N), NEG, dtype=np.int64)
    ordm = np.full((N, N), 10 ** 9, dtype=np.int64)
    for r in range(n):          # n rows of f's coefficients
        for i in range(m + 1):
            cdict = a[m - i]
            if cdict:
                deg[r, r + i] = max(cdict)
                ordm[r, r + i] = min(cdict)
    for r in range(m):          # m rows of g's coefficients
        for i in range(n + 1):
            cdict = b[n - i]
            if cdict:
                deg[n + r, r + i] = max(cdict)
                ordm[n + r, r + i] = min(cdict)
    ri, ci = linear_sum_assignment(deg, maximize=True)
    D = int(deg[ri, ci].sum())
    ri2, ci2 = linear_sum_assignment(ordm)
    L = int(ordm[ri2, ci2].sum())
    naive = int(sum(max(v for v in row if v > NEG) for row in deg))
    return D, L, naive, N


pairs = [("3P", "34"), ("3P", "45")]
bounds = {}
for a, b in pairs:
    D, L, naive, N = sylvester_bounds(B[a], B[b])
    bounds[(a, b)] = (D, L)
    print(f"Res_U(B_{a}, B_{b}): Sylvester order {N}; formal W0-degree bound D = {D} (row-max bound {naive}); "
          f"formal W0-order bound L = {L}; so S := R / W0^L has formal degree {D - L}", flush=True)

for p in (65521, 4294967291):
    t0 = time.time()
    pctx = flint.nmod_mpoly_ctx.get(("U", "W0"), ordering="lex", modulus=p)
    Bp = {k: pctx.from_dict({e: int(c) % p for e, c in f.to_dict().items()}) for k, f in B.items()}
    t1 = time.time()
    S = []
    ok = True
    for a, b in pairs:
        if Bp[a].degrees()[0] != B[a].degrees()[0] or Bp[b].degrees()[0] != B[b].degrees()[0]:
            print(f"  p={p}: a U-degree drops mod p (harmless: the formal Sylvester matrix is used)")
        r = Bp[a].resultant(Bp[b], "U")
        dd = {e[1]: int(c) for e, c in r.to_dict().items()}
        D, L = bounds[(a, b)]
        lo, hi = min(dd), max(dd)
        sp = flint.nmod_poly([dd.get(i, 0) for i in range(L, hi + 1)], p)  # R / W0^L
        att_deg = hi == D
        att_ord = lo == L
        print(f"  p={p}: Rbar_{a}{b}: degree {hi} (bound {D}: {'attained' if att_deg else 'NOT attained'}), "
              f"order at W0=0 {lo} (bound {L}: {'attained' if att_ord else 'NOT attained'})", flush=True)
        S.append((sp, D - L, att_deg, att_ord))
    g = S[0][0].gcd(S[1][0])
    cond_inf = S[0][2] or S[1][2]
    cond_zero = S[0][3] or S[1][3]
    verdict = g.degree() == 0 and cond_inf and cond_zero
    print(f"  p={p}: gcd(Sbar1, Sbar2) degree {g.degree()}; one degree bound attained: {cond_inf}; one order bound "
          f"attained: {cond_zero}; reduce {t1 - t0:.2f} s, resultants+gcd {time.time() - t1:.2f} s; "
          f"MODULAR CERTIFICATE {'VALID' if verdict else 'FAILS'}", flush=True)

if exact:
    for a, b in pairs:
        t0 = time.time()
        r = B[a].resultant(B[b], "U")
        dd = r.to_dict()
        ws = [e[1] for e in dd]
        bits = max(abs(int(c)).bit_length() for c in dd.values())
        print(f"exact Res_U(B_{a}, B_{b}) over Z: degree {max(ws)}, order at 0 {min(ws)}, max coefficient {bits} "
              f"bits, {time.time() - t0:.1f} s", flush=True)
print(f"DONE {time.time() - T0:.1f} s")

# --- cost of the two sound alternatives (run with --eval) -------------------------------------------------------
# (A) stored integer eliminants R_i, verified by evaluating the formal Sylvester determinant at D_i + 1 integer points
#     (a polynomial of degree <= D is determined by D + 1 values); (B) CRT: R_i mod enough primes to exceed twice a
#     Hadamard bound on its coefficients (then the extreme coefficients, hence deg and ord, are known exactly).
if "--eval" in sys.argv:
    import math
    for a, b in pairs:
        f, g = coeffs_in_U(B[a]), coeffs_in_U(B[b])
        m, n = len(f) - 1, len(g) - 1
        N = m + n
        D, L = bounds[(a, b)]
        # Hadamard bound on the coefficients of R(W0): |coeff| <= max_{|w|=1} |R(w)| <= prod_rows ||row||_2,
        # each entry bounded by its l1 norm on |w| = 1.
        l1f = [sum(abs(c) for c in cd.values()) for cd in f]
        l1g = [sum(abs(c) for c in cd.values()) for cd in g]
        lg = n * 0.5 * math.log2(sum(x * x for x in l1f)) + m * 0.5 * math.log2(sum(x * x for x in l1g))
        nprimes = math.ceil((lg + 2) / 62)
        t0 = time.time()
        pts = list(range(1, 6))
        for w in pts:
            rows = []
            for r in range(n):
                row = [0] * N
                for i in range(m + 1):
                    row[r + i] = sum(c * w ** e for e, c in f[m - i].items())
                rows.append(row)
            for r in range(m):
                row = [0] * N
                for i in range(n + 1):
                    row[r + i] = sum(c * w ** e for e, c in g[n - i].items())
                rows.append(row)
            flint.fmpz_mat(rows).det()
        per = (time.time() - t0) / len(pts)
        print(f"Res_U(B_{a}, B_{b}): Hadamard bound {lg:.0f} bits -> {nprimes} primes of 62 bits for CRT; "
              f"(A) one integer Sylvester determinant (order {N}) at w = 1..5: {per * 1000:.1f} ms, "
              f"{D + 1} points: {per * (D + 1):.1f} s natively (flint)", flush=True)
    print(f"DONE --eval {time.time() - T0:.1f} s")
