"""M328. n- and T-exponent pattern of residual monomials in the unknowns (to find weights)."""
import sys, pickle
d = pickle.load(open(sys.argv[1], "rb")); names = d["vars"]
ti, ni, hi = names.index("T"), names.index("n"), names.index("h")
unk = sorted({v for l, q in d["res"] for m in q for v, e in zip(names, m) if e and v not in ("T", "n", "h")}, key=names.index)
for l, q in d["res"]:
    pat = {}
    for m in q:
        k = tuple(m[names.index(v)] for v in unk)
        pat.setdefault(k, set()).add((m[ni] - m[hi], m[ti] % 2))
    print(l, unk, {k: sorted(v) for k, v in sorted(pat.items())})
