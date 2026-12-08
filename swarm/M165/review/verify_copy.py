"""M165: one command for every certificate of N = 0 with rows 0-8 (n0.tex, certificate table), plus the boundary
factorization of the norm at q in X89's lane engine (a second implementation of the M165 brief writer's vertex test,
which used the X89 referee's engine and the other row export).

Part 1 is M160's verify9 (unchanged code), run with the rows written into swarm/M165/scratch/rows (git-ignored)
instead of swarm/M160/scratch/rows:
  C1 rows 0-8 regenerated, sha256 as in X89's verify.txt;
  C2 five boundary syzygies (lifts9.json), exact; C3 integer minors 560/161/203 at (3,5), (2,3);
  C4 local truncated ranks at p_u, p_v (n = 4) and q (n = 5); C5 symbolic four-jets at p_u, p_v (8 rows);
  C7 the g = k = 0 axis layer; C6, C8 X89's collision certificate (3x3 matrix, faces, guards), rows 0,1,2,3,4,6,7.
Part 2 (this file), symbolic in all 13 profiles, X89's radial.py, weights (1,3), A_i, B_i exact through weight 12:
  (V1) s0(z,0) = 0 and s1(z,0) = U = g z^3/(12 C0 D0) through z^12 (the boundary algebra x^2 = U x);
  (V2) F(z,0) = r0 rU with r0 = A_1(z,0), rU = A_1(z,0) + U B_1(z,0); their z^5 and z^6 coefficients;
  (V3) ord_z F(z,0): z^10 coefficient c k^2; at k = 0 the z^12 coefficient, factored (X89's P(0,g));
  (V4) at g = k = 0: B_j(z,0) proportional to B_1(z,0) through z^12 (j = 2,4,7), A_j(z,0) = 0, and
       [h z^9] D_* = sum_j m_j([z^6 h]A_1 [z^3]B_j - [z^6 h]A_j [z^3]B_1), with D_* = 20 D_12 - 9 D_14 + 9 D_17.
Usage (repository root): swarm/sw run M165 swarm/M165/verify.py [all|vertex|certificates]"""
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "swarm" / "X89"))
sys.path.insert(0, str(ROOT / "swarm" / "M160" / "n0"))
import common  # noqa: E402,F401  (sets generators.OUT to M160's scratch; overridden below)
import generators  # noqa: E402

generators.OUT = Path("/tmp/claude-1000/s/846515430040/scratchpad/rows")
generators.OUT.mkdir(parents=True, exist_ok=True)

import sympy as sp  # noqa: E402

T0 = time.time()


def stamp():
    return f"[{time.time() - T0:.0f}s]"


def certificates():
    import verify9
    import state_ranks9
    import branch9
    import axis9
    generators.main()
    verify9.row_hashes()
    print("C1 rows done", stamp(), flush=True)
    state_ranks9.main()
    print("C2-C4 lifts, minors, local ranks done", stamp(), flush=True)
    for centre in ("u", "v"):
        branch9.verify(centre)
    print("C5 four-jets done", stamp(), flush=True)
    axis9.main()
    print("C7 axis layer done", stamp(), flush=True)
    verify9.guarded_collision()
    print("C6, C8 collision certificate done", stamp(), flush=True)
    print("Part 1 (M160 verify9 checks, rows 0-8) finished", stamp(), flush=True)


