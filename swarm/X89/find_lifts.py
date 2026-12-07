"""Find short homogeneous relations on the universal velocity boundary, following X78."""
import json
from collections import defaultdict
from itertools import product
from math import comb, gcd, lcm

from flint import fmpq, fmpq_mpoly_ctx, fmpz_mat

from generators import DEGREES, STATE_DEGREES, HERE, data, own

R=fmpq_mpoly_ctx.get(("a","u","v","e","h"))
RG=fmpq_mpoly_ctx.get(("a","u","v","e","g"))


def sources(position=(1,3,5)):
    boundary=[]
    state=[]
    omidx=own.PROF.index("omF")
    for i,deg in enumerate(DEGREES):
        b=defaultdict(fmpq)
        s=defaultdict(fmpq)
        for (T,C,D,a,u,v,e,*prof),co in data(i):
            vd=a+u+v+2*e
            if vd==deg:
                k=prof[omidx]
                assert sum(prof)==k
                for j in range(k+1):
                    b[a,u,v,e,j]+=co*comb(k,j)*4**(k-j)*16**j
            if T+C+D+vd==STATE_DEGREES[i]:
                assert not any(prof)
                t0,c0,d0=position
                from weights import UNITS
                unit=fmpq(t0)**UNITS[i//3]*c0*d0
                s[a,u,v,e,deg-vd]+=co*fmpq(t0)**T*fmpq(c0)**C*fmpq(d0)**D/unit
        boundary.append(RG.from_dict(dict(b)))
        state.append(R.from_dict(dict(s)))
    return boundary,state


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


def corrected(rel,boundary,state):
    b=RG.constant(0)
    s=R.constant(0)
    for i,a,u,v,e,g,c in rel:
        b+=RG.from_dict({(a,u,v,e,g):c})*boundary[i]
        if g==0:
            s+=R.from_dict({(a,u,v,e,0):c})*state[i]
    assert not b and all(m[-1]>0 for m,c in s.terms())
    return s//R.gen(4)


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
