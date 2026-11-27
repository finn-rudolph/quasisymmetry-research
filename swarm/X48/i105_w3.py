# Last updated 2026-11-27 09:44 by X48
"""Read the next W coefficient from the actual Cartesian potential jet."""
from i105_exact import FREE, Laurent, P, SCRATCH
from i105_order2 import load_normal
from i105_geometry import primitive, read_polys
from flint import fmpq_mpoly_ctx, Ordering
from rows_q import Symbol, residual, gradient_component as d
from wzero import inner, truncated_product


def W3():
    levels = {i: Symbol(i) for i in range(3, 7)}
    names = [f"e{i}_{j}" for i, t in levels.items() for j in range(len(t.fc))]
    names += ["ph", "ps"]
    ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
    v = dict(zip(names, ctx.gens()))
    h, s = v["ph"], v["ps"]
    B = {2: [{(0,1,0):h,(0,0,1):1}, {(1,0,0):h}, {(1,0,0):1}]}
    u = {2: [{(0,1,0):h,(0,0,1):1}, {(1,0,0):2*s-h}, {(1,0,0):-1}]}
    for i, sym in levels.items():
        ch, u[i] = sym.solve(residual(i, B, u), [v[f"e{i}_{j}"] for j in range(len(sym.fc))])
        B[i] = [d(ch, a) for a in range(3)]
    field = [{(0,0,0): int(i == 2)} for i in range(3)]
    for b in B.values():
        for f, layer in zip(field, b):
            f.update(layer)
    Fd = [d(inner(field, field, 5), i) for i in range(3)]
    Gd = [d(inner(field, Fd, 4), i) for i in range(3)]
    cross = []
    for i in range(3):
        j, k = (i+1)%3, (i+2)%3
        f = truncated_product(Fd[j], Gd[k], 3)
        for m, c in truncated_product(Fd[k], Gd[j], 3).items():
            f[m] = f.get(m, 0) - c
        cross.append(f)
    W = inner(field, cross, 3)
    return names, W


def main():
    names, w = W3()
    ring = Laurent(FREE)
    ns, graph, *_ = load_normal(ring)
    m = dict(zip(ns, graph))
    m["e6_2"] = ring.zero
    x = [m[n] for n in names]
    coeffs = [ring.evaluate(w[i, 0, 0], x) for i in range(4)]
    assert not any(coeffs[:3])
    print("W3 on F with e6_2=0:", coeffs[3], flush=True)
    if w[3,0,0].derivative(names.index("e6_2")):
        print("W3 coefficient of e6_2 before graph restriction:",
              w[3,0,0].derivative(names.index("e6_2")), flush=True)
    if not coeffs[3]:
        return
    fp = Laurent(FREE, P)
    minors = read_polys("i105_rank.pkl", fp)
    gcd = None
    for f in minors.values():
        f = primitive(f, fp)
        gcd = f if gcd is None else f.gcd(gcd)
    w3 = primitive(fp.reduce(coeffs[3]), fp)
    print("W3 cleared factor sizes", [len(f) for f, _ in w3.factor()[1]])
    print("gcd(W3, rank gcd) terms", len(w3.gcd(gcd)), "rank gcd terms", len(gcd), flush=True)


if __name__ == "__main__":
    main()