def vertex(pos):
    from radial import Radial
    from collision_faces import PARAMS
    W = 12
    r = Radial(W + 3, (1, 3), {}, PARAMS, position=pos, indices=(0, 3, 6, 1, 2, 4, 7), reparam=True)
    values, rem = r.solve()
    assert r.pivots == (0, 3, 6)
    names = r.ring.names()
    syms = sp.symbols(names)
    gi, ki = names.index("g"), names.index("k")
    s0, s1 = values[2]

    def layer(p, n, zmax=W, keep=lambda m: True):
        out = {}
        for m, c in p.terms():
            if int(m[1]) == n and int(m[0]) <= zmax and keep(m):
                term = sp.Rational(int(c.p), int(c.q))
                for sy, ex in zip(syms[2:], m[2:]):
                    term *= sy ** int(ex)
                out[int(m[0])] = out.get(int(m[0]), 0) + term
        return {k: sp.factor(sp.expand(v)) for k, v in sorted(out.items()) if sp.expand(v) != 0}

    k0 = lambda m: m[ki] == 0  # noqa: E731
    gk0 = lambda m: m[ki] == 0 and m[gi] == 0  # noqa: E731
    g, k = sp.symbols("g k")
    C0, D0 = pos[1], pos[2]
    U = g / (12 * C0 * D0)
    print(f"line {pos}: X89 radial engine, weights (1,3), all 13 profiles symbolic", stamp(), flush=True)
    # (V1)
    assert layer(s0, 0) == {}, layer(s0, 0)
    assert layer(s1, 0) == {3: U}, layer(s1, 0)
    print("(V1) s0(z,0) = 0 and s1(z,0) = U z^3, U =", U, "through z^12")
    # (V2)
    A1, B1 = rem[1]
    r0 = r.cut(A1, W)
    rU = r.cut(A1 + B1 * s1, W)
    F = r.cut(A1 * A1 + A1 * B1 * s1 - B1 * B1 * s0, W)
    assert layer(F, 0) == layer(r.cut(r0 * rU, W), 0)
    L0, LU = layer(r0, 0, 6), layer(rU, 0, 6)
    L0k, LUk = layer(r0, 0, 6, k0), layer(rU, 0, 6, k0)
    print("(V2) F(z,0) = r0*rU through z^12")
    print("     r0 = A_1(z,0)       :", L0)
    print("     rU = A_1 + U B_1    :", LU)
    assert set(L0) == set(LU) == {5, 6} and sp.simplify(L0[5] - LU[5]) == 0
    c5 = sp.simplify(L0[5] / k)
    assert c5.is_number and c5 != 0
    # (V3)
    LF = layer(F, 0)
    assert min(LF) == 10 and sp.simplify(LF[10] - c5 ** 2 * k ** 2) == 0
    LFk = layer(F, 0, W, k0)
    assert min(LFk) == 12
    prod = sp.factor(L0k[6] * LUk[6])
    assert sp.simplify(LFk[12] - prod) == 0
    print(f"(V3) [z^5] r0 = [z^5] rU = ({c5}) k;  F(z,0) = {LF[10]} z^10 + ...")
    print(f"     k = 0: [z^6] r0 = {L0k[6]}, [z^6] rU = {LUk[6]}, F(z,0) = {LFk[12]} z^12 + ...")
    # (V4)
    for j in (1, 2, 4, 7):
        assert layer(rem[j][0], 0, W, gk0) == {}, (j, "A_j(z,0) != 0 at g=k=0")
    b1 = layer(B1, 0, W, gk0)
    lam = {}
    for j in (2, 4, 7):
        bj = layer(rem[j][1], 0, W, gk0)
        assert set(bj) == set(b1)
        q = {m: sp.simplify(bj[m] / b1[m]) for m in b1}
        assert len(set(q.values())) == 1, (j, q)
        lam[j] = next(iter(q.values()))
    print("(V4) g=k=0: A_j(z,0) = 0 (j = 1,2,4,7); B_1(z,0) =", b1, "; B_j(z,0)/B_1(z,0) =", lam)
    mult = {2: 20, 4: -9, 7: 9}
    a6 = {j: layer(rem[j][0], 1, 6, gk0).get(6, 0) for j in (1, 2, 4, 7)}
    b3 = {j: layer(rem[j][1], 0, 3, gk0).get(3, 0) for j in (1, 2, 4, 7)}
    pred = sp.expand(sum(mu * (a6[1] * b3[j] - a6[j] * b3[1]) for j, mu in mult.items()))
    Ds = sum((r.cut(A1 * rem[j][1] - B1 * rem[j][0], W) * mu for j, mu in mult.items()), r.zero)
    Lh = layer(Ds, 1, 9, gk0)
    lowh = {m: v for m, v in Lh.items() if m < 9}
    assert lowh == {}, lowh
    assert pred.is_number and sp.simplify(Lh[9] - pred) == 0 and pred != 0
    print(f"     [h z^9] D_* = {Lh[9]} = sum_j m_j([z^6h]A_1[z^3]B_j - [z^6h]A_j[z^3]B_1); no h z^m, m < 9")
    print("     [z^6 h] A_j at g=k=0:", {j: str(v) for j, v in a6.items()})
    return LFk[12]


def vertices():
    guards = {}
    for pos in ((1, 3, 5), (1, 2, 3)):
        guards[pos] = vertex(pos)
    print("Part 2 (boundary factorization at q) finished", stamp(), flush=True)
    return guards


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("all", "certificates"):
        certificates()
    if what in ("all", "vertex"):
        vertices()
    print("All M165 checks finished", stamp(), flush=True)
