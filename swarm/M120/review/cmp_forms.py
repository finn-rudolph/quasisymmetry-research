"""Compare two K_D bases (forms files, coefficients mod p) as subspaces: RREF over a common monomial order."""
import sys
P = 2147483647
def read(fn):
    rows = []
    for ln in open(fn):
        ln = ln.strip()
        if not ln:
            continue
        v = {}
        for term in ln.split(" + "):
            c, _, m = term.partition("*")
            v[m] = (v.get(m, 0) + int(c)) % P
        rows.append(v)
    return rows
def rref(rows, mons):
    M = [[r.get(m, 0) for m in mons] for r in rows]
    red, piv = [], []
    for v in M:
        for rv, c in zip(red, piv):
            if v[c]:
                f = v[c]; v = [(x - f * y) % P for x, y in zip(v, rv)]
        c = next((j for j, x in enumerate(v) if x), None)
        if c is None:
            continue
        inv = pow(v[c], -1, P); v = [x * inv % P for x in v]
        red = [[(x - rv[c] * y) % P for x, y in zip(rv, v)] if rv[c] else rv for rv in red]
        red.append(v); piv.append(c)
    order = sorted(range(len(red)), key=lambda i: piv[i])
    return [red[i] for i in order]
a, b = read(sys.argv[1]), read(sys.argv[2])
mons = sorted(set(m for r in a + b for m in r))
ra, rb = rref(a, mons), rref(b, mons)
print(f"{sys.argv[1]}: {len(a)} rows, rank {len(ra)}; {sys.argv[2]}: {len(b)} rows, rank {len(rb)}; "
      f"{'SAME SUBSPACE' if ra == rb else 'DIFFERENT'}")
