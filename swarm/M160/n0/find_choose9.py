"""Boundary syzygies of rows 0-8 only (X89 find_lifts.py with the row set as a parameter), then a greedy choice
(X89 choose_lifts.py, scoring mod 32003, discovery only) of lifts making the corrected closed fibre J_0 of length 42
at both directions (C0,D0) = (3,5), (2,3). Writes lifts9.json; every later check is exact and independent of this."""
import json
from collections import defaultdict
from math import gcd, lcm

from common import HERE, SUB
from flint import fmpz_mat, fmpq_mpoly_ctx
from qslib import singular
from generators import DEGREES
from lifts import sources, corrected


def monomials(n):
    for e in range(n//2+1):
        for a in range(n-2*e+1):
            for u in range(n-2*e-a+1):
                yield (a, u, n-2*e-a-u, e)


def kernel(boundary, n):
    cols = [(i, (*m, g)) for i in SUB if n >= DEGREES[i] for m in monomials(n-DEGREES[i]) for g in (0, 1)]
    lines = defaultdict(dict)
    for j, (i, m) in enumerate(cols):
        for e, c in boundary[i].terms():
            key = tuple(int(a)+b for a, b in zip(e, m))
            lines[key][j] = c
    A = fmpz_mat(len(lines), len(cols))
    for r, line in enumerate(lines.values()):
        den = lcm(*(int(v.q) for v in line.values()))
        for j, v in line.items():
            A[r, j] = (den//int(v.q))*int(v.p)
    K, dim = A.nullspace()
    assert (A*K).is_zero()
    print("degree", n, "matrix", A.nrows(), A.ncols(), "kernel", dim, flush=True)
    for j in range(dim):
        k = [int(K[i, j]) for i in range(len(cols))]
        g = gcd(*k)
        yield [[i, *m, c//g] for (i, m), c in zip(cols, k) if c]


def cover(f):
    R = fmpq_mpoly_ctx.get(("a", "u", "v", "w", "h"))
    return R.from_dict({(a, u, v, 2*e, h): c*2**int(e) for (a, u, v, e, h), c in f.terms()})


SCORE = """
proc score(ideal B) {
    bigintvec num=hilb(B,2);
    int d=dim(B);
    int i;
    bigint v=0;
    for(i=1;i<=size(num);i++) {
        if(d==2) {v=v+num[i]*(42-i);}
        if(d==1) {v=v+num[i];}
    }
    return(v);
}
"""


def choose(rels, pos, preselected=()):
    b, s = sources(pos)
    equations = [cover(s[i]) for i in SUB]
    lifts = [cover(corrected(r, b, s)) for r in rels]
    names = lifts[0].context().names()
    pre = ",".join(str(j+1) for j in preselected) or "0"
    src = [singular.ring(32003, names), singular.ideal(equations, names, char=32003),
           singular.ideal(lifts, names, char=32003, name="L"), SCORE, f"""
intvec pre = {pre};
ideal B=std(I);
int j;
for(j=1;j<=size(pre);j++){{ if(pre[j]>0){{ B=std(B+ideal(L[pre[j]])); }} }}
ideal C;
bigint old=score(B); bigint val;
string use="";
for(j=1;j<=size(L);j++){{
    if(old==42){{break;}}
    if(reduce(L[j],B)!=0){{
        C=std(B+ideal(L[j])); val=score(C);
        if(val<old){{use=use+string(j-1)+","+string(val)+"|"; B=C; old=val;}}
    }}
}}
""", singular.emit("selected", "use"), singular.emit("score", "old"), singular.emit("dim", "dim(B)")]
    result = singular.run("\n".join(src), timeout=600, max_rss_gb=1.5, cores="8-11")
    print(pos, result.summary(), flush=True)
    if not result.ok:
        print(result.error_lines[:5], result.reason)
        raise SystemExit(3)
    print(result.values, flush=True)
    return [int(item.split(",")[0]) for item in result.values["selected"].split("|") if item], result.values


if __name__ == "__main__":
    import sys
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    bs, fs = sources()
    rels = []
    for n in range(min(DEGREES[i] for i in SUB)+1, top+1):
        for rel in kernel(bs, n):
            if corrected(rel, bs, fs):
                rels.append(rel)
    rels.sort(key=lambda r: (len(r), max(abs(x[-1]).bit_length() for x in r), r))
    print("rows", SUB, "degrees", [DEGREES[i] for i in SUB], "nonzero corrections", len(rels),
          "sizes", list(map(len, rels)), flush=True)
    (HERE.parent / "scratch" / "candidate_lifts9.json").write_text(json.dumps(rels))
    use = []
    for pos in [(1, 3, 5), (1, 2, 3)]:
        sel, vals = choose(rels, pos, use)
        assert vals["score"] == "42" and vals["dim"] == "1", vals
        use += [j for j in sel if j not in use]
    use = sorted(use)
    print("use", use, "sizes", [len(rels[i]) for i in use], flush=True)
    for pos in [(1, 3, 5), (1, 2, 3)]:
        sel, vals = choose([rels[i] for i in use], pos)
        print("check with the selection only", pos, vals, flush=True)
    (HERE / "lifts9.json").write_text(json.dumps([rels[i] for i in use]))
