"""M120: an explicit cofactor certificate  DEN * T = sum_i NUM_i * m_i * F_{j_i}  over Z for a monomial T in a graded
piece of the weighted-homogeneous stage-15 (ii-a) ideal on a line, found by p-adic lifting and checked exactly.

Ideal: F_1..F_29 = the 29 polynomials of lane/raw29.json at a = 0, homogenised with k = kappa (weights: k, b, g: 1;
r_j, i_j, b_j, t_j1: j), restricted to the line (b, g) = s (B1, B0) (variables k, s and the 19 unknowns), each
multiplied by the least positive integer that clears its denominators.  Options: --zero v1,v2 sets variables to 0
(the ideal I + (v1, v2)); --extra "r2-3*k^2" adds generators (each must be weighted-homogeneous with a z-parity).

Steps (only step 4 is the proof; steps 1-3 may fail but cannot produce a wrong certificate):
  1. columns = the monomials of degree D with the z-parity of T; rows = m * F_j of degree D and that parity.
  2. mod p (FLINT, nmod_mat): pivot columns C from the leading monomials of a Groebner basis mod p (Singular) or, with
     --norank-gb, from a row reduction; R = the first rows of the matrix restricted to C that are independent mod p.
  3. the square system  y A[R, C] = e_T[C]  over Q (FLINT fmpz_mat.solve: Dixon lifting).
  4. EXACT CHECK in Python integers, on all columns:  sum_i NUM_i * row_i == DEN * e_T.
The certificate (DEN, and for each row its multiplier m_i, the index j_i and NUM_i) is written to OUT (text, hex);
`lane/certcheck.py OUT` re-checks it with the standard library only, rebuilding the F_j from raw29.json by its own
code.  If step 4 succeeds: T lies in the ideal over Q, hence on every zero of the 29 polynomials (over C) on the line
with all the non-zero variables of T non-zero ... in particular T = k^a s^c r2 gives r2 = 0 where kappa s != 0.

Usage: swarm/sw run M120 swarm/M120/lane/maccert.py B1:B0 D "k^11*s^5*r2" OUT [--zero t2j1,t3j1] [--extra ..]
       [--prime P] [--threads N] [--lm FILE]
"""
import argparse
import hashlib
import json
import re
import sys
import time
from fractions import Fraction
from math import lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
BITS = 5                       # bits per exponent in a packed monomial (every exponent is <= D < 32)


def weight(name):
    return 1 if name in ("k", "b", "g", "s") else int(name[1])


def is_odd(name):
    return name in ("b", "g", "s") or name[0] in "ibt"


def parse(poly, names):
    """{exponent tuple: Fraction} of a polynomial written with + - * ^ and rational coefficients."""
    idx = {n: i for i, n in enumerate(names)}
    out = {}
    for word in re.findall(r"[+-]?[^+-]+", poly.replace(" ", "")):
        c = Fraction(-1 if word[0] == "-" else 1)
        e = [0] * len(names)
        for tok in word.lstrip("+-").split("*"):
            if tok[0].isdigit():
                c *= Fraction(tok)
            else:
                n, _, pw = tok.partition("^")
                e[idx[n]] += int(pw or 1)
        e = tuple(e)
        out[e] = out.get(e, 0) + c
    return {m: c for m, c in out.items() if c}


def line_generators(which, zero=(), extra=()):
    """names, weights, parities, integer polynomials [{exponent tuple: int}] of the ideal on the line."""
    d = json.loads((HERE / "raw29.json").read_text())
    names0 = d["names"]
    B1, B0 = map(Fraction, which.split(":"))
    unk = [n for n in names0 if n not in ("b", "g")]
    names = [n for n in unk if n != "r2" and n not in zero] + [n for n in ("r2",) if n not in zero] + ["s", "k"]
    w = [weight(n) for n in names]
    pos = {n: i for i, n in enumerate(names)}
    polys = []
    for grp in sorted(d["groups"], key=int):
        for text in d["groups"][grp]:
            f = parse(text, names0)
            top = max(sum(weight(n) * e for n, e in zip(names0, m)) for m in f)
            h = {}
            for m, c in f.items():
                e = [0] * len(names)
                dead = False
                deg = 0
                for n, x in zip(names0, m):
                    deg += weight(n) * x
                    if not x:
                        continue
                    if n == "b":
                        c = c * B1 ** x
                        e[pos["s"]] += x
                    elif n == "g":
                        c = c * B0 ** x
                        e[pos["s"]] += x
                    elif n in zero:
                        dead = True
                    else:
                        e[pos[n]] += x
                if dead or not c:
                    continue
                e[pos["k"]] = top - deg
                e = tuple(e)
                h[e] = h.get(e, 0) + c
            h = {m: c for m, c in h.items() if c}
            if h:
                polys.append(h)
    for text in extra:
        polys.append(parse(text, names))
    odd = [int(is_odd(n)) for n in names]
    out = []
    for h in polys:
        den = lcm(*[c.denominator for c in h.values()])
        g = {m: int(c * den) for m, c in h.items()}
        assert len({sum(a * b for a, b in zip(w, m)) for m in g}) == 1, "a generator is not weighted-homogeneous"
        assert len({sum(a * b for a, b in zip(odd, m)) % 2 for m in g}) == 1, "a generator has no z-parity"
        out.append(g)
    return names, w, odd, out


