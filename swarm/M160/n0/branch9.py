"""X89 branch_rank.py (Sec. 3, symbolic four-jets over Q(t,c,d, 13 profiles)) with rows 0-8 only.
Row 0 (6H03) is the eta pivot as in X89; the other eight rows are multiplied out and row-reduced."""
from collections import defaultdict

from common import SUB
import branch_rank as B
from generators import DEGREES, UNITS, data


def original(centre):
    fs = []
    for i in SUB:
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


def verify(centre):
    assert SUB[0] == 0
    fs = B.remove_eta(original(centre))
    print("centre", centre, "implicit eta verified,", len(fs), "remaining rows", flush=True)
    for power in (0, 1, 2, 3):
        extra = [{(0, 0, power): B.ONE}] if power else []
        pivots = B.echelon([*extra, *fs])
        standard = sorted(set(B.monomials(3, B.CUTOFF))-set(pivots), key=B.order)
        print("extra h power", power, "rank", len(pivots), "dimension", len(standard),
              "standard exponents", standard, flush=True)
        assert len(standard) == {0: 17, 1: 10, 2: 16, 3: 17}[power]


if __name__ == "__main__":
    for c in ("u", "v"):
        verify(c)
