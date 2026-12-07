"""M159 referee addendum: do the first-order classes of the depth-2/3 layers at p_v, p_u have SHORT representatives?
The brief writer's normal form (support on the 25 earliest independent fields) is a basis expansion in a
25-dimensional quotient: a generic class has ~25 terms in it whatever its nature. Here, mod p at a random general
position: the minimum number of monomial fields m*d_j (m in m, deg <= 4, xi(h) in (h); 242 fields) whose
orbit-tangent images span the class, searched exhaustively up to 3 fields; and whether the class lies in the span
of the position derivatives d_t P0, d_c P0, d_d P0 of the state limit, alone or with 1-2 monomial fields.
Layers per unit profile as in the brief writer's fields.py: hF, omG (depth 2), g-part of depth 3, depth 3 at omF=4.
Usage: sparse_fields.py <dir with rows.pkl> [centre v|u] [prime-index]"""
import pickle
import random
import sys
from collections import defaultdict

import numpy as np
from flint import nmod_mat

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import ref_check as RC  # noqa: E402

P = 2147483629  # prime < 2^31 (numpy int64 products safe)


def local_pos_deriv(rows, centre, pos, p, var):
    """depth-0 part of d/d(var) of each row at pos (var in 0,1,2 = t,c,d), local form, mod p."""
    t0, c0, d0 = pos
    inv = lambda x: pow(x, p - 2, p)
    pw = lambda x, e: pow(x, e, p) if e >= 0 else pow(inv(x), -e, p)
    out = []
    for i, R in enumerate(rows):
        D = defaultdict(int)
        for ex, (n, dd) in R.items():
            if RC.depth(i, ex) != 0 or ex[var] == 0:
                continue
            a, u, v, e = ex[3:7]
            h = RC.dnom(i) - (a + u + v + 2 * e)
            m = (a, u if centre == "v" else v, e, h)
            if sum(m) > RC.N:
                continue
            ee = list(ex[:3])
            coef = ee[var]
            ee[var] -= 1
            val = n % p * inv(dd % p) % p * (coef % p) % p * pw(t0, ee[0]) % p * pw(c0, ee[1]) % p * pw(d0, ee[2]) % p
            D[m] = (D[m] + val) % p
        out.append({m: x for m, x in D.items() if x})
    return out


