"""M159 referee: is the radial family at p_v / p_u, through the four-jet, an h-preserving coordinate flow of the
state limit through order z^6?  F(z) = sum_k z^k P_k (P_k = depth-k part at a general position, mod p).
Seek psi(z) = sum_{k=2..6} z^k psi_k (psi_k in m*Der, psi_k(h) in (h)) with every z^k coefficient (k <= 6) of
F_i(x + psi(z)) in I0 + m^5 (I0 is z-independent, so this is ideal equality order by order; both families flat).
Particular solutions (free directions set to 0), so a failure at k >= 4 would be inconclusive; success is a witness.
Also the exact support check: every term of depth >= 7 has local monomial in (h^3, h^2 m, h m^3) + m^5 (all profiles).
Usage: flow_check.py <dir with rows.pkl> [prime-index]"""
import pickle
import random
import sys
from itertools import product

from flint import nmod_mat

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import ref_check as RC  # noqa: E402

N = RC.N
COLS = RC.COLS


def mul(f, g, p):
    o = {}
    for m, x in f.items():
        for n, y in g.items():
            k = (m[0] + n[0], m[1] + n[1], m[2] + n[2], m[3] + n[3])
            if sum(k) <= N:
                o[k] = (o.get(k, 0) + x * y) % p
    return {k: v for k, v in o.items() if v}


def addto(o, f, c, p):
    for m, x in f.items():
        o[m] = (o.get(m, 0) + c * x) % p


def taylor(P, psis, p):
    """sum_{j1..jr} psis[0][j1] ... psis[r-1][jr] d_j1...d_jr P (no factorials)"""
    terms = [(P, {(0, 0, 0, 0): 1})]
    for psi in psis:
        new = []
        for Q, coef in terms:
            for j in range(4):
                if psi[j]:
                    new.append((RC.deriv(Q, j), mul(coef, psi[j], p)))
        terms = new
    o = {}
    for Q, coef in terms:
        addto(o, mul(Q, coef, p), 1, p)
    return {k: v for k, v in o.items() if v}


def solve(V, labels, target, p):
    """find c with sum c_e V_e = target (mod p); return psi or None"""
    n, m = len(V), len(target)
    M = nmod_mat(m, n + 1, p)
    for e, vec in enumerate(V):
        for r, x in enumerate(vec):
            if x:
                M[r, e] = x
    for r, x in enumerate(target):
        if x:
            M[r, n] = x
    R, rk = M.rref()
    psi = [{} for _ in range(4)]
    for r in range(rk):
        row = [int(R[r, c]) for c in range(n + 1)]
        piv = next(c for c, x in enumerate(row) if x)
        if piv == n:
            return None
        val = row[n]
        if val:
            j, al = labels[piv]
            psi[j][al] = (psi[j].get(al, 0) + val) % p
    return psi


def run(rows, pi, centre, label, prof, pos):
    p = RC.PRIMES[pi]
    L = RC.local(rows, centre, pos, prof, p)
    P = {k: [l.get(k, {}) for l in L] for k in range(0, 7)}
    Q = RC.Quot(P[0], p)
    V, labels = RC.vf_images(P[0], Q, p, True)
    psi = {}
    inv = lambda x: pow(x, p - 2, p)
    log = []
    for k in range(2, 7):
        known = []
        for i in range(24):
            o = {}
            addto(o, P[k][i], 1, p)
            # all Taylor terms of total z-order k built from psi_j (j<k) and P_l (l<k), with factorials
            for l in range(0, k):
                rest = k - l
                # compositions of rest into parts from psi keys (each >= 2), multiset with 1/r! * multinomial
                def comps(r, mn):
                    if r == 0:
                        yield []
                        return
                    for a in range(mn, r + 1):
                        if a in psi:
                            for c in comps(r - a, a):
                                yield [a] + c
                for parts in comps(rest, 2):
                    if not parts:
                        continue
                    # coefficient 1/(prod mult!) for the symmetric multilinear Taylor term
                    from collections import Counter
                    from math import factorial
                    den = 1
                    for v in Counter(parts).values():
                        den *= factorial(v)
                    t = taylor(P[l][i], [psi[a] for a in parts], p)
                    addto(o, t, inv(den), p)
            known.append(o)
        tgt = []
        for f in known:
            tgt += [(-x) % p for x in Q.red(f)]
        if not any(tgt):
            psi[k] = [{} for _ in range(4)]
            log.append((k, "already in I0+m^5"))
            continue
        s = solve(V, labels, tgt, p)
        if s is None:
            log.append((k, "NOT solvable (with particular lower psi)"))
            break
        psi[k] = s
        log.append((k, f"solved, psi_{k} has {sum(len(c) for c in s)} terms"))
    print(f"[{label}] p_{centre} prime {p}: {log}", flush=True)


def support_check(rows):
    exp = {m for m in COLS if (m[3] >= 3) or (m[3] == 2 and sum(m) >= 3) or (m[3] >= 1 and sum(m) >= 4)}
    for centre in ("v", "u"):
        bad = 0
        tot = 0
        for i, R in enumerate(rows):
            for ex in R:
                if RC.depth(i, ex) < 7:
                    continue
                a, u, v, e = ex[3:7]
                h = RC.dnom(i) - (a + u + v + 2 * e)
                m = (a, u if centre == "v" else v, e, h)
                if sum(m) > N:
                    continue
                tot += 1
                bad += m not in exp
        print(f"exact support, p_{centre}: terms of depth >= 7 and local degree <= 4: {tot}; outside (h^3,h^2m,hm^3): {bad}")


if __name__ == "__main__":
    with open(sys.argv[1] + "/rows.pkl", "rb") as f:
        rows = pickle.load(f)
    pi = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    support_check(rows)
    p = RC.PRIMES[pi]
    rng = random.Random(4242 + pi)
    q = lambda: rng.randint(2, p - 2)
    pos = (q(), q(), q())
    rnd = [q() for _ in RC.PROF]
    for centre in ("v", "u"):
        for label, prof in (("zero", [0] * 13), ("random", rnd)):
            run(rows, pi, centre, label, prof, pos)
