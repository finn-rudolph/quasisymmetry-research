"""A test of changing the four-row algebraicity interface before taking the weighted cut."""
from swarm.X250.section import rates, ctx, mons
from flint import fmpq_mpoly, nmod_mat
from pathlib import Path
import json
import traceback


def prepare():
    forms = json.loads(Path("swarm/X151/principal_rows.txt").read_text())
    x, p, y, a, b, s = ctx.gens()
    R, J = (fmpq_mpoly(forms[t], ctx) for t in ("Q3", "C43"))
    dJ=sum((q*J.derivative(i) for i,q in enumerate(rates)),ctx.constant(0))/2
    return [R,J,dJ+2*a*J]


def cut(x):
    X, p, y, a, b, s = ctx.gens()
    out = x.compose(X, p, y, a, X+y, s)
    assert out and out.degrees()[4] == 0
    return {m[:4]+m[5:]: c for m, c in out.to_dict().items()}


def chain(start, last):
    out = {}
    z = start
    for j in range(last+1):
        H = cut(z)
        ds = {sum(m)+m[-1] for m in H}
        assert len(ds) == 1
        w = ds.pop()
        out[w] = H
        if j != last:
            z = sum((q*z.derivative(i) for i, q in enumerate(rates)), ctx.constant(0))
    return out


def matrix(data, d, prime):
    ix = {v: i for i, v in enumerate(mons(d))}
    blocks = [(list(mons(d-w)), h) for ch in data for w, h in ch.items() if w <= d]
    m, n = sum(len(A) for A, h in blocks), len(ix)
    if m < n-8:
        return (m, n, "at least "+str(n-m))
    Z = nmod_mat(m, n, prime)
    j = 0
    for A, h in blocks:
        vals = [(x, int(t.p)*pow(int(t.q), -1, prime) % prime) for x, t in h.items()]
        for a in A:
            for x, t in vals:
                Z[j, ix[tuple(i+k for i, k in zip(x, a))]] = t
            j += 1
    assert j == m
    return m, n, n-Z.rank()


def test():
    R, J, wJ = prepare()
    q, n, a = [chain(f, 3) for f in [R,J,wJ]]
    for prime in [65521, 65519]:
        print("Prime", prime)
        for tag, data, d, goal in [("quartic+derivative",[q,a],13,(1501,1344,8)),
                                   ("quartic+weight5",[q,n],12,(1161,1036,8))]:
            control=matrix(data,d-1,prime)
            print("smaller weight (modular only)",tag,d-1,control,flush=True)
            out=matrix(data,d,prime)
            print("weight",tag,d,"rows, columns, corank",out,flush=True)
            assert out==goal
    print("PASS")


if __name__=="__main__":
    try:test()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

