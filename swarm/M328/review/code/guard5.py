"""M328. Close a guard: the full Weil system of 21 (all parts of R,Q,C,M,N through order N, n symbolic) at
g = g0, a root of the guard q(g) mod p with g0 = T0^2, T0 in F_p.  Exact linear elimination with unit pivots
(nonzero constants or monomials in n,h), then msolve on the residual with n*h - 1 (expect [1]).

usage: guard5.py N 'q(g) as python expr in g' p1,p2,..."""
import sys, os, time
sys.path.insert(0, "swarm/M328/review/code"); sys.path.insert(0, ".")
from weil import load
from flint import nmod_mpoly_ctx, nmod_poly, fmpz
from qslib import msolve

N = int(sys.argv[1]); qs = sys.argv[2]; primes = [int(x) for x in sys.argv[3].split(",")]
R, E = load(f"scratch/M328R_weil_N{N}_QCMN_+.pkl")
names = list(R.names())
labs = [l for m in range(N + 1) for s in "RQCMN" for part in "ri" for l in [f"{s}{m}{part}"] if l in E]


def qcoeffs(p):
    # q as a polynomial in g with integer coefficients, mod p
    from fractions import Fraction
    import sympy
    g = sympy.symbols("g")
    poly = sympy.Poly(sympy.sympify(qs), g)
    cs = [Fraction(int(c.p), int(c.q)) if hasattr(c, "p") else Fraction(c) for c in reversed(poly.all_coeffs())]
    return [(c.numerator * pow(c.denominator, -1, p)) % p for c in cs]


def sqrt_mod(a, p):
    a %= p
    if a == 0:
        return 0
    if pow(a, (p - 1) // 2, p) != 1:
        return None
    for x in range(1, p):
        if x * x % p == a:
            return x


def test(p, T0):
    pv = [v for v in names if v != "T"]
    Rp = nmod_mpoly_ctx.get(pv, modulus=p)
    Gp = dict(zip(pv, Rp.gens()))
    nh = Gp["n"] * Gp["h"] - 1
    ti = names.index("T")
    eqs = []
    for l in labs:
        dd = {}
        for m, c in E[l].to_dict().items():
            co = int(c.p) * pow(int(c.q), -1, p) * pow(T0, m[ti], p) % p
            key = tuple(e for i, e in enumerate(m) if i != ti)
            dd[key] = (dd.get(key, 0) + co) % p
        f = Rp.from_dict({k: v for k, v in dd.items() if v}) % nh
        if f:
            eqs.append((l, f))
    bidx = [pv.index("n"), pv.index("h")]

    def unit(c):
        return len(c) == 1 and all(d == 0 for i, d in enumerate(c.degrees()) if i not in bidx)

    def inv(c):
        (mono, co), = c.to_dict().items()
        out = Rp.constant(pow(int(co), -1, p))
        out *= Gp["h"] ** mono[bidx[0]] * Gp["n"] ** mono[bidx[1]]
        return out

    pending = list(eqs); residual = []
    order = [v for v in pv if v not in ("n", "h")]
    order = sorted(order, key=lambda v: (0 if v[0] in "XUV" else 1, -int(v[1]) if v[0] in "XUV" else 0))
    while pending:
        lab, f = pending.pop(0)
        if not f:
            continue
        done = False
        for v in (order if lab[0] in "RQC" else order[::-1]):
            i = pv.index(v)
            if f.degrees()[i] != 1:
                continue
            c = f.derivative(v)
            if not unit(c):
                continue
            val = (-(f - c * Gp[v]) * inv(c)) % nh
            sub = [val if w == v else Gp[w] for w in pv]
            pending = [(l2, q.compose(*sub) % nh) for l2, q in pending]
            residual = [(l2, q.compose(*sub) % nh) for l2, q in residual]
            done = True
            break
        if not done:
            residual.append((lab, f))
    residual = [(l, q) for l, q in residual if q]
    used = sorted({v for _, q in residual for v, d in zip(pv, q.degrees()) if d}, key=pv.index)
    if not residual:
        return "consistent (no residual)", []
    if "n" in used or "h" in used:
        polys = [q for _, q in residual] + [nh]
        used = sorted(set(used) | {"n", "h"}, key=pv.index)
    else:
        polys = [q for _, q in residual]
    Rv = nmod_mpoly_ctx.get(used, modulus=p)
    conv = [Rv.from_dict({tuple(m[pv.index(v)] for v in used): c for m, c in q.to_dict().items()}) for q in polys]
    path = f"scratch/M328R_guard_N{N}_{p}_{T0}.ms"
    msolve.write_input(path, conv, p, used)
    run = msolve.run_msolve(path, timeout=float(os.environ.get("MS_TIMEOUT", "300")), mode="g2", linalg=44,
                            cores="12-13", max_rss_gb=2.5, executable="/usr/bin/msolve", require_pass=False)
    b = list(getattr(run.answer, "basis", None) or ())
    unitb = len(b) == 1 and str(b[0]).strip() in ("1", "-1")
    return ("UNIT" if unitb else "NOT UNIT: " + run.summary()[:150]), [l for l, _ in residual], used


done_primes = 0
for p in primes:
    if done_primes >= int(os.environ.get("STOPAFTER", "2")):
        break
    q = nmod_poly(qcoeffs(p), p)
    roots = [(-int(r.coeffs()[0]) * pow(int(r.coeffs()[1]), -1, p)) % p for r, e in q.factor()[1] if r.degree() == 1]
    if not roots:
        print(f"p={p}: {qs} has no root in F_p"); continue
    tested = False
    for g0 in roots:
        T0 = sqrt_mod(g0, p)
        if T0 is None:
            print(f"p={p}: root g0={g0} is not a square; skipped"); continue
        tested = True
        for TT in (T0, p - T0):
            t0 = time.time()
            res = test(p, TT)
            print(f"p={p} g0={g0} T0={TT} order {N}: {res[0]}  residual {len(res[1])} eqs in {len(res[2]) if len(res)>2 else 0} vars  %.1fs" % (time.time() - t0), flush=True)
    done_primes += tested
