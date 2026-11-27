# Last updated 2026-11-27 09:44 by X48
"""Measure the transverse modular ranks on the extra residue sheets."""
import random
from flint import nmod_mat, nmod_mpoly_ctx, Ordering
from i105_exact import P, data, g_coefficient
from m40_red import reduce_ff


def main():
    source, _, rows, kap, p5, w2 = data()
    names = tuple(source.names())
    dst = nmod_mpoly_ctx.get(names, P, Ordering.degrevlex)
    v = dict(zip(names, dst.gens()))
    def reduce(f):
        return dst.from_dict({m:int(c.p)*pow(int(c.q), -1, P)%P
                              for m,c in f.to_dict().items()})
    s0 = [reduce(g_coefficient(f,0,source)) for f in rows]
    s1 = [reduce(g_coefficient(f,1,source)) for f in rows]
    lows = [n for n in names if n not in {"ph","pg","ps"}]
    jac = [[f.derivative(names.index(n)) for n in lows + ["ph", "ps"]] for f in s0]
    cuts = [reduce(kap), reduce(w2)]
    rng = random.Random(48)
    for h in [20612,44909]:
        for d in [57331,40951]:
            for s in [7,11]:
                for branch in ["U","P5"]:
                    fixed = {"ph":h,"pg":0,"ps":s,"e3_3":d}
                    images = [dst.constant(fixed[n]) if n in fixed else v[n] for n in names]
                    eqs = [f.compose(*images) for f in s0+cuts+[v["U"] if branch=="U" else reduce(p5)]]
                    r = reduce_ff(eqs,dst,units=(),param_pivots=False,verbose=False)
                    if r["polys"]:
                        print("not a complete affine slice",h,d,s,branch,len(r["polys"]),flush=True)
                        continue
                    elim = {n for n,_,_ in r["elim"]}
                    frees = [n for n in lows if n not in elim and n not in fixed]
                    ranks = []
                    for _ in range(3):
                        point = fixed | {n:rng.randrange(P) for n in frees}
                        def ev(f):
                            f = f.compose(*[dst.constant(point.get(n,0)) for n in names])
                            return int(f.coefficient(0)) if f else 0
                        for n,a,b in reversed(r["elim"]):
                            point[n] = ev(a)*pow(ev(b), -1, P)%P
                        assert not any(ev(f) for f in eqs)
                        j = [[ev(f) for f in row] for row in jac]
                        b = [ev(f) for f in s1]
                        ranks.append(tuple(nmod_mat(m,P).rank() for m in
                            [[row[:-2] for row in j], j, [row+[a] for row,a in zip(j,b)]]))
                    print("vertical",h,d,s,branch,"free",frees,"ranks (J,Jhs,[Jhs|S1])",ranks,
                          flush=True)


if __name__ == "__main__":
    main()