def main():
    with open(sys.argv[1] + "/rows.pkl", "rb") as f:
        rows = pickle.load(f)
    centre = sys.argv[2] if len(sys.argv) > 2 else "v"
    p = P
    rng = random.Random(31337)
    q = lambda: rng.randint(2, p - 2)
    pos = (q(), q(), q())
    unit = lambda nm: [1 if x == nm else 0 for x in RC.PROF]
    base = RC.local(rows, centre, pos, [0] * 13, p)
    P0 = [l.get(0, {}) for l in base]
    Q = RC.Quot(P0, p)
    V, labels = RC.vf_images(P0, Q, p, True)
    hF = [l.get(2, {}) for l in RC.local(rows, centre, pos, unit("hF"), p)]
    omG = [l.get(2, {}) for l in RC.local(rows, centre, pos, unit("omG"), p)]
    c0 = [l.get(3, {}) for l in base]
    w1 = [l.get(3, {}) for l in RC.local(rows, centre, pos, unit("omF"), p)]
    c1 = [RC.add(w1[i], {m: (-x) % p for m, x in c0[i].items()}, p=p) for i in range(24)]
    at4 = [RC.add(c0[i], {m: 4 * x % p for m, x in c1[i].items()}, p=p) for i in range(24)]
    pd = [local_pos_deriv(rows, centre, pos, p, k) for k in range(3)]
    vec = lambda fs: [x for f in fs for x in Q.red(f)]
    A = np.array(V, dtype=np.int64) % p                 # 242 x 408
    # basis of the image: rref of A^T restricted
    M = nmod_mat(A.shape[0], A.shape[1], p)
    for r in range(A.shape[0]):
        for c in range(A.shape[1]):
            if A[r, c]:
                M[r, c] = int(A[r, c])
    rk = M.rank()
    # choose 408-coordinates: pivot columns of rref(A)
    R, _ = M.rref()
    cols = []
    for r in range(rk):
        cols.append(next(c for c in range(A.shape[1]) if int(R[r, c])))
    # coordinates: restrict every vector to the pivot columns (an injective map on the image, rank rk)
    sub = lambda y: np.array([y[c] for c in cols], dtype=np.int64) % p
    C = np.array([sub(list(A[r])) for r in range(A.shape[0])], dtype=np.int64)
    print(f"p_{centre}: orbit tangent rank {rk}; {len(labels)} fields; position {pos}", flush=True)

    def in_image(y):
        Mx = nmod_mat(A.shape[0] + 1, A.shape[1], p)
        for r in range(A.shape[0]):
            for c in range(A.shape[1]):
                if A[r, c]:
                    Mx[r, c] = int(A[r, c])
        for c, x in enumerate(y):
            if x:
                Mx[A.shape[0], c] = x
        return Mx.rank() == rk

    inv = lambda x: pow(int(x), p - 2, p)

    def elim(Y, v):
        """remove direction v from rows of Y (and v's pivot coordinate)"""
        k = int(np.nonzero(v)[0][0])
        lam = (Y[..., k] * inv(v[k])) % p
        return (Y - (lam[..., None] * v) % p) % p

    def name(j):
        jj, al = labels[j]
        return "*".join(f"{'aseh'[k]}{e if e > 1 else ''}" for k, e in enumerate(al) if e) + "*d_" + ("a", "s", "eta", "h")[jj]

    def min_support(t, maxk=3):
        if not t.any():
            return 0, []
        nz = [j for j in range(len(C)) if C[j].any()]
        # singles
        for j in nz:
            if np.linalg.matrix_rank(np.zeros(1)) == 0:
                pass
        def parallel(T, Cs):
            k = int(np.nonzero(T)[0][0])
            lam = (Cs[:, k] * inv(T[k])) % p
            return np.where(((Cs - (lam[:, None] * T) % p) % p).any(axis=1) | (lam == 0), False, True)
        Cn = C[nz]
        hits = parallel(t, Cn)
        if hits.any():
            return 1, [[name(nz[i])] for i in np.nonzero(hits)[0][:3]]
        if maxk < 2:
            return None, []
        found = []
        for a in range(len(nz)):
            va = Cn[a]
            t1 = elim(t, va)
            if not t1.any():
                continue
            rest = elim(Cn[a + 1:], va)
            h = parallel(t1, rest)
            for i in np.nonzero(h)[0][:2]:
                found.append([name(nz[a]), name(nz[a + 1 + i])])
            if len(found) >= 3:
                break
        if found:
            return 2, found
        if maxk < 3:
            return None, []
        for a in range(len(nz)):
            va = Cn[a]
            t1 = elim(t, va)
            R1 = elim(Cn, va)
            for b in range(a + 1, len(nz)):
                vb = R1[b]
                if not vb.any():
                    continue
                t2 = elim(t1, vb)
                if not t2.any():
                    continue
                rest = elim(R1[b + 1:], vb)
                h = parallel(t2, rest)
                for i in np.nonzero(h)[0][:1]:
                    found.append([name(nz[a]), name(nz[b]), name(nz[b + 1 + i])])
                if len(found) >= 3:
                    return 3, found
        if found:
            return 3, found
        if maxk < 4:
            return None, []
        for a in range(len(nz)):
            t1 = elim(t, Cn[a])
            R1 = elim(Cn, Cn[a])
            for b in range(a + 1, len(nz)):
                if not R1[b].any():
                    continue
                t2 = elim(t1, R1[b])
                R2 = elim(R1, R1[b])
                for c in range(b + 1, len(nz)):
                    if not R2[c].any():
                        continue
                    t3 = elim(t2, R2[c])
                    if not t3.any():
                        continue
                    rest = elim(R2[c + 1:], R2[c])
                    h = parallel(t3, rest)
                    for i in np.nonzero(h)[0][:1]:
                        return 4, [[name(nz[a]), name(nz[b]), name(nz[c]), name(nz[c + 1 + i])]]
        return None, []

    nzc = [j for j in range(len(C)) if C[j].any()]
    rr = random.Random(5)
    for kk in (2, 3, 4):
        pick = rr.sample(nzc, kk)
        tt = sum(C[j] * rr.randint(1, 1000) for j in pick) % p
        got = min_support(tt, 4)
        print(f"   self-test: random class from {kk} fields -> found {got[0]} (fields with nonzero image: {len(nzc)})", flush=True)
    posd = [sub(vec(pd[k])) if in_image(vec(pd[k])) else None for k in range(3)]
    print(f"   position derivatives d_t P0, d_c P0, d_d P0 in the orbit tangent: {[x is not None for x in posd]}", flush=True)
    for lab, lay in (("hF", hF), ("omG", omG), ("g-part depth 3", c1), ("depth 3 at omF=4", at4)):
        y = vec(lay)
        if not in_image(y):
            print(f"   {lab}: NOT first-order trivial", flush=True)
            continue
        t = sub(y)
        k, ex = min_support(t, 4)
        print(f"   {lab}: min # monomial fields <= 4? {k if k else '> 4'}; examples {ex[:3]}", flush=True)
        # span of position derivatives (+ up to 1 field)
        if all(x is not None for x in posd):
            Pm = nmod_mat(4, len(t), p)
            for r, x in enumerate(posd + [t]):
                for c, val in enumerate(x):
                    if val:
                        Pm[r, c] = int(val)
            r3 = nmod_mat(3, len(t), p)
            for r, x in enumerate(posd):
                for c, val in enumerate(x):
                    if val:
                        r3[r, c] = int(val)
            print(f"      in span of the position derivatives of I0: {Pm.rank() == r3.rank()} (their rank {r3.rank()})", flush=True)


if __name__ == "__main__":
    main()
