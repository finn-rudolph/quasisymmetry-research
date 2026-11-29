"""M120: the r2-saturation chain by linear algebra in a fixed filtered degree D, mod p (discovery).

System: kappa = 1 and either a line (b, g) = s (B1, B0) through the origin ("B1:B0"), or the whole plane ("plane":
b and g are unknowns of weight 1).  V = span of the monomials of weighted degree <= D, split by z-parity.
Level 0: W_0 = span{ m f_j : wdeg <= D } (the filtered Macaulay matrix of the 29 polynomials).
Level l+1: U_{l+1} = a basis, modulo W_l, of { u : r2 u in W_l }; W_{l+1} = W_l + span{ m u : wdeg <= D }.
If 1 appears in some U_l (r2 in W_{l-1}), then r2^l lies in the ideal of the 29 polynomials: r2 vanishes on every
zero over every point of the line (plane).  Here everything is mod p (a CLAIM); lane/cert.py makes it exact.

The new elements are stored reduced (normal form modulo W_l in the column order: weighted degree descending, columns
divisible by r2 last) and rationally reconstructed from one prime; cert.py verifies them exactly.

Usage: swarm/sw run M120 swarm/M120/lane/chain.py {B1:B0|plane} D [--prime P] [--out FILE.json] [--maxlevel L]
"""
import argparse
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hom  # noqa: E402
import mac  # noqa: E402


def system(which):
    """names, w, odd, polys [(deg, parity, {exp: int})] for a line "B1:B0" or the plane."""
    if which != "plane":
        B1, B0 = which.split(":")
        names, w, odd, polys = mac.line_system(B1, B0)
        return names, w, odd, [(deg, par, mac.clear(f)) for d, deg, par, f in polys]
    names0, w0, polys0 = hom.homog29()
    idx = {n: i for i, n in enumerate(names0)}
    keep = [n for n in names0 if n != "k"]
    w = [w0[idx[n]] for n in keep]
    odd = [int(n in ("b", "g") or n[0] in "ibt") for n in keep]
    odd[keep.index("b")] = 1
    out = []
    for d, f in polys0:
        h = {}
        for m, c in f.items():
            e = tuple(m[idx[n]] for n in keep)
            h[e] = h.get(e, 0) + c
        h = {m: c for m, c in h.items() if c}
        deg = max(sum(a * b for a, b in zip(w, m)) for m in h)
        par = {mac.parity(m, odd) for m in h}
        assert len(par) == 1
        out.append((deg, par.pop(), mac.clear(h)))
    return keep, w, odd, out


def columns(w, odd, D, par, ir2, mons=None):
    """Monomials of parity par and degree <= D: those not divisible by r2 first, each part by decreasing degree."""
    mons = mons or mac.monomials(w, D)
    allm = [m for d in range(D, -1, -1) for m in sorted(mons[d], reverse=True) if mac.parity(m, odd) == par]
    first = [m for m in allm if m[ir2] == 0]
    last = [m for m in allm if m[ir2] > 0]
    return first + last, len(first)


def rows_of(gens, w, odd, D, par, index, mons):
    rows, labels = [], []
    for gi, (deg, gp, f) in enumerate(gens):
        for d in range(0, D - deg + 1):
            for m in mons[d]:
                if (mac.parity(m, odd) + gp) % 2 != par:
                    continue
                rows.append({index[tuple(a + b for a, b in zip(m, e))]: c for e, c in f.items()})
                labels.append((gi, m))
    return rows, labels


def nmod(rows, ncols, p):
    import flint
    M = flint.nmod_mat(len(rows), ncols, p)
    for i, r in enumerate(rows):
        for j, c in r.items():
            M[i, j] = c % p
    return M


def pivots(R, rank, ncols):
    piv, j = [], 0
    for i in range(rank):
        while int(R[i, j]) == 0:
            j += 1
        piv.append(j)
        j += 1
    return piv


