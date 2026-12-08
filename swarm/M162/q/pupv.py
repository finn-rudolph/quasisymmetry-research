"""M162-a task 2: is the first-layer base-point shift at q (Q1) the coordinate change M159's referee found at p_u, p_v?

Test family: the 8 global h-preserving vector fields of weight 0 on the weighted velocity space (a, u, v: 1;
eta: 2; h: 1) whose coefficients are O(h):
    F1 h d_a, F2 h d_u, F3 h d_v, F4 h a d_eta, F5 h u d_eta, F6 h v d_eta, F7 h^2 d_eta, F8 h d_h.
(These are all of them: a weight-0 field with coefficients in (h).)  At one general position (random mod p), with
gamma in F_p^8 (the field's coefficients at that position):
  p_v, p_u (M159 referee's setting, ref_check.py): the depth-2 layer P2 of a profile constant against
      sum_j gamma_j F_j(P0) modulo I0 + m^5 (four-jets, local coordinates (a, s, eta, h));
  q (chart a = 1, x = u, base v = -x, eta = x, x^2 = 0): the first-order deformation (al0, be0, si0, al1, be1, si1)
      of the pivot solution caused by the layer, against that caused by sum_j gamma_j F_j(P0).
Is there gamma for p_v alone, p_u alone, q alone, and jointly?  Controls: hF (expected at p_v: (1/2) h^2 d_eta;
at p_u: -(1/2) h^2 d_eta, M159 addendum A2) and a random layer on the same supports (expected: no gamma).
Rows: X89 referee's export (indep_rows.py); M159 referee's ref_check.py helpers for the four-jets.
Usage: swarm/sw run M162 swarm/M162/q/pupv.py [prime-index] [seed]
"""
import random
import sys
from collections import defaultdict
from pathlib import Path

from flint import nmod_mat

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89/review"))
sys.path.insert(0, str(ROOT / "swarm/M159/review"))
from indep_rows import rows as export  # noqa: E402
import ref_check as RC  # noqa: E402

pi = int(sys.argv[1]) if len(sys.argv) > 1 else 0
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
p = RC.PRIMES[pi]
rng = random.Random(seed)
pos = tuple(rng.randint(2, p - 2) for _ in range(3))
inv = lambda x: pow(x % p, p - 2, p)
R = export(None, log=lambda s: None)
ROWS = [{ex: (int(co.p), int(co.q)) for ex, co in row.items()} for row in R]
FIELDS = [((0, 0, 0, 0, 1), 0), ((0, 0, 0, 0, 1), 1), ((0, 0, 0, 0, 1), 2), ((1, 0, 0, 0, 1), 3),
          ((0, 1, 0, 0, 1), 3), ((0, 0, 1, 0, 1), 3), ((0, 0, 0, 0, 2), 3), ((0, 0, 0, 0, 1), 4)]
FN = ["h d_a", "h d_u", "h d_v", "h a d_eta", "h u d_eta", "h v d_eta", "h^2 d_eta", "h d_h"]
unit = lambda nm: [1 if x == nm else 0 for x in RC.PROF]


def glob(prof, depth):
    """per row: {(a,u,v,e,h): value mod p} of the given radial depth, full (no truncation), at pos and prof."""
    t0, c0, d0 = pos
    pw = lambda x, e: pow(x, e, p) if e >= 0 else pow(inv(x), -e, p)
    out = []
    for i, Rw in enumerate(ROWS):
        D = defaultdict(int)
        for ex, (n, dd) in Rw.items():
            if RC.depth(i, ex) != depth:
                continue
            a, u, v, e = ex[3:7]
            h = RC.dnom(i) - (a + u + v + 2 * e)
            val = n % p * inv(dd) % p * pw(t0, ex[0]) % p * pw(c0, ex[1]) % p * pw(d0, ex[2]) % p
            for k, x in enumerate(ex[7:]):
                if x:
                    val = val * pow(prof[k], x, p) % p
            D[(a, u, v, e, h)] = (D[(a, u, v, e, h)] + val) % p
        out.append({m: x for m, x in D.items() if x})
    return out


def apply(field, polys):
    cm, j = field
    out = []
    for f in polys:
        D = defaultdict(int)
        for m, x in f.items():
            if m[j] == 0:
                continue
            mm = list(m)
            mm[j] -= 1
            mm = tuple(y + z for y, z in zip(mm, cm))
            D[mm] = (D[mm] + x * m[j]) % p
        out.append({m: x for m, x in D.items() if x})
    return out


