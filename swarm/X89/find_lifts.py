"""Find short homogeneous relations on the universal velocity boundary, following X78."""
import json
from collections import defaultdict
from math import gcd, lcm

from flint import fmpz_mat
from generators import DEGREES,HERE
from lifts import sources,corrected


def monomials(n):
    for e in range(n//2+1):
        for a in range(n-2*e+1):
            for u in range(n-2*e-a+1):
                yield (a,u,n-2*e-a-u,e)


def kernel(boundary,n):
    cols=[(i,(*m,g)) for i in range(24) if n>=DEGREES[i]
          for m in monomials(n-DEGREES[i]) for g in (0,1)]
    lines=defaultdict(dict)
    for j,(i,m) in enumerate(cols):
        for e,c in boundary[i].terms():
            key=tuple(int(a)+b for a,b in zip(e,m))
            lines[key][j]=c
    A=fmpz_mat(len(lines),len(cols))
    for i,line in enumerate(lines.values()):
        den=lcm(*(int(v.q) for v in line.values()))
        for j,v in line.items():
            A[i,j]=(den//int(v.q))*int(v.p)
    K,dim=A.nullspace()
    assert (A*K).is_zero()
    print("degree",n,"matrix",A.nrows(),A.ncols(),"kernel",dim,flush=True)
    for j in range(dim):
        k=[int(K[i,j]) for i in range(len(cols))]
        common=gcd(*k)
        yield [[i,*m,c//common] for (i,m),c in zip(cols,k) if c]


def main():
    bs,fs=sources()
    rels=[]
    for n in range(6,9):
        for rel in kernel(bs,n):
            if corrected(rel,bs,fs):
                rels.append(rel)
    rels.sort(key=lambda r:(len(r),max(abs(x[-1]).bit_length() for x in r),r))
    dest=HERE/"scratch"/"candidate_lifts.json"
    dest.write_text(json.dumps(rels))
    print("nonzero corrections",len(rels),"shortest",list(map(len,rels[:20])),flush=True)


if __name__=="__main__":
    main()