def ratrec(a, p):
    """Rational reconstruction of a mod p with numerator and denominator below sqrt(p/2); None if impossible."""
    a %= p
    if a == 0:
        return Fraction(0)
    bound = int((p // 2) ** 0.5)
    r0, r1, s0, s1 = p, a, 0, 1
    while r1 > bound:
        q = r0 // r1
        r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    if s1 == 0 or abs(s1) > bound:
        return None
    return Fraction(r1, s1)


def level_step(gens, names, w, odd, D, p, mons, log):
    """One level: returns the list of new elements [(deg, parity, {exp: Fraction})] and per-parity statistics."""
    import flint
    ir2 = names.index("r2")
    new = []
    for par in (0, 1):
        t0 = time.time()
        cols, nfirst = columns(w, odd, D, par, ir2, mons)
        index = {m: i for i, m in enumerate(cols)}
        rows, labels = rows_of(gens, w, odd, D, par, index, mons)
        n = len(cols)
        M = nmod(rows, n, p)
        R, rank = M.rref()
        piv = pivots(R, rank, n)
        ncolon = sum(1 for c in piv if c >= nfirst)
        log(f"  parity {par}: {len(rows)} rows, {n} columns, rank {rank}, dim(W cap r2 V) = {ncolon}; "
            f"{time.time() - t0:.0f} s")
        if not ncolon:
            continue
        # the rows of R with pivot in the r2-block, divided by r2
        start = rank - ncolon
        us = []
        for i in range(start, rank):
            u = {}
            for j in range(piv[i], n):
                v = int(R[i, j])
                if v:
                    m = list(cols[j]); m[ir2] -= 1
                    u[index[tuple(m)]] = v
            us.append(u)
        # normal forms modulo W
        U = flint.nmod_mat(len(us), n, p)
        Up = flint.nmod_mat(len(us), M.nrows(), p)
        pos = {c: i for i, c in enumerate(piv)}
        for i, u in enumerate(us):
            for j, v in u.items():
                U[i, j] = v
                if j in pos:
                    Up[i, pos[j]] = v
        NF = U - Up * R
        NR, nrk = NF.rref()
        log(f"    new elements modulo W: {nrk}")
        if nrk:
            np_ = pivots(NR, nrk, n)
            for i in range(nrk):
                u = {}
                ok = True
                for j in range(np_[i], n):
                    v = int(NR[i, j])
                    if v:
                        q = ratrec(v, p)
                        if q is None:
                            ok = False
                            break
                        u[cols[j]] = q
                if not ok:
                    log(f"    element {i}: rational reconstruction failed (lead {cols[np_[i]]})")
                    continue
                deg = max(sum(a * b for a, b in zip(w, m)) for m in u)
                new.append((deg, par, u))
    return new


def show(u, names):
    def mono(m):
        return "*".join(f"{n}^{e}" if e > 1 else n for n, e in zip(names, m) if e) or "1"
    return " + ".join(f"({c})*{mono(m)}" for m, c in sorted(u.items(), reverse=True))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("which")
    ap.add_argument("D", type=int)
    ap.add_argument("--prime", type=int, default=2305843009213693951)
    ap.add_argument("--out", default=None)
    ap.add_argument("--maxlevel", type=int, default=6)
    ap.add_argument("--maxnew", type=int, default=10**9)
    args = ap.parse_args()
    names, w, odd, polys = system(args.which)
    D, p = args.D, args.prime
    mons = mac.monomials(w, D)
    log = lambda s: print(s, flush=True)
    log(f"system {args.which}: {len(polys)} polynomials, variables {names}; D = {D}, p = {p}")
    gens = list(polys)
    levels = []
    unit = False
    for lev in range(1, args.maxlevel + 1):
        log(f"level {lev}: {len(gens)} generators")
        new = level_step(gens, names, w, odd, D, p, mons, log)
        for deg, par, u in new[:60]:
            s = show(u, names)
            log(f"    u (deg {deg}, parity {par}, {len(u)} terms): {s[:300]}")
        if not new:
            log("no new element: the chain stops without reaching 1 at this D")
            break
        levels.append(new)
        if any(len(u) == 1 and not any(next(iter(u))) for _, _, u in new):
            unit = True
            log(f"1 is a new element at level {lev}: r2^{lev} lies in the ideal (mod p)")
            break
        gens = gens + [(deg, par, mac.clear(u)) for deg, par, u in new[:args.maxnew]]
    log(f"RESULT unit={unit} levels={len(levels)} sizes={[len(x) for x in levels]}")
    if args.out:
        Path(args.out).write_text(json.dumps({
            "which": args.which, "D": D, "prime": p, "names": names, "unit": unit,
            "levels": [[[deg, par, [[list(m), str(c)] for m, c in u.items()]] for deg, par, u in lv] for lv in levels]}))
    sys.exit(0 if unit else 3)
