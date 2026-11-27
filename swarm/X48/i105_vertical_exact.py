# Last updated 2026-11-27 09:44 by X48
"""Exact vertical residue graphs over Z_(p)[h]/(4 h^2+1) with s inverted."""
import argparse
import hashlib
import pickle

from flint import fmpq, fmpq_mpoly_ctx, Ordering

from i105_exact import P, SCRATCH, data, g_coefficient, integral

VERTICAL_FREE = {
    1: ("e8_4", "e8_3", "e6_4"),
    3: ("e5_3", "e8_3", "e6_4"),
}


class Quadratic:
    def __init__(self, names):
        self.names = (*names, "is")
        self.ctx = fmpq_mpoly_ctx.get(self.names, Ordering.degrevlex)
        self.h = self.names.index("ph")
        self.s = self.names.index("ps")
        self.ix = (self.h, self.s, len(self.names)-1)
        self.v = dict(zip(self.names, self.ctx.gens()))
        self.zero = self.ctx.constant(0)
        self.one = self.ctx.constant(1)

    def norm(self, f):
        out = {}
        for key, c in f.to_dict().items():
            m = list(key)
            quotient, m[self.h] = divmod(m[self.h], 2)
            exp = m[self.s] - m[-1]
            m[self.s], m[-1] = max(exp,0), max(-exp,0)
            e = tuple(m)
            out[e] = out.get(e,0) + c*fmpq(-1,4)**quotient
        return self.ctx.from_dict({m:c for m,c in out.items() if c})

    def inv(self, f):
        if not f or len(f)>2:
            return None
        i, j, k = self.ix
        data = f.to_dict()
        exp = {m[j]-m[k] for m in data}
        if len(exp) != 1 or any(d for m in data for t,d in enumerate(m) if t not in self.ix):
            return None
        (power,) = exp
        a, b = fmpq(0), fmpq(0)
        for m,c in data.items():
            if m[i] == 1:
                b = c
            else:
                assert not m[i]
                a = c
        q = a*a + b*b/4
        if not q or not (int(q.p)%P and int(q.q)%P):
            return None
        scale = self.v["is"]**power if power >= 0 else self.v["ps"]**(-power)
        return scale*(a-b*self.v["ph"])/q


def graph(ring, rows, free, protected):
    ns = ring.names
    xs = [i for i, n in enumerate(ns) if n not in {*free, *protected, "ph","ps","is"}]
    f = rows.copy()
    result = []
    while xs:
        pivot = next(((i,j,q) for i,r in sorted(enumerate(f),key=lambda t:len(t[1]))
                      for j in xs if r.degrees()[j] == 1
                      and (q := ring.inv(r.derivative(j))) is not None), None)
        if pivot is None:
            break
        i,j,a = pivot
        assert ring.norm(a*f[i].derivative(j)) == 1
        expr = ring.norm(-a*(f[i]-ring.v[ns[j]]*f[i].derivative(j)))
        assert integral(expr)
        repl = list(ring.ctx.gens())
        repl[j] = expr
        f = [ring.norm(r.compose(*repl)) if r.degrees()[j]>0 else r
             for k,r in enumerate(f) if k!=i]
        f = list(filter(bool, f))
        xs.remove(j)
        result.append((j,expr))
    print("eliminated",len(result),"remaining unknowns",[ns[j] for j in xs],
          "remaining equations",[(len(f0),f0.total_degree()) for f0 in f],flush=True)
    if f or xs:
        print("remaining dependencies", [[n for n,d in zip(ns, f1.degrees()) if d>0] for f1 in f],flush=True)
        return None
    ret = list(ring.ctx.gens())
    remaining = set(xs)
    for j, val in reversed(result):
        assert all(i not in remaining or d<=0 for i,d in enumerate(val.degrees())) if val else True
        ret[j] = ring.norm(val.compose(*ret))
    assert all(not ring.norm(f.compose(*ret)) for f in rows)
    return ret


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("case",type=int,choices=[1,3])
    ap.add_argument("branch",choices=["U","P5"])
    args=ap.parse_args()
    src,_,rows,kap,p5,w2=data()
    old=tuple(src.names())
    ring=Quadratic([n for n in old if n!="pg"])
    i=old.index("e3_3")
    j=old.index("pg")
    def red(f):
        out = {}
        for e,c in f.to_dict().items():
            assert not e[j]
            m=list(e)
            power=m[i]
            m[i]=0
            m.pop(j)
            key=(*m,0)
            out[key]=out.get(key,0)+c*fmpq(args.case,8)**power
        return ring.norm(ring.ctx.from_dict(out))
    fs=[red(g_coefficient(f,0,src)) for f in rows]
    fs += [red(kap),red(w2),ring.v["U"] if args.branch=="U" else red(p5)]
    vals=graph(ring,list(filter(bool,fs)),VERTICAL_FREE[args.case],["e3_3"])
    if vals is None:
        raise SystemExit(3)
    vals[ring.names.index("e3_3")]=ring.ctx.constant(fmpq(args.case,8))
    print("exact graph coordinates",VERTICAL_FREE[args.case],flush=True)
    for name,val in zip(ring.names,vals):
        print(name,"=",val,flush=True)
    print("U and P5 on graph",vals[ring.names.index("U")],ring.norm(red(p5).compose(*vals)),flush=True)
    path = SCRATCH/f"i105_v_q{args.case}_{args.branch}.pkl"
    with path.open("wb") as out:
        pickle.dump((ring.names, [f.to_dict() for f in vals]), out)
    print("graph cache sha256", hashlib.sha256(path.read_bytes()).hexdigest(), flush=True)


if __name__=="__main__":
    main()
