"""M160 first test, part D': X89's symbolic four-jet echelon (branch_rank.py, over Q(t,c,d, 13 profiles)) with a
subset of the rows. Row 0 (6H03) is the eta pivot as in X89. Usage: test1d.py <subset> <centre>."""
import sys
import time
from collections import defaultdict
import common
from common import SUBSETS
import branch_rank as B
from generators import DEGREES, UNITS, data


def original_sub(centre, sub):
    fs = []
    for i in sub:
        deg = DEGREES[i]
        terms = defaultdict(dict)
        for (t, c, d, a, u, v, e, *prof), co in data(i):
            h = deg-a-u-v-2*e
            loc = (a, u if centre == "v" else v, h, e)
            if sum(loc) > B.CUTOFF:
                continue
            scale = 4*(sum(loc)+h-1)
            pos = (t-UNITS[i//3]+scale, c-1+scale, d-1+scale)
            assert min(pos) >= 0 and sum(loc) > 0, (i, loc, pos)
            coeff = (*pos, *prof)
            terms[loc][coeff] = terms[loc].get(coeff, 0)+co
        fs.append({m: B.R.from_dict(cs) for m, cs in terms.items() if any(cs.values())})
    return fs


if __name__ == "__main__":
    sub = SUBSETS[sys.argv[1]]
    centre = sys.argv[2]
    assert sub[0] == 0
    t0 = time.time()
    fs = B.remove_eta(original_sub(centre, sub))
    print("subset", sys.argv[1], "centre", centre, "implicit eta verified,", len(fs), "remaining rows", flush=True)
    for power in (0, 1, 2, 3):
        extra = [{(0, 0, power): B.ONE}] if power else []
        pivots = B.echelon([*extra, *fs])
        standard = sorted(set(B.monomials(3, B.CUTOFF))-set(pivots), key=B.order)
        print("extra h power", power, "rank", len(pivots), "dimension", len(standard),
              f"({time.time()-t0:.0f} s)", flush=True)
