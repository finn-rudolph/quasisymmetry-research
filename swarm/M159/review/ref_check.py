"""M159 referee: independent check of the brief writer's first test (radial model at p_u, p_v).

Rows: X88's LANE engine raw.py (dump_rows.py), not own.py. Own code throughout; the radial depth is taken from X89
proof.md Sec. 1 (z-order d_i + nu_i + 2 - pos - vel), not from own.py's TABLE_B.

Part A (exact over Q): S3's two observations.
Part B (mod p, two primes, own random points, general position (t0,c0,d0) not on t = 1):
  four-jets at p_v (v=1; a,u,eta,h) and p_u (u=1; a,v,eta,h); dims for full rows and depth-0 part; the monomials in
  I0+m^5; P+ in I0+m^5?; depth-k layers alone / cumulative; depth >= 7 support inside the monomial ideal (a
  profile-free degree statement); m-adic Hilbert functions of R/(I+m^j) (an isomorphism invariant);
  first-order contact triviality: is (P^(k)_i)_i = (xi(P0_i))_i mod I0+m^5 for one vector field xi in m*Der,
  with xi(h) in (h)?
Usage: ref_check.py <dir with rows.pkl> [part: A|B|all] [prime-index]
"""
import pickle
import random
import sys
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb

from flint import nmod_mat

PROF = "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
NAMES = ("L4_H03", "L5_W12", "L5_W21", "L5_H04", "L5_H13", "L5_H22", "L5_H31", "L5_H40")
NU = (2, 1, 0, 3, 2, 1, 0, -1)          # X89 proof Sec. 1
DNOM = (4, 5, 5, 6, 6, 6, 6, 6)         # X88 nominal velocity degrees (order 0)
jF = PROF.index("omF")


