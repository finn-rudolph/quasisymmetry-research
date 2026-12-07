"""M159 brief (follow-up to REVIEW Next step 1): the first-order coordinate fields of the depth-2 and depth-3 layers at
p_v, p_u, exactly over Q at rational positions, in a canonical normal form modulo the stabiliser.

Setting as the referee's ref_check/flow_check: local coordinates x = (a, s, eta, h) at p_centre, four-jets (70
monomials), I0 = depth-0 part (state limit) at the same position, V = span of the multiples of I0 mod m^5. A field
xi = sum_j c_j d_j with c_j in m (degree <= 4) and xi(h) in (h). The field psi_k removes the layer P_k to first order:
psi_k(P0_i) = -P_k,i mod V for all 24 rows (then F(x + z^k psi_k) has no z^k term mod I0 + m^5).
Canonical normal form: fields ordered by (degree of c, direction, monomial); the solution uses only the earliest
independent fields (rref pivots), all later ones 0. So psi is unique once the order is fixed; two orders are reported.
Layers: depth 2 is linear in (hF, omG); depth 3 is c0 + omF c1 = (c0 + 4 c1) + g c1, g = omF - 4.
Usage: fields.py <rowdir> [centre v|u]
"""
import sys
from collections import defaultdict
from itertools import product
from pathlib import Path

from flint import fmpq, fmpq_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from radial_jets import DEG, PROF, depth, load  # noqa: E402

N = 4
COLS = sorted((e for e in product(range(N + 1), repeat=4) if sum(e) <= N), key=lambda e: (sum(e), e))
IDX = {m: j for j, m in enumerate(COLS)}
VN = ("a", "s", "eta", "h")


def local(rows, centre, pos, prof):
    t, c, d = (fmpq(x) for x in pos)
    out = []
    for i, R in enumerate(rows):
        D = defaultdict(lambda: defaultdict(lambda: fmpq(0)))
        for ex, n, den in R:
            a, u, v, e = ex[3:7]
            h = DEG[i] - (a + u + v + 2 * e)
            m = (a, u if centre == "v" else v, e, h)
            if sum(m) > N:
                continue
            val = fmpq(n, den) * t ** ex[0] * c ** ex[1] * d ** ex[2]
            for k, x in enumerate(ex[7:]):
                if x:
                    val *= fmpq(prof[k]) ** x
            if val != 0:
                D[depth(i, ex)][m] += val
        out.append({dp: {m: x for m, x in f.items() if x != 0} for dp, f in D.items()})
    return out


def mult(f, al):
    return {tuple(x + y for x, y in zip(m, al)): v for m, v in f.items() if sum(m) + sum(al) <= N}


def deriv(f, j):
    o = {}
    for m, x in f.items():
        if m[j]:
            mm = list(m)
            mm[j] -= 1
            o[tuple(mm)] = x * m[j]
    return o


class Quot:
    def __init__(self, fs):
        vecs = []
        for f in fs:
            if not f:
                continue
            o = min(sum(m) for m in f)
            for al in COLS:
                if sum(al) + o <= N:
                    g = mult(f, al)
                    if g:
                        vecs.append(g)
        M = fmpq_mat(len(vecs), len(COLS))
        for r, g in enumerate(vecs):
            for m, v in g.items():
                M[r, IDX[m]] = v
        R, rk = M.rref()
        self.rows = []
        for r in range(rk):
            row = [R[r, c] for c in range(len(COLS))]
            piv = next(c for c, x in enumerate(row) if x != 0)
            self.rows.append((piv, row))
        pivs = {p for p, _ in self.rows}
        self.free = [c for c in range(len(COLS)) if c not in pivs]

    def red(self, f):
        vec = [fmpq(0)] * len(COLS)
        for m, x in f.items():
            vec[IDX[m]] += x
        for pc, row in self.rows:
            x = vec[pc]
            if x != 0:
                for c in range(pc, len(COLS)):
                    if row[c] != 0:
                        vec[c] -= x * row[c]
        return [vec[c] for c in self.free]


def fields(order):
    out = []
    for j in order:
        for al in COLS:
            if sum(al) == 0 or (j == 3 and al[3] == 0):
                continue
            out.append((j, al))
    return sorted(out, key=lambda f: (sum(f[1]), order.index(f[0]), f[1]))


def name(field):
    j, al = field
    mono = "*".join(f"{VN[k]}^{e}" if e > 1 else VN[k] for k, e in enumerate(al) if e)
    return f"{mono} d_{VN[j]}"


def solve(P0, Q, layers, order):
    fl = fields(order)
    imgs = []
    for j, al in fl:
        vec = []
        for f in P0:
            vec += Q.red(mult(deriv(f, j), al))
        imgs.append(vec)
    nrow = len(imgs[0])
    out = {}
    for lab, lay in layers.items():
        tgt = []
        for f in lay:
            tgt += [-x for x in Q.red(f)]
        M = fmpq_mat(nrow, len(fl) + 1)
        for c, vec in enumerate(imgs):
            for r, x in enumerate(vec):
                if x != 0:
                    M[r, c] = x
        for r, x in enumerate(tgt):
            if x != 0:
                M[r, len(fl)] = x
        R, rk = M.rref()
        psi = []
        pivots = []
        ok = True
        for r in range(rk):
            piv = next(c for c in range(len(fl) + 1) if R[r, c] != 0)
            if piv == len(fl):
                ok = False
                break
            pivots.append(fl[piv])
            if R[r, len(fl)] != 0:
                psi.append((fl[piv], R[r, len(fl)]))
        out[lab] = (ok, psi, pivots)
    return out


if __name__ == "__main__":
    rows = [load(sys.argv[1], i) for i in range(24)]
    centres = [sys.argv[2]] if len(sys.argv) > 2 else ["v", "u"]
    unit = lambda name: [1 if p == name else 0 for p in PROF]
    for centre in centres:
        for pos in ((1, 3, 5), (1, 2, 3), (2, 3, 7)):
            base = local(rows, centre, pos, [0] * 13)
            P0 = [l.get(0, {}) for l in base]
            Q = Quot(P0)
            hF = [l.get(2, {}) for l in local(rows, centre, pos, unit("hF"))]
            omG = [l.get(2, {}) for l in local(rows, centre, pos, unit("omG"))]
            c0 = [l.get(3, {}) for l in base]
            w1 = [l.get(3, {}) for l in local(rows, centre, pos, unit("omF"))]
            c1 = [{m: w1[i].get(m, 0) - c0[i].get(m, 0) for m in set(w1[i]) | set(c0[i])} for i in range(24)]
            at4 = [{m: c0[i].get(m, 0) + 4 * c1[i].get(m, 0) for m in set(c0[i]) | set(c1[i])} for i in range(24)]
            layers = {"hF (depth 2)": hF, "omG (depth 2)": omG, "g = omF-4 (depth 3)": c1,
                      "depth 3 at omF=4": at4}
            for order in ((2, 0, 1, 3), (3, 2, 1, 0)):
                res = solve(P0, Q, layers, order)
                piv = next(iter(res.values()))[2]
                print(f"p_{centre} position {pos} direction order {[VN[j] for j in order]}: "
                      f"{len(piv)} pivot fields of the orbit tangent, of degrees "
                      f"{sorted(sum(f[1]) for f in piv)}", flush=True)
                for lab, (ok, psi, _) in res.items():
                    txt = " + ".join(f"({c})*{name(f)}" for f, c in psi) or "0"
                    print(f"   {lab}: first-order trivial {ok}; {len(psi)} terms: {txt}", flush=True)
