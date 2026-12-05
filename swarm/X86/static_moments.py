"""A raw polynomial identity, before restriction to any rates or accelerations."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "X84"))
from stationary_chart import table
from flint import fmpq_mpoly_ctx


def main(engine):
    names = tuple(f"{x}{j}" for x in "cd" for j in range(8))
    ctx = fmpq_mpoly_ctx.get(names)
    g = dict(zip(names, ctx.gens()))
    def diff(p):
        return sum((p.derivative(f"{x}{j}")*g[f"{x}{j+1}"] for x in "cd" for j in range(7)), ctx.constant(0))
    def row(k):
        out = ctx.constant(0)
        for h, _, a, fac, coeff in table(engine, k):
            if h or a:
                continue
            term = ctx.constant(coeff)
            for name, exp in fac:
                if name in g:
                    base = g[name]
                else:
                    j = name[1:] or "0"
                    base = g["c"+j]+(1 if name[0]=="s" else -1)*g["d"+j]
                    assert name[0] in "sy"
                term *= base**exp
            out += term
        return out
    C, H, W = [row(k) for k in ("C3","H30","W31")]
    M = g["c1"]*g["d1"]
    assert 3*H + 2*diff(diff(C)) == 32*diff(diff(M))
    assert W - diff(diff(diff(C))) == -32*diff(diff(diff(M)))
    assert 3*diff(H) + W + diff(diff(diff(C))) == 0
    print("Static: 3 H30 + 2 C3'' = 32 (c' d')''.  W31 - C3''' = -32 (c' d')'''.")
    print("3 H30' + W31 + C3''' is identically zero in the unconstrained jet ring.")
    print("complete")


if __name__ == "__main__":
    main(sys.argv[1])