def dnom(i):
    return DNOM[i // 3] + i % 3


def depth(i, ex):
    pos = ex[0] + ex[1] + ex[2]
    vel = ex[3] + ex[4] + ex[5] + 2 * ex[6]
    return dnom(i) + NU[i // 3] + 2 - pos - vel


def partA(rows):
    print("== Part A (exact): radial depths and the velocity-top layer", flush=True)
    first = {}
    okA = True
    for i, R in enumerate(rows):
        vmax = max(k[3] + k[4] + k[5] + 2 * k[6] for k in R)
        deps = defaultdict(set)
        for ex in R:
            dp = depth(i, ex)
            deps[dp].add(ex[7:])
            for k, e in enumerate(ex[7:]):
                if e:
                    first[PROF[k]] = min(first.get(PROF[k], 99), dp)
        ok = (vmax == dnom(i) and min(deps) == 0 and deps[0] == {(0,) * 13} and 1 not in deps)
        # velocity-top layer
        top = {ex: q for ex, q in R.items() if ex[3] + ex[4] + ex[5] + 2 * ex[6] == dnom(i)}
        others = {PROF[k] for ex in top for k, e in enumerate(ex[7:]) if e and k != jF}
        poly = defaultdict(Fraction)   # (t,c,d,a,u,v,eta,j)
        for ex, (n, dd) in top.items():
            J = ex[7 + jF]
            for m in range(J + 1):
                poly[(ex[0] + m, ex[1] + m, ex[2] + m, *ex[3:7], m)] += Fraction(n, dd) * comb(J, m) * 4 ** (J - m) * 16 ** m
        poly = {k: v for k, v in poly.items() if v}
        # stronger form (X88 / M148 K3): top layer = t^nu c d * f(a,u,v,eta,G) after omF = 4 + 16 tcd G; a^(2j) | G^j part
        nu = NU[i // 3]
        mono_pos = all(k[0:3] == (nu, 1, 1) for k in poly)
        adiv = all(k[3] >= 2 * k[7] for k in poly)
        d0 = defaultdict(Fraction)
        for ex, (n, dd) in top.items():
            if depth(i, ex) == 0:
                d0[ex[:7]] += Fraction(n, dd)
        d0 = {k: v for k, v in d0.items() if v}
        g0 = {k[:7]: v for k, v in poly.items() if k[7] == 0}
        gdeg = max(k[7] for k in poly)
        ok = ok and not others and mono_pos and adiv and g0 == d0
        okA &= ok
        print(f"row {i:2d} {NAMES[i // 3]}/{i % 3}: vdeg {vmax}=nominal {vmax == dnom(i)}, depths {min(deps)}..{max(deps)},"
              f" d0 profile-free {deps[0] == {(0,) * 13}}, d1 empty {1 not in deps}; top layer: other consts {sorted(others) or '-'},"
              f" top = t^nu cd f(a,u,v,eta,G) {mono_pos}, a^(2j)|G^j {adiv}, G^0=depth0 {g0 == d0}, G-deg {gdeg}", flush=True)
    print("first depths:", dict(sorted(first.items(), key=lambda kv: (kv[1], kv[0]))))
    k_depth = min(first["lFG"], first["omF"] + first["omG"])
    print(f"depth of g = omF-4: {first['omF']}; of k = 2 lFG + omF omG: min({first['lFG']}, {first['omF']}+{first['omG']}) = {k_depth}")
    print("PART A ALL OK" if okA else "PART A FAILED", flush=True)


# ---------------------------------------------------------------- Part B
N = 4
COLS = sorted((e for e in product(range(N + 1), repeat=4) if sum(e) <= N), key=lambda e: (sum(e), e))
IDX = {m: j for j, m in enumerate(COLS)}
PRIMES = (1000000007, 998244353)


def local(rows, centre, pos, prof, p):
    """per row: dict depth -> {local monomial (a, s, eta, h): value mod p}, local degree <= N."""
    t0, c0, d0 = pos
    inv = lambda x: pow(x, p - 2, p)
    pw = lambda x, e: pow(x, e, p) if e >= 0 else pow(inv(x), -e, p)
    out = []
    for i, R in enumerate(rows):
        D = defaultdict(lambda: defaultdict(int))
        for ex, (n, dd) in R.items():
            a, u, v, e = ex[3:7]
            h = dnom(i) - (a + u + v + 2 * e)
            s = u if centre == "v" else v
            m = (a, s, e, h)
            if sum(m) > N:
                continue
            val = n % p * inv(dd % p) % p * pw(t0, ex[0]) % p * pw(c0, ex[1]) % p * pw(d0, ex[2]) % p
            for k, x in enumerate(ex[7:]):
                if x:
                    val = val * pow(prof[k], x, p) % p
            dp = depth(i, ex)
            D[dp][m] = (D[dp][m] + val) % p
        out.append({dp: {m: x for m, x in f.items() if x} for dp, f in D.items()})
    return out


def add(*fs, p):
    o = defaultdict(int)
    for f in fs:
        for m, x in f.items():
            o[m] = (o[m] + x) % p
    return {m: x for m, x in o.items() if x}


def mult(f, al, deg=N):
    return {tuple(x + y for x, y in zip(m, al)): v for m, v in f.items() if sum(m) + sum(al) <= deg}


def gens_multiples(fs, deg=N):
    out = []
    for f in fs:
        if not f:
            continue
        o = min(sum(m) for m in f)
        for al in COLS:
            if sum(al) + o <= deg:
                g = mult(f, al, deg)
                if g:
                    out.append(g)
    return out


def mat(vecs, p, ncol=len(COLS), idx=IDX):
    M = nmod_mat(max(len(vecs), 1), ncol, p)
    for r, g in enumerate(vecs):
        for m, v in g.items():
            M[r, idx[m]] = v
    return M


def rank(vecs, p):
    return mat(vecs, p).rank() if vecs else 0


def dims(fs, p):
    base = gens_multiples(fs)
    res = []
    for k in range(4):
        extra = gens_multiples([{(0, 0, 0, k): 1}]) if k else []
        res.append(len(COLS) - rank(base + extra, p))
    return res


def hilb(fs, p):
    """dim R/(I + m^j), j = 1..5"""
    out = []
    for j in range(1, N + 2):
        cols = [m for m in COLS if sum(m) < j]
        idx = {m: c for c, m in enumerate(cols)}
        vecs = [{m: v for m, v in g.items() if sum(m) < j} for g in gens_multiples(fs, j - 1)]
        vecs = [g for g in vecs if g]
        r = mat(vecs, p, len(cols), idx).rank() if vecs else 0
        out.append(len(cols) - r)
    return out


class Quot:
    """reduction modulo V = span(multiples of I0) inside the 70-dim jet space"""

    def __init__(self, fs, p):
        self.p = p
        M = mat(gens_multiples(fs), p)
        R = M.rref()[0]
        self.piv = []
        self.rows = []
        for r in range(R.nrows()):
            row = [int(R[r, c]) for c in range(R.ncols())]
            nz = [c for c, x in enumerate(row) if x]
            if not nz:
                continue
            self.piv.append(nz[0])
            self.rows.append(row)
        self.free = [c for c in range(len(COLS)) if c not in self.piv]

    def red(self, f):
        p = self.p
        vec = [0] * len(COLS)
        for m, x in f.items():
            vec[IDX[m]] = x % p
        for pc, row in zip(self.piv, self.rows):
            x = vec[pc]
            if x:
                for c in range(pc, len(COLS)):
                    if row[c]:
                        vec[c] = (vec[c] - x * row[c]) % p
        return [vec[c] for c in self.free]


def deriv(f, j):
    out = {}
    for m, x in f.items():
        if m[j]:
            mm = list(m)
            mm[j] -= 1
            out[tuple(mm)] = x * m[j]
    return out


def vf_images(P0, Q, p, h_preserving):
    """rows: one per basis vector field mono*d_j (mono in m, deg <= N), entries red(xi(P0_i)) for all i."""
    out = []
    labels = []
    for j in range(4):
        dP = [deriv(f, j) for f in P0]
        for al in COLS:
            if sum(al) == 0:
                continue
            if h_preserving and j == 3 and al[3] == 0:
                continue
            vec = []
            for g in dP:
                vec += Q.red(mult(g, al))
            out.append(vec)
            labels.append((j, al))
    return out, labels


def in_rowspace(vecs, target, p):
    M = nmod_mat(len(vecs), len(target), p)
    for r, v in enumerate(vecs):
        for c, x in enumerate(v):
            if x:
                M[r, c] = x
    r0 = M.rank()
    M2 = nmod_mat(len(vecs) + 1, len(target), p)
    for r, v in enumerate(vecs):
        for c, x in enumerate(v):
            if x:
                M2[r, c] = x
    for c, x in enumerate(target):
        if x:
            M2[len(vecs), c] = x
    return r0, M2.rank() == r0


def mono_ideal(Q):
    """monomials whose reduction mod V is zero"""
    return [m for m in COLS if not any(Q.red({m: 1}))]


def partB(rows, pi):
    p = PRIMES[pi]
    rng = random.Random(1000 + 7 * pi)
    q = lambda: rng.randint(2, p - 2)
    pos = (q(), q(), q())
    rnd = [q() for _ in PROF]
    g4 = list(rnd)
    g4[jF] = 4
    print(f"\n== Part B, prime {p}, general position (t0,c0,d0) random", flush=True)
    for label, prof in (("random", rnd), ("zero", [0] * 13), ("omF=4", g4)):
        for centre in ("v", "u"):
            L = local(rows, centre, pos, prof, p)
            P0 = [l.get(0, {}) for l in L]
            full = [add(*l.values(), p=p) for l in L]
            plus = [add(*(f for dp, f in l.items() if dp > 0), p=p) for l in L]
            Q = Quot(P0, p)
            print(f"[{label}] p_{centre}: dims full {dims(full, p)} state-limit {dims(P0, p)};"
                  f" Hilbert R/(I+m^j) full {hilb(full, p)} state-limit {hilb(P0, p)}", flush=True)
            if label != "random":
                # depth layers alone / cumulative
                dps = sorted({dp for l in L for dp in l if dp > 0 and l[dp]})
                alone, cum, acc = [], [], list(P0)
                for dp in dps:
                    lay = [l.get(dp, {}) for l in L]
                    alone.append((dp, dims([add(a_, b_, p=p) for a_, b_ in zip(P0, lay)], p)))
                    acc = [add(a_, b_, p=p) for a_, b_ in zip(acc, lay)]
                    cum.append((dp, dims(acc, p)))
                print(f"   alone {alone}\n   cumul {cum}", flush=True)
                continue
            mon = mono_ideal(Q)
            mon_txt = sorted(f"a{m[0]}s{m[1]}e{m[2]}h{m[3]}" for m in mon)
            # the expected monomial ideal (h^3, h^2 m, h m^3) truncated
            exp = {m for m in COLS if (m[3] >= 3) or (m[3] == 2 and sum(m) >= 3) or (m[3] >= 1 and sum(m) >= 4)}
            print(f"   monomials in I0+m^5: {len(mon)}; equal to (h^3, h^2 m, h m^3)+m^5: {set(mon) == exp}", flush=True)
            ords = []
            notin = 0
            for i, f in enumerate(plus):
                lay = {k: min(sum(m) for m in f if m[3] == k) for k in range(5) if any(m[3] == k for m in f)}
                ords.append(min(sum(m) for m in f) if f else None)
                notin += any(Q.red(f))
            print(f"   P+ local order per row: {ords}; rows with P+ not in I0+m^5: {notin}/24", flush=True)
            hl = [dims([add(P0[i], {m: x for m, x in plus[i].items() if m[3] == k}, p=p) for i in range(24)], p)
                  for k in range(4)]
            print(f"   state limit + P+ of h-layer k alone, k=0..3: {hl}", flush=True)
            # depth >= 7: support inside the monomial ideal? (exact support, all profiles)
            monset = set(mon)
            deep_sup_in = all(m in monset for l in L for dp, f in l.items() if dp >= 7 for m in f)
            print(f"   depth >= 7 support (at this point) inside the monomial part of I0+m^5: {deep_sup_in}", flush=True)
            # first-order contact triviality of each depth layer
            for hp in (True, False):
                V, _ = vf_images(P0, Q, p, hp)
                res = []
                for dp in (2, 3, 4, 5, 6):
                    tgt = []
                    for l in L:
                        tgt += Q.red(l.get(dp, {}))
                    r0, ok = in_rowspace(V, tgt, p)
                    res.append((dp, ok))
                tot = []
                for f in plus:
                    tot += Q.red(f)
                r0, okp = in_rowspace(V, tot, p)
                print(f"   contact tangent space (xi(h) in (h): {hp}): rank {r0} of {len(V)} fields in {24 * len(Q.free)};"
                      f" depth layer trivial to first order: {res}; P+ as a whole: {okp}", flush=True)


if __name__ == "__main__":
    with open(sys.argv[1] + "/rows.pkl", "rb") as f:
        rows = pickle.load(f)
    part = sys.argv[2] if len(sys.argv) > 2 else "all"
    if part in ("A", "all"):
        partA(rows)
    if part in ("B", "all"):
        for pi in ([int(sys.argv[3])] if len(sys.argv) > 3 else (0, 1)):
            partB(rows, pi)
