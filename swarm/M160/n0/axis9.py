"""X89 axis_layer.py (Sec. 5, g = k = 0: the section h = x = 0 at q) with rows 0-8 only."""
from collections import defaultdict
from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx
from common import SUB
from generators import DEGREES, UNITS, data, own


def main():
    remaining = [p for p in own.PROF if p not in ("omF", "lFG")]
    coeff = fmpq_mpoly_ctx.get(("t", "c", "d", *remaining))
    mat, rhs = {}, {}
    for i in SUB:
        dg = DEGREES[i]
        row = [fmpq(0) for _ in range(3)]
        hpart = defaultdict(fmpq)
        for (t, c, d, a, u, v, e, *p), co in data(i):
            hp = dg-(a+u+v+2*e)
            prof = dict(zip(own.PROF, p))
            co *= 4**prof.pop("omF")
            l = prof.pop("lFG")
            co *= (-2)**l
            prof["omG"] += l
            if hp == 0 and not any(prof.values()):
                if u+v+e == 1:
                    row[0] += v*co
                    row[1] += e*co
                if u+v+e == 2:
                    row[2] += (-1)**v*co
            if hp == 1 and u+v+e == 0:
                ex = (t-UNITS[i//3]+4, c-1+4, d-1+4, *(prof[p] for p in remaining))
                assert min(ex) >= 0
                hpart[ex] += co
        mat[i] = row
        rhs[i] = coeff.from_dict(dict(hpart))
    piv = [0, 3, 6]
    inv = fmpq_mat([mat[i] for i in piv]).inv()
    tangent = [-sum((inv[i, j]*rhs[k] for j, k in enumerate(piv)), coeff.constant(0)) for i in range(3)]
    for i in SUB:
        assert not rhs[i]+sum((p*v for p, v in zip(mat[i], tangent)), coeff.constant(0))
    print(f"g=k=0: all {len(SUB)} constant first-h remainders (rows {list(SUB)}) vanish on the boundary point")
    print("normalization (tcd)^4; derivatives of (v0,e0,s0)", *[str(p) for p in tangent])


if __name__ == "__main__":
    main()
