"""Construct higher invariant-shear compatibility polynomials at fixed a,d.

Six independent parameters (f3,V0,f4,S1,V1,S2) remain. Through W8 every
equation has been solved; for higher N the unsolved closure terms are output.
The new coefficients are eliminated using the constant fresh-data columns from
design.md. All equations stay polynomial on a fixed nondegenerate Hessian.
"""

import argparse
import json
import time
from fractions import Fraction as Q
from math import comb
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx, nmod_mpoly_ctx

from design import Poly, design, extend, mon


NAMES = ["f3", "v0", "f4", "s1", "v1", "s2"]


def columns(m, a, d):
    """Homogeneous W and closure columns of the two fresh modes."""
    N = m+1
    k = (N-2)//2
    h = {(N-j, j): Q((-1)**(j//2)*comb(N, j)) for j in range(0, N+1, 2)}
    pp = {}
    for j in range(0, N-1, 2):
        i = N-2-j
        rhs = -(2 if N%2 else 1)*comb(k, j//2)*a**(k-j//2)*d**(j//2)/2**k
        pp[i, j+2] = (rhs-(i+2)*(i+1)*pp.get((i+2, j), 0))/((j+2)*(j+1))
    def curl(w):
        return {j-1: 2*i*j*v for (i, j), v in w.items() if i and j}
    return h, pp, curl(h), curl(pp)


def polys(n, a, d, cast, gens, reporter, slope_factor=1, shear_coordinates=False,
          verify_slots=True):
    """Propagate the complete finite-parameter normal form through W_n."""
    Poly.degree = n+2
    Poly.scalar = staticmethod(cast)
    zero = cast(0)
    W = mon(a/2, 2)+mon(d/2, 0, 2)
    A = Poly()
    Z = mon(1, 1)
    S = [zero]*(n//2+2)
    V = [zero]*(n//2+2)
    S[0] = cast(-a-d)
    init = dict(zip([(2, "f"), (2, "p"), (3, "f"), (3, "p"), (4, "p"), (5, "p")], gens))
    heads = {m: init[m,"p"] for m in range(2,6)} if shear_coordinates else {}
    for m in heads:
        init[m,"p"] = zero
    output = []
    for m in range(2, n):
        Poly.degree = m+1
        started = time.time()
        f, prof = init.get((m, "f"), zero), init.get((m, "p"), zero)
        W, A, Z, S, V, rem = extend(W, A, Z, S, V, m, f, prof, zero, slope_factor)
        wh, wp, h, p = columns(m, a, d)
        # Unknown h_m comes in the first slot only.
        slots = {j: rem.get((m-1-j, j), zero) for j in range(1, m, 2)}
        u, v = zero, zero
        if m in heads:
            first = slots[1]+heads[m]*cast(d*m*(m-1))
            if m <= 3:
                v = -first*cast(1/p[1])
            else:
                den = h[1]*p[3]-h[3]*p[1]
                u = (-first*cast(p[3])+slots[3]*cast(p[1]))*cast(1/den)
                v = (first*cast(h[3])-slots[3]*cast(h[1]))*cast(1/den)
        elif m in (4, 5):
            u = -slots[3]*cast(1/h[3])
        elif m >= 6:
            den = h[3]*p[5]-h[5]*p[3]
            u = (-slots[3]*cast(p[5])+slots[5]*cast(p[3]))*cast(1/den)
            v = (slots[3]*cast(h[5])-slots[5]*cast(h[3]))*cast(1/den)
        for (i, j), w in wh.items():
            W += mon(cast(w)*u, i, j)
        for (i, j), w in wp.items():
            W += mon(cast(w)*v, i, j)
        if m % 2:
            S[(m-1)//2] += v
        else:
            V[(m-2)//2] += v
        hh = -(slots[1]+u*cast(h[1])+v*cast(p[1]))*cast(1/(d*m*(m-1)))
        if m in heads and verify_slots:
            assert not (hh-heads[m])
        Z += mon(hh, m)
        defects = []
        for j in slots:
            value = slots[j]+u*cast(h.get(j,0))+v*cast(p.get(j,0))
            if j == 1:
                value += hh*cast(d*m*(m-1))
            if j <= 5:
                if verify_slots:
                    assert not value
            else:
                defects.append((m, j, value))
        output += defects
        reporter(m, defects, time.time()-started)
    return output


def setup(names, p):
    ctx = nmod_mpoly_ctx.get(tuple(names), p) if p else fmpq_mpoly_ctx.get(tuple(names))
    def cast(t):
        if hasattr(t, "context"):
            return t
        t = Q(t)
        if p:
            return ctx.constant(t.numerator*pow(t.denominator, -1, p)%p)
        return ctx.constant(t.numerator)/t.denominator
    return cast, ctx.gens()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=13)
    ap.add_argument("--a", default="1")
    ap.add_argument("--d", default="2")
    ap.add_argument("--prime", type=int, default=40009, help="0 for exact characteristic zero")
    ap.add_argument("--msolve-input")
    ap.add_argument("--guards", choices=["none","all"], default="all")
    ap.add_argument("--shear-coordinates", action="store_true")
    args = ap.parse_args()
    a, d, p = Q(args.a), Q(args.d), args.prime
    checkdata = design(args.n, a, d)[-1]
    names = ["f3", "h2", "f4", "h3", "h4", "h5"] if args.shear_coordinates else NAMES
    cast, gens = setup(names, p)
    if args.shear_coordinates:
        pt = [0,Q(checkdata[0]["h"]),0,Q(checkdata[1]["h"]),Q(checkdata[2]["h"]),Q(checkdata[3]["h"])]
        refpoint = {k: (Q(v).numerator*pow(Q(v).denominator,-1,p)%p if p else fmpq(Q(v).numerator,Q(v).denominator))
                    for k,v in zip(names,pt)}
    else:
        refpoint = dict(zip(names, [0,-1,0,0,0,0]))
    def report(m, eq, sec):
        summary = []
        for mm, j, value in eq:
            res = Q(checkdata[m-2]["residual"].get(str((m-1-j,j)), "0"))
            assert value.subs(refpoint)==cast(res)
            summary.append(dict(y=j, terms=len(value), degrees=list(map(int, value.degrees())),
                                total=int(value.total_degree())))
        print(json.dumps(dict(m=m, defects=summary, elapsed=round(sec,3))), flush=True)
    defects = polys(args.n, a, d, cast, gens, report, shear_coordinates=args.shear_coordinates)
    if args.msolve_input:
        from qslib.msolve import write_input
        eqs = [r.to_dict() for _, _, r in defects]
        if args.shear_coordinates and args.guards == "all":
            raise ValueError("the h2 parameter is a shear rather than V0; choose --guards none")
        guards = [{(0,1,0,0,0,0): 1}] if args.guards == "all" else []
        write_input(Path(args.msolve_input), eqs, p, variables=names,
                    guards=guards, guard_weight=4)
    print("PASS")


if __name__ == "__main__":
    main()
