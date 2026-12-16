"""Find the consecutive cuts in HalfSplitTransfer from the original inputs.

From the checkout root, swarm/sw run X225 swarm/X225/cuts.py.
Only a guide to the cuts. Each block is checked again by Lean.
"""

from bisect import bisect_left
from pathlib import Path
import sys

sys.path[:0] = [str(Path.cwd()), "lean-pressure/gen"]
from quartic_basis import b, code
from swarm.X209.review.verify_half import poly


def merge(p, q):
    """The list merge in addP, preserving the input order even after recode."""
    out = []
    i = j = 0
    while i < len(p) and j < len(q):
        m, x = p[i]
        n, y = q[j]
        if m < n:
            out.append((m, x))
            i += 1
        elif m > n:
            out.append((n, y))
            j += 1
        else:
            if x + y:
                out.append((m, x + y))
            i += 1
            j += 1
    return out + p[i:] + q[j:]


def boundaries(terms):
    """Return lengths and estimated insertion costs between empty reductions."""
    parts = []
    acc = {}
    keys = []
    cost = last = 0
    for i, (m, c) in enumerate(reversed(terms), 1):
        m = b.red_code(m)
        k = bisect_left(keys, m)
        cost += k + 1
        if m not in acc:
            keys.insert(k, m)
        acc[m] = acc.get(m, 0) + c
        if not acc[m]:
            keys.pop(k)
            del acc[m]
        if not acc:
            parts.append((i - last, cost))
            last = i
            cost = 0
    assert not acc
    return list(reversed(parts))


def main():
    p = poly("Raw", "pC52")
    q = poly("QuotC52", "quotC52")
    j = poly("JetC52", "jetC52")
    face = {2: 1, 512: 1, 256**5: -2, 2 * 256**6: 1}
    diff = merge([(code(m), 48*c) for m, c in p.items()], [(m+20, -c) for m, c in j.items()])
    terms = merge(sorted(b.pmul(face, q).items()), diff)
    parts = boundaries(terms)
    lengths = []
    length = cost = 0
    for n, work in parts:
        if length and cost + work > 125000:
            lengths.append(length)
            length = cost = 0
        length += n
        cost += work
    lengths.append(length)
    print(len(terms), "merged terms,", len(parts), "individually empty blocks")
    print("Grouped lengths", lengths)
    assert lengths == [1533, 1885, 2318, 4338, 2544]


if __name__ == "__main__":
    main()
