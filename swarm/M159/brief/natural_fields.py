"""M159 brief: are the first-order fields of the depth-2/3 layers at p_v, p_u natural? Exact over Q at rational
positions. Tests whether the target -P_k (mod I0 + m^5) lies in the image of small natural families of h-preserving
point-fixing fields (chart v = 1 resp. u = 1, local (a, s, eta, h); E = a d_a + s d_s + 2 eta d_eta + h d_h):
  T  (affine velocity translations): h d_a, h d_s, h d_eta... no: h d_a, h d_s, h E (the chart velocity), h^2 d_eta
  L  (linear maps of (a,u,v) fixing the point, eta -> eta + quadratic, eta scaling): a d_a, s d_a, a d_s, s d_s,
     a E, s E, eta d_eta, a^2 d_eta, a s d_eta, s^2 d_eta
  and reports the coefficients when the target is in the span (unique if the images are independent).
Usage: natural_fields.py <rowdir>
"""
import sys
from pathlib import Path

from flint import fmpq, fmpq_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from fields import PROF, Quot, deriv, load, local  # noqa: E402

N = 4


def mono(**kw):
    return tuple(kw.get(k, 0) for k in ("a", "s", "e", "h"))


def E(m):  # (mono) * Euler field
    return {0: {tuple(x + y for x, y in zip(m, (1, 0, 0, 0))): 1}, 1: {tuple(x + y for x, y in zip(m, (0, 1, 0, 0))): 1},
            2: {tuple(x + y for x, y in zip(m, (0, 0, 1, 0))): 2}, 3: {tuple(x + y for x, y in zip(m, (0, 0, 0, 1))): 1}}


def simple(j, m):
    return {j: {m: 1}}


T = {"h d_a": simple(0, mono(h=1)), "h d_s": simple(1, mono(h=1)), "h E": E(mono(h=1)), "h^2 d_eta": simple(2, mono(h=2))}
L = {"a d_a": simple(0, mono(a=1)), "s d_a": simple(0, mono(s=1)), "a d_s": simple(1, mono(a=1)),
     "s d_s": simple(1, mono(s=1)), "a E": E(mono(a=1)), "s E": E(mono(s=1)), "eta d_eta": simple(2, mono(e=1)),
     "a^2 d_eta": simple(2, mono(a=2)), "as d_eta": simple(2, mono(a=1, s=1)), "s^2 d_eta": simple(2, mono(s=2))}


def apply(field, f):
    out = {}
    for j, coef in field.items():
        df = deriv(f, j)
        for m, x in df.items():
            for n, y in coef.items():
                k = tuple(p + q for p, q in zip(m, n))
                if sum(k) <= N:
                    out[k] = out.get(k, fmpq(0)) + x * y
    return out


def image(field, P0, Q):
    v = []
    for f in P0:
        v += Q.red(apply(field, f))
    return v


def span_solve(vecs, tgt):
    n = len(vecs)
    M = fmpq_mat(len(tgt), n + 1)
    for c, v in enumerate(vecs):
        for r, x in enumerate(v):
            if x != 0:
                M[r, c] = x
    for r, x in enumerate(tgt):
        if x != 0:
            M[r, n] = x
    R, rk = M.rref()
    sol = [fmpq(0)] * n
    pivs = []
    for r in range(rk):
        piv = next(c for c in range(n + 1) if R[r, c] != 0)
        if piv == n:
            return None, None
        pivs.append(piv)
        sol[piv] = R[r, n]
    return sol, len(pivs)


if __name__ == "__main__":
    rows = [load(sys.argv[1], i) for i in range(24)]
    unit = lambda name: [1 if p == name else 0 for p in PROF]
    for centre in ("v", "u"):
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
            layers = {"hF": hF, "omG": omG, "g": c1, "depth3@omF=4": at4}
            for fam_name, fam in (("T", T), ("T+L", {**T, **L})):
                names = list(fam)
                vecs = [image(fam[k], P0, Q) for k in names]
                res = []
                for lab, lay in layers.items():
                    tgt = []
                    for f in lay:
                        tgt += [-x for x in Q.red(f)]
                    sol, rk = span_solve(vecs, tgt)
                    if sol is None:
                        res.append(f"{lab}: no")
                    else:
                        res.append(f"{lab}: yes [" + ", ".join(f"{c} {n}" for c, n in zip(sol, names) if c != 0) + "]")
                rk_all = fmpq_mat([[x for x in v] for v in vecs]).rank() if vecs else 0
                print(f"p_{centre} {pos} family {fam_name} ({len(names)} fields, image rank {rk_all}): " + "; ".join(res), flush=True)