def local(polys, centre):
    """dehomogenise at p_v (v = 1; s = u) or p_u (u = 1; s = v); local four-jet (a, s, eta, h), degree <= N"""
    out = []
    for f in polys:
        D = defaultdict(int)
        for (a, u, v, e, h), x in f.items():
            m = (a, u if centre == "v" else v, e, h)
            if sum(m) <= RC.N:
                D[m] = (D[m] + x) % p
        out.append({m: x for m, x in D.items() if x})
    return out


def first_order_q(layer, P0):
    """first-order deformation (al0, be0, si0, al1, be1, si1) at q caused by `layer` (chart a = 1), and residual
    (A, B) of the non-pivot rows; P0's top gives the Jacobian."""
    A1, B1, J = {}, {}, {}
    for i in range(24):
        top = defaultdict(int)
        for (a, u, v, e, h), x in P0[i].items():
            if h == 0:
                top[(u, v, e)] = (top[(u, v, e)] + x) % p
        cn = [sum(x * (-1) ** m[1] for m, x in top.items() if sum(m) == n) % p for n in range(4)]
        assert cn[0] == 0 and cn[1] == 0
        dv = [sum(x * m[1] * (-1) ** (m[1] + 1) for m, x in top.items() if sum(m) == n + 1) % p for n in range(2)]
        de = [sum(x * m[2] * (-1) ** m[1] for m, x in top.items() if sum(m) == n + 1) % p for n in range(2)]
        lay0 = [0, 0]
        lay1 = [0, 0]
        for (a, u, v, e, h), x in layer[i].items():
            n = u + v + e
            if n > 1:
                continue
            if h == 0:
                lay0[n] = (lay0[n] + x * (-1) ** v) % p
            if h == 1:
                lay1[n] = (lay1[n] + x * (-1) ** v) % p
        assert lay0 == [0, 0], f"layer has an h^0 part on the base at row {i}"
        # unknowns order: al0, be0, si0, al1, be1, si1
        J[i] = ([dv[0], de[0], cn[2], 0, 0, 0], [dv[1], de[1], cn[3], dv[0], de[0], cn[2]])
        A1[i], B1[i] = lay1
    M = nmod_mat(6, 6, p)
    rhs = []
    for r, (i, comp) in enumerate((i, c) for i in (0, 3, 6) for c in (0, 1)):
        for c in range(6):
            M[r, c] = J[i][comp][c] % p
        rhs.append((-(A1[i] if comp == 0 else B1[i])) % p)
    Mi = M.inv()
    delta = [sum(int(Mi[r, c]) * rhs[c] for c in range(6)) % p for r in range(6)]
    resid = []
    for i in range(24):
        if i in (0, 3, 6):
            continue
        a_ = (A1[i] + sum(J[i][0][c] * delta[c] for c in range(6))) % p
        b_ = (B1[i] + sum(J[i][1][c] * delta[c] for c in range(6))) % p
        resid += [a_, b_]
    return delta, resid


def solve(cols, target):
    """is target in the span of cols (lists mod p)? return (rank, solvable, one solution or None)"""
    n = len(cols)
    L = len(target)
    M = nmod_mat(L, n + 1, p)
    for c, col in enumerate(cols):
        for r, x in enumerate(col):
            if x:
                M[r, c] = x
    for r, x in enumerate(target):
        if x:
            M[r, n] = x
    Mr = M.rref()[0]
    rk = 0
    sol = [0] * n
    ok = True
    for r in range(L):
        row = [int(Mr[r, c]) for c in range(n + 1)]
        nz = [c for c in range(n + 1) if row[c]]
        if not nz:
            continue
        if nz[0] == n:
            ok = False
            continue
        rk += 1
        sol[nz[0]] = row[n]
    return rk, ok, (sol if ok else None)


def sym(x):
    """small rational reconstruction a/b (|a|, |b| <= 2000) if it exists, else the residue"""
    x %= p
    for b in range(1, 2001):
        a = x * b % p
        a = a if a <= p // 2 else a - p
        if abs(a) <= 2000:
            return f"{a}/{b}" if b > 1 else str(a)
    return f"[{x}]"


