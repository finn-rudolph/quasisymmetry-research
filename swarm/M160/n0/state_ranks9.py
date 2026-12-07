"""X89 state_ranks.py with the row set as a parameter: rows 0-8 and the five lifts of lifts9.json.

Exact integer minors (indices in state_minors9.json) bound the corrected closed fibre J_0 at (C0,D0) = (3,5), (2,3)
by length 42; exact rational ranks give the local lengths of I_0 (rows 0-8 only) at p_u, p_v (n = 4) and q (n = 5).
Discovery (--find-minors) selects indices mod 65521; the check is the nonzero integer determinant."""
import json

from common import HERE, SUB
from flint import fmpq_mpoly_ctx, nmod_mat
from generators import chart
from lifts import sources, corrected
from state_ranks import macaulay, integer_matrix, certify_minor

LIFTS = HERE / "lifts9.json"
MINORS = HERE / "state_minors9.json"
# (ring, degree, wanted rank): 581 monomials of weighted degree 10 (rank 560: HF <= 21; at degree 9 the rank is
# only 362 mod 65521, against 399 for X89's 24 rows); 161 and 203 monomials after a = -u-v (spanned).
PLAN = (("full", 10, 560), ("hyper", 10, 161), ("hyper", 11, 203))


def modrank(fs, weights, n):
    rows, N = macaulay(fs, weights, n, True)
    p = 65521
    M = nmod_mat(len(rows), N, p)
    for i, row in enumerate(rows):
        for j, c in row.items():
            M[i, j] = c % p
    return M.rank(), N, len(rows)


def main(discover=False):
    witnesses = [None]*len(PLAN) if discover else json.loads(MINORS.read_text())
    rels = json.loads(LIFTS.read_text())
    for r in rels:
        assert {e[0] for e in r} <= set(SUB)
    for pos in ((1, 3, 5), (1, 2, 3)):
        bs, fs = sources(pos)
        allrows = [fs[i] for i in SUB]+[corrected(r, bs, fs) for r in rels]
        print("direction", pos, "rows", list(SUB), "lift sizes", list(map(len, rels)), flush=True)
        R = fmpq_mpoly_ctx.get(("u", "v", "e", "h"))
        u, v, e, h = R.gens()
        hyper = [f.compose(-u-v, u, v, e, h, ctx=R) for f in allrows]
        for k, (ring, n, wanted) in enumerate(PLAN):
            fsk, w = (allrows, (1, 1, 1, 2, 1)) if ring == "full" else (hyper, (1, 1, 2, 1))
            if discover:
                print("  mod 65521: degree", n, ring, "rank, columns, rows", modrank(fsk, w, n), flush=True)
            witnesses[k] = certify_minor(fsk, w, n, wanted, witnesses[k])
        for centre, n in (("u", 4), ("v", 4), ("a", 5)):
            loc = chart([fs[i] for i in SUB], centre)
            hh = loc[0].context().gen(3)
            assert loc[0].context().names()[3] == "h"
            dims = []
            for j in range(4):
                rows, N = macaulay(loc+([hh**j] if j else []), (1, 1, 1, 1), n, False)
                dims.append(N-integer_matrix(rows, N).rank())
            print("centre", centre, "columns", N, "dimensions (whole, mod h, h^2, h^3)", dims, flush=True)
            assert dims == ([9, 2, 4, 6] if centre == "a" else [17, 10, 16, 17])
    if discover:
        MINORS.write_text(json.dumps(witnesses, indent=None)+"\n")


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--find-minors", action="store_true")
    main(ap.parse_args().find_minors)
