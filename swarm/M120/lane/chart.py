"""M120: the chart (sigma, beta) of the stage-15 (ii-a) system, and its restriction to a line beta = const.

From the 29 selected equations at a = 0 (sysgen.raw29): b = beta*g; every z-odd unknown v (i_k, b_k, t_k1) is written
g*v; each equation is divided by its lowest power of g (the remaining powers are even: checked) and p = sigma = g^2.
Then i2..i6 are eliminated linearly in Singular (pivots: non-zero constants times powers of p; checked there).
Real jets with g != 0 are exactly the real zeros with p = g^2 > 0; we only use p != 0.

line_system(beta) -> (names, polys): polys are {exponent tuple: Fraction}; names include 'p' (and 'B' = beta when
beta is None: the whole plane, B a variable).  Cached in swarm/M120/scratch/lane/.

Usage: swarm/sw run M120 swarm/M120/lane/chart.py BETA       (prints the shape)
"""
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sysgen  # noqa: E402
from sysgen import verify, SCR  # noqa: E402

GREEDY = r"""
proc trim(poly f)
{
    if(f==0){return(f);}
    poly d=gcd(f,units);
    while(deg(d)>0){f=f/d;d=gcd(f,units);}
    return(f/leadcoef(f));
}
proc plug(poly f,poly v,poly n,poly d)
{
    matrix cc=coeffs(f,v);
    poly h;
    for(int i=1;i<=nrows(cc);i++){h=h+cc[i,1]*n^(i-1)*d^(nrows(cc)-i);}
    return(trim(h));
}
proc findPivot(ideal J,poly v)
{
    int i,pos,best;
    poly f,p;
    for(i=1;i<=ncols(J);i++){
        f=J[i];p=diff(f,v);
        if(p!=0 && diff(p,v)==0 && deg(trim(p))==0){
            if(pos==0 || size(f)<best){pos=i;best=size(f);}
        }
    }
    return(pos);
}
proc elimAt(ideal J,poly v,int pos)
{
    poly f=J[pos];poly p=diff(f,v);
    poly n=p*v-f;
    ideal K;
    for(int i=1;i<=ncols(J);i++){
        if(J[i]!=0 && i!=pos){K[ncols(K)+1]=plug(J[i],v,n,p);}
    }
    return(simplify(K,2));
}
"""


def to_str(f, names):
    out = []
    for m, c in f.items():
        c = Fraction(c)
        s = f"{c.numerator}/{c.denominator}" if c.denominator != 1 else f"{c.numerator}"
        out.append(s + "".join(f"*{n}^{e}" for n, e in zip(names, m) if e))
    return "+".join(out).replace("+-", "-")


def scaled_raw(beta):
    """The 29 equations in the chart: names (p first, then B if beta is None, then the unknowns), list of dicts."""
    groups, names0 = sysgen.raw29()
    ib, ig = names0.index("b"), names0.index("g")
    unk = [n for n in names0 if n not in ("b", "g")]
    idx = [names0.index(n) for n in unk]
    oddu = [int(n[0] in "ibt") for n in unk]
    plane = beta is None
    names = ["p"] + (["B"] if plane else []) + unk
    polys = []
    for d in sorted(groups):
        for e in groups[d]:
            f = sysgen.parse(e, names0)
            terms = []
            for m, c in f.items():
                eb = m[ib]
                ue = tuple(m[i] for i in idx)
                gexp = m[ig] + eb + sum(o * x for o, x in zip(oddu, ue))
                if not plane:
                    c = c * Fraction(beta) ** eb
                if c:
                    terms.append((gexp, eb, ue, c))
            low = min(t[0] for t in terms)
            h = {}
            for gexp, eb, ue, c in terms:
                if (gexp - low) % 2:
                    raise ValueError("parity")
                key = ((gexp - low) // 2,) + ((eb,) if plane else ()) + ue
                h[key] = h.get(key, 0) + c
            polys.append({m: c for m, c in h.items() if c})
    return names, polys


def line_system(beta, eliminate=("i2", "i3", "i4", "i5", "i6")):
    tag = "plane" if beta is None else "line_" + str(Fraction(beta)).replace("/", "o")
    cache = SCR / f"chart_{tag}.json"
    if cache.exists():
        d = json.loads(cache.read_text())
        return d["names"], [{tuple(m): Fraction(c) for m, c in f} for f in d["polys"]]
    names, polys = scaled_raw(beta)
    code = [f"ring R=0,({','.join(names)}),dp; short=0; poly units=p;", GREEDY,
            "ideal I=" + ",\n".join(to_str(f, names) for f in polys) + ";", "I=simplify(I,2);", "int pos;"]
    for v in eliminate:
        code += [f"pos=findPivot(I,{v});",
                 f'if(pos==0){{ERROR("AX-CHECK-FAILED no pivot {v}");}}',
                 f'print("ELIM {v} pivot "+string(diff(I[pos],{v})));',
                 f"I=elimAt(I,{v},pos);"]
    code += ['for(int k=1;k<=ncols(I);k++){print("F "+string(I[k]));}', 'print("AX-DONE");']
    out = verify.singular("\n".join(code))
    for s in out:
        if s.startswith("ELIM "):
            print(" ", s, flush=True)
    left = [n for n in names if n not in eliminate]
    res = [verify.parse_polynomial(s[2:], names) for s in out if s.startswith("F ")]
    keep = [i for i, n in enumerate(names) if n in left]
    res2 = []
    for f in res:
        assert all(m[i] == 0 for m in f for i, n in enumerate(names) if n in eliminate)
        res2.append({tuple(m[i] for i in keep): c for m, c in f.items()})
    cache.write_text(json.dumps({"names": left, "polys": [[[list(m), str(c)] for m, c in f.items()] for f in res2]}))
    return left, res2


if __name__ == "__main__":
    beta = None if sys.argv[1] == "plane" else sys.argv[1]
    names, polys = line_system(beta)
    print("names", names)
    for f in polys:
        print(len(f), "terms; total degree", max(sum(m) for m in f), "; degree in p", max(m[0] for m in f))
