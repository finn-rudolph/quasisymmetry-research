"""Sub-referee B: reduce the k_jets.py constraints by the scaling d=t/g, b=u/g, dl=m g/N and E1_0
(g^2 = N e(t,m,N)), then test the unit ideal in Q[t,u,m,N] with t, m, N nonzero (NOT saturating by t+1).
Then separately the slice t = -1.
"""
import sys
import traceback
import sympy as sp
from qslib import singular


def main():
    N, g, dl, b, d = sp.symbols("N g dl b d")
    t, u, m = sp.symbols("t u m")
    loc = {"N": N, "g": g, "dl": dl, "b": b, "d": d}
    polys = [sp.sympify(l.strip().replace("^", "**"), locals=loc) for l in open("swarm/X314/review/B/k_jets_polys.txt")
             if l.strip()]
    e = m**2 * t**2 + (1 + N) * (t + 1)**2
    out = []
    for i, p in enumerate(polys):
        q = sp.expand(sp.numer(sp.together(p.subs({d: t / g, b: u / g, dl: m * g / N}))))
        P = sp.Poly(q, g)
        red = 0
        for (k,), c in P.terms():
            red += c * (N * e)**(k // 2) * g**(k % 2)
        red = sp.expand(red)
        Pr = sp.Poly(red, g)
        if Pr.degree() > 0:
            # odd part must then vanish separately; keep both parts
            even = Pr.coeff_monomial(1)
            odd = Pr.coeff_monomial(g)
            print(f"poly {i}: odd part present; splitting (even, odd) as two conditions is NOT valid; keep with g")
            out.append(("g", red))
        else:
            f = sp.factor(red)
            print(f"poly {i}: reduced, factors:", [ (str(fa)[:60], ex) for fa, ex in sp.factor_list(red)[1]][:6])
            out.append(("", red))
    if any(tag == "g" for tag, _ in out):
        print("g survives; stopping")
        sys.exit(3)
    names = [str(sp.expand(r)).replace("**", "^") for _, r in out]
    # the first one (E1_0) must have become 0
    print("E1_0 after reduction is zero:", sp.expand(out[0][1]) == 0)
    gens = [s for s, (_, r) in zip(names, out) if sp.expand(r) != 0]
    for label, extra, var in [("t,m,N nonzero", "w*t*m*N-1", "(w,t,u,m,N)"),
                              ("t=-1, m,N nonzero", "w*m*N-1", "(w,t,u,m,N)")]:
        lines = [f"ring r = 0, {var}, dp; short = 0;", "option(redSB);"]
        g2 = list(gens) + [extra]
        if label.startswith("t=-1"):
            g2 = g2 + ["t+1"]
        lines.append("ideal I = " + ",\n".join(g2) + ";")
        lines.append("ideal G = std(I);")
        lines.append(singular.emit("n", "size(G)"))
        lines.append(singular.emit("G1", "string(G[1])"))
        run = singular.run("\n".join(lines), timeout=500, max_rss_gb=1.5, cores="7")
        if not run.ok:
            print(label, ": NO ANSWER:", run.reason)
            continue
        print(label, ": size(G) =", run.values["n"], " G[1] =", run.values["G1"][:80], "|", run.summary(),
              flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        print("stopped with no answer")
        sys.exit(3)
