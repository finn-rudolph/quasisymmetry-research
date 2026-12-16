"""Cross-check X152 evaluate on arbitrary jets against Scaled.Check through six.

Uses the same input polynomials as coefficients.py. No pivots or exceptional
value substitutions, all nonconstant jet slots from order two on independent.
"""
from functools import lru_cache

from coefficients import FreeHarm, source

N = 7


def check(case):
    a = FreeHarm(case, source(), N-1, True)
    r, rows = source()
    g, n, ni, t, J, E = a.get("g n h T J E")
    # Lex order puts g first. Eliminate g, then use the quartic for t.
    a.rules[:0] = [g-t*t, a.sub(a.poly, g=t*t)]
    # Fifteen otherwise unused variables after substituting the profiles.
    names = "a3 b3 c3 d3 x y b20 b11 b02 c30 c21 c12 c03 e40 e31"
    assert not any(a.diff(p, name) for name in names.split()
                   for tab in a.maps.values() for p in tab.values())
    unknown = a.get(names)
    a.U.extend(unknown[:5])
    a.V.extend(unknown[5:10])
    a.X.extend(unknown[10:])
    raw = [a.evaluate(j) for j in range(N)]

    def const(c):
        return [c*a.one]+[a.z]*(N-1)

    def add(*parts):
        return [sum(col, a.z) for col in zip(*parts)]

    def scale(c, z):
        return [a.red(c*v) for v in z]

    def mul(p, q):
        return [a.red(sum((p[i]*q[j-i] for i in range(j+1) if p[i] and q[j-i]), a.z))
                for j in range(N)]

    def power(p, k):
        acc = const(1)
        for _ in range(k):
            acc = mul(acc, p)
        return acc

    def D(z):
        return [a.red(-J*n*j*v) for j, v in enumerate(z)]

    def shift(z, k):
        return ([a.z]*k+z)[:N]

    def equal(key, left, right):
        for j in range(N):
            diff = a.red(left[j]-right[j])
            assert not diff, (key, j, len(diff), str(diff)[:360])
        print(case, key, "checked all coefficients", flush=True)

    def expected(key):
        return [a.sub(q[key], F=n**4) for q in raw]

    one = const(1)
    rec = one
    for _ in range(6):
        rec = add(one, mul(rec, add(one, scale(-1, a.U))))
    equal("inverse", mul(rec, a.U), one)
    Z = scale(n*t*a.G, rec)
    h = shift(Z, 1)
    x = scale(-J*n, a.X)
    y = scale(t, mul(a.V, rec))
    P = add(const(J*n), mul(D(a.U), rec))
    p = add(P, x)
    equal("link", add(D(Z), mul(P, Z)), scale(J*n, Z))
    ric = add(D(x), scale(-1, mul(x, x)), const(-n*n), scale(n*n, power(h, 4)),
              scale(-2*n, mul(y, h)))
    equal("ric", ric, scale(-n*n, expected("R")))
    aa, bb = a.hcoef
    shape = add(one, scale(ni**2, power(x, 2)), power(h, 4))
    H = scale(n**2, add(power(mul(p, h), 2), power(y, 2), const(-aa), scale(-bb, shape)))
    equal("H", H, mul(power(Z, 2), expected("H")))

    slot = dict(n=const(n), h=const(ni), X=x)
    slot.update({s: const(q) for s, q in a.params.items()})
    slot.update(I2=const(a.g["W"]*ni), I4=const(a.g["I"]*ni))
    weight = dict(k=1, L=-1)
    pi, yi = p, y
    for i in range(7):
        slot["P"+str(i)] = pi
        slot["T"+str(i)] = yi
        weight["T"+str(i)] = 1
        pi = D(pi)
        yi = add(D(yi), mul(P, yi))
    for m, u, co, si in [(1, a.A, "a", "b"), (2, a.B, "c", "d"),
                          (3, 2*g*a.B/3, "c3", "d3")]:
        lead = scale(u*ni, power(Z, m))
        tail = shift(scale(E**m, lead), 2*m)
        slot[co] = scale(J, add(lead, scale(-1, tail)))
        slot[si] = add(lead, tail)
        weight[co] = weight[si] = m
    slot["inv"] = h

    @lru_cache(None)
    def monomial(key):
        if not key:
            return one
        return mul(monomial(key[:-1]), slot[key[-1]])

    for label, row in rows.items():
        d = 3 if label == "C" else 2
        total = const(0)
        for mon, c in row.to_dict().items():
            factors = [s for s, e in zip(r.names, mon) for _ in range(int(e))]
            loss = d-sum(weight.get(s, 0) for s in factors)
            assert loss >= 0
            key = tuple(sorted([s for s in factors if s not in ("k", "L")]+["inv"]*loss))
            total = add(total, scale(c, monomial(key)))
        rhs = mul(power(Z, d), expected(label))
        equal(label, total, scale(ni, rhs) if label == "C" else rhs)


if __name__ == "__main__":
    for case in (3, 1):
        check(case)