def pack(m):
    v = 0
    for e in m:
        v = (v << BITS) | e
    return v


def unpack(v, n):
    out = []
    for _ in range(n):
        out.append(v & ((1 << BITS) - 1))
        v >>= BITS
    return tuple(reversed(out))


def monomials(w, odd, D, parity):
    """Packed monomials of weighted degree D and the given parity, in a fixed order."""
    out = []
    n = len(w)

    def rec(i, left, par, val):
        if i == n - 1:
            if left % w[i] == 0:
                e = left // w[i]
                if (par + e * odd[i]) % 2 == parity:
                    out.append((val << BITS) | e)
            return
        e = 0
        while e * w[i] <= left:
            rec(i + 1, left - e * w[i], par + e * odd[i], (val << BITS) | e)
            e += 1
    rec(0, D, 0, 0)
    return out


def rows_of(names, w, odd, gens, D, parity):
    """[(packed multiplier, generator index)] and a function giving a row as {packed monomial: int}."""
    packed = []
    for g in gens:
        m0 = next(iter(g))
        packed.append((sum(a * b for a, b in zip(w, m0)), sum(a * b for a, b in zip(odd, m0)) % 2,
                       [(pack(m), c) for m, c in g.items()]))
    rows = []
    for j, (dg, pg, _) in enumerate(packed):
        if dg <= D:
            for m in monomials(w, odd, D - dg, (parity - pg) % 2):
                rows.append((m, j))

    def row(i):
        m, j = rows[i]
        return [(m + t, c) for t, c in packed[j][2]]       # packed exponents add (no carry: all exponents < 32)
    return rows, row


def leading_monomials(which, names, w, gens, D, prime, timeout, mem):
    """Leading monomials (packed) of a truncated Groebner basis mod p of the ideal (Singular)."""
    sys.path.insert(0, str(HERE.parents[2]))
    from qslib import singular
    txt = []
    for g in gens:
        txt.append("+".join(str(c % prime) + "".join(f"*{n}^{e}" for n, e in zip(names, m) if e) for m, c in g.items()))
    script = [f"ring r = {prime}, ({','.join(names)}), wp({','.join(map(str, w))}); short = 0;",
              "ideal I = " + ",\n".join(txt) + ";", "int i;",
              f"degBound = {D}; ideal G = std(I); degBound = 0;",
              f'for (i = 1; i <= ncols(G); i++) {{ if (deg(G[i]) <= {D}) {{ print("LM " + string(leadmonom(G[i]))); }} }}']
    run = singular.run("\n".join(script), timeout=timeout, max_rss_gb=mem)
    if not run.ok:
        raise RuntimeError("Singular: " + run.reason)
    idx = {n: i for i, n in enumerate(names)}
    lms = []
    for ln in run.output.splitlines():
        if ln.startswith("LM "):
            e = [0] * len(names)
            for t in ln[3:].split("*"):
                n, _, pw = t.partition("^")
                e[idx[n]] = int(pw or 1)
            lms.append(tuple(e))
    return lms