def main():
    P0 = glob([0] * 13, 0)
    lay = {"omG": glob(unit("omG"), 2), "hF": glob(unit("hF"), 2)}
    # random control on the omG layer's supports
    rr = random.Random(7)
    lay["random"] = [{m: rr.randint(1, p - 1) for m in f} for f in lay["omG"]]
    images = [apply(F, P0) for F in FIELDS]
    print(f"prime {p}, position {pos}", flush=True)
    blocks = {}
    for centre in ("v", "u"):
        P0l = local(P0, centre)
        Q = RC.Quot(P0l, p)
        vec = lambda fs: [x for f in fs for x in Q.red(f)]
        cols = [vec(local(im, centre)) for im in images]
        blocks[centre] = (cols, {nm: vec(local(L, centre)) for nm, L in lay.items()})
    qcols = [first_order_q(im, P0) for im in images]
    for d_, r_ in qcols:
        assert not any(r_), "a field does not act as a coordinate change at q (non-zero residual)"
    qt = {nm: first_order_q(L, P0) for nm, L in lay.items()}
    t0, c0, d0 = pos
    ic, id_ = inv(c0), inv(d0)
    exp_omG = [(ic - id_) * inv(2) % p, (-ic * inv(2)) % p, 0, (ic + id_) * inv(5) % p,
               (3 * id_ * inv(20) - 7 * ic * inv(20)) % p, ic]
    print("q: omG layer's first-order deformation = Q1's values (1/2(1/c-1/d), -1/(2c), 0, (1/c+1/d)/5, "
          "3/(20d)-7/(20c), 1/c):", qt["omG"][0] == exp_omG, "; residual zero:", not any(qt["omG"][1]), flush=True)
    print("q: hF layer's first-order deformation zero:", not any(qt["hF"][0]), flush=True)
    print("rank of the 8 field images: p_v", solve(blocks["v"][0], [0] * len(blocks["v"][0][0]))[0],
          " p_u", solve(blocks["u"][0], [0] * len(blocks["u"][0][0]))[0],
          " q", solve([c[0] for c in qcols], [0] * 6)[0], flush=True)
    for nm in ("hF", "omG", "random"):
        res = {}
        for where in ("v", "u", "q", "v+u", "v+u+q"):
            cols = [[] for _ in FIELDS]
            tgt = []
            for w in ("v", "u", "q"):
                if w not in where.split("+"):
                    continue
                if w == "q":
                    for j in range(8):
                        cols[j] += qcols[j][0]
                    tgt += qt[nm][0]
                else:
                    for j in range(8):
                        cols[j] += blocks[w][0][j]
                    tgt += blocks[w][1][nm]
            rk, ok, sol = solve(cols, tgt)
            res[where] = (ok, sol)
            s = ("gamma = " + ", ".join(f"{FN[j]}: {sym(x)}" for j, x in enumerate(sol) if x)) if ok else ""
            print(f"{nm:7s} at {where:6s}: in the span of the 8 global fields: {ok} (rank {rk})  {s}", flush=True)


def extended():
    """all weight-0 polynomial fields (h-free ones included: x_i d_x_j on (a,u,v), quadratic d_eta, eta d_eta,
    plus the 8 above): is the omG class at p_v, p_u in their span?  (p_v, p_u only; h-free fields move q's base.)"""
    lin = [(0, 0, 0, 0, 0)]
    E = []
    for i in range(3):
        for j in range(3):
            cm = [0] * 5
            cm[i] = 1
            E.append((tuple(cm), j, f"{'auv'[i]} d_{'auv'[j]}"))
    for i in range(3):
        for j in range(i, 3):
            cm = [0] * 5
            cm[i] += 1
            cm[j] += 1
            E.append((tuple(cm), 3, f"{'auv'[i]}{'auv'[j]} d_eta"))
    E.append(((0, 0, 0, 1, 0), 3, "eta d_eta"))
    for F, nm in zip(FIELDS, FN):
        E.append((F[0], F[1], nm))
    P0 = glob([0] * 13, 0)
    lay = {"omG": glob(unit("omG"), 2), "hF": glob(unit("hF"), 2)}
    rr = random.Random(7)
    lay["random"] = [{m: rr.randint(1, p - 1) for m in f} for f in lay["omG"]]
    for centre in ("v", "u"):
        P0l = local(P0, centre)
        Q = RC.Quot(P0l, p)
        vec = lambda fs: [x for f in fs for x in Q.red(f)]
        cols = [vec(local(apply((cm, j), P0), centre)) for cm, j, _ in E]
        for nm, L in lay.items():
            rk, ok, sol = solve(cols, vec(local(L, centre)))
            print(f"extended family ({len(E)} weight-0 fields): {nm:7s} at p_{centre}: in span {ok} (rank {rk})",
                  flush=True)


main()
extended()