def nonstandard(w, odd, D, parity, lms):
    """Packed monomials of degree D and the given parity divisible by one of the leading monomials."""
    out = []
    n = len(w)

    def rec(i, left, par, val, alive, hit):
        if i == n:
            if left == 0 and par % 2 == parity and (hit or alive):
                out.append(val)
            return
        e = 0
        while e * w[i] <= left:
            if hit:
                rec(i + 1, left - e * w[i], par + e * odd[i], (val << BITS) | e, alive, True)
            else:
                nxt = [l for l in alive if l[i] <= e]
                h = any(not any(l[i + 1:]) for l in nxt)
                rec(i + 1, left - e * w[i], par + e * odd[i], (val << BITS) | e, nxt, h)
            e += 1
    rec(0, D, 0, 0, lms, False)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("which"); ap.add_argument("D", type=int); ap.add_argument("target"); ap.add_argument("out")
    ap.add_argument("--zero", default=""); ap.add_argument("--extra", default="")
    ap.add_argument("--prime", type=int, default=2147483629)
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--lm", default=None, help="file of leading monomials (exponent tuples in this script's variable order)")
    ap.add_argument("--timeout", type=float, default=3300); ap.add_argument("--mem", type=float, default=2.5)
    args = ap.parse_args()
    import flint
    try:
        flint.ctx.threads = args.threads
    except Exception as err:          # older python-flint: one thread
        print('threads not set:', err, flush=True)
    t0 = time.time()

    def say(msg):
        print(f"[{time.time() - t0:7.0f} s] {msg}", flush=True)

    zero = tuple(v for v in args.zero.split(",") if v)
    extra = tuple(v for v in args.extra.split(",") if v)
    names, w, odd, gens = line_generators(args.which, zero, extra)
    D, P = args.D, args.prime
    T = parse(args.target, names)
    assert len(T) == 1 and list(T.values()) == [1], "the target must be a monomial"
    Tm = next(iter(T))
    assert sum(a * b for a, b in zip(w, Tm)) == D, "the target does not have degree D"
    parity = sum(a * b for a, b in zip(odd, Tm)) % 2
    Tp = pack(Tm)
    cols = monomials(w, odd, D, parity)
    rows, row = rows_of(names, w, odd, gens, D, parity)
    say(f"line {args.which}, zero {zero}, extra {extra}: {len(names)} variables, {len(gens)} generators, degree {D}, "
        f"parity {parity}: {len(cols)} columns, {len(rows)} rows; max |coefficient| "
        f"{max(abs(c) for g in gens for c in g.values()).bit_length()} bits")
    # pivot columns
    if args.lm:
        lms = [tuple(map(int, ln.split(","))) for ln in Path(args.lm).read_text().split()]
    else:
        lms = leading_monomials(args.which, names, w, gens, D, P, args.timeout, args.mem)
    C = nonstandard(w, odd, D, parity, lms)
    cidx = {m: i for i, m in enumerate(C)}
    say(f"{len(lms)} leading monomials mod {P}; dim of the graded piece mod p = {len(C)} (pivot columns)")
    if Tp not in cidx:
        say("RESULT: the target is a standard monomial mod p: it is not in the ideal mod p; no certificate")
        sys.exit(3)
    r = len(C)
    # independent rows: row reduction of the transpose of A[:, C] mod p
    M = flint.nmod_mat(r, len(rows), P)
    for i in range(len(rows)):
        for m, c in row(i):
            j = cidx.get(m)
            if j is not None:
                M[j, i] = c % P
    say("matrix mod p filled")
    E, rank = M.rref()
    del M
    say(f"rank mod p of the rows on the pivot columns: {rank}")
    if rank != r:
        say("RESULT: the rows do not have the rank of the graded piece mod p (wrong leading monomials?); no certificate")
        sys.exit(3)
    R, j = [], 0
    for i in range(r):
        while int(E[i, j]) == 0:
            j += 1
        R.append(j)
        j += 1
    del E
    # the square system over Q
    A = flint.fmpz_mat(r, r)
    for a, i in enumerate(R):
        for m, c in row(i):
            j = cidx.get(m)
            if j is not None:
                A[j, a] = c                      # transposed: columns of A are the chosen rows
    b = flint.fmpz_mat(r, 1)
    b[cidx[Tp], 0] = 1
    say(f"square system {r} x {r} built; solving over Q (Dixon)")
    y = A.solve(b)
    del A
    say("solved")
    nums, den = [], 1
    ys = [y[a, 0] for a in range(r)]
    for q in ys:
        den = lcm(den, int(q.q))
    for q in ys:
        nums.append(int(q.p) * (den // int(q.q)))
    del y, ys
    say(f"denominator {den.bit_length()} bits, largest numerator {max(abs(x) for x in nums).bit_length()} bits, "
        f"{sum(1 for x in nums if x)} non-zero cofactor coefficients")
    # exact check on all columns
    acc = {}
    for a, i in enumerate(R):
        x = nums[a]
        if x:
            for m, c in row(i):
                acc[m] = acc.get(m, 0) + x * c
    bad = [m for m, v in acc.items() if v and not (m == Tp and v == den)]
    ok = not bad and acc.get(Tp, 0) == den and den != 0
    say(f"exact check on all {len(cols)} columns: {'PASSED' if ok else 'FAILED'}")
    if not ok:
        say("RESULT: no certificate (the exact check failed)")
        sys.exit(3)
    h = hashlib.sha256()
    with open(args.out, "w") as fh:
        def put(s):
            fh.write(s)
            h.update(s.encode())
        put(json.dumps({"line": args.which, "zero": zero, "extra": extra, "degree": D, "target": args.target,
                        "names": names, "raw29_sha256": hashlib.sha256((HERE / "raw29.json").read_bytes()).hexdigest(),
                        "format": "DEN hex; then per line: generator index, multiplier exponents, NUM hex"}) + "\n")
        put(f"{den:x}\n")
        for a, i in enumerate(R):
            if nums[a]:
                m, j = rows[i]
                put(f"{j} {','.join(map(str, unpack(m, len(names))))} {nums[a]:x}\n")
    say(f"RESULT: CERTIFICATE VERIFIED: {args.target} lies in the ideal over Q (degree {D}); written to {args.out}, "
        f"sha256 {h.hexdigest()}")


if __name__ == "__main__":
    main()
