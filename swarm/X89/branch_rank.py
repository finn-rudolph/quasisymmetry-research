"""Exact rank of the four-jet at a branch, by elimination in the truncated local ring."""
from collections import defaultdict
from itertools import product

from flint import fmpq, fmpq_mpoly_ctx

from generators import DEGREES, UNITS, data, own


R = fmpq_mpoly_ctx.get(("t","c","d",*own.PROF))
ZERO = R.constant(0)
ONE = R.constant(1)
CUTOFF = 4


def monomials(size, n):
    return [e for e in product(range(n+1), repeat=size) if sum(e)<=n]


def original(centre):
    # Rescale a, the remaining slope, eta by (tcd)^4 and h by (tcd)^8.
    # Then divide by each row's boundary position unit and by (tcd)^4.
    fs = []
    for i,deg in enumerate(DEGREES):
        terms = defaultdict(dict)
        for (t,c,d,a,u,v,e,*prof),co in data(i):
            h = deg - a-u-v-2*e
            loc = (a,u if centre=="v" else v,h,e)
            if sum(loc)>CUTOFF:
                continue
            scale=4*(sum(loc)+h-1)
            pos=(t-UNITS[i//3]+scale,c-1+scale,d-1+scale)
            assert min(pos)>=0 and sum(loc)>0, (i,loc,pos)
            coeff = (*pos,*prof)
            terms[loc][coeff]=terms[loc].get(coeff,0)+co
        fs.append({m:R.from_dict(cs) for m,cs in terms.items() if any(cs.values())})
    return fs


def add_term(out,m,k):
    if k:
        val=out.get(m,ZERO)+k
        if val:
            out[m]=val
        else:
            out.pop(m,None)


def mul(f,g,n):
    out={}
    for a,k in f.items():
        for b,v in g.items():
            m=tuple(x+y for x,y in zip(a,b))
            if sum(m)<=n:
                add_term(out,m,k*v)
    return out


def powers(e,n):
    result=[{(0,0,0):ONE},e]
    for _ in range(n-1):
        result.append(mul(result[-1],e,n))
    return result


def subst(f,epows,n):
    out={}
    for (*alpha,k),value in f.items():
        if k>n or sum(alpha)+k>n:
            continue
        for b,v in epows[k].items():
            m=tuple(x+y for x,y in zip(alpha,b))
            if sum(m)<=n:
                add_term(out,m,value*v)
    return out


def remove_eta(fs):
    pivot=fs[0][0,0,0,1]
    assert pivot.total_degree()==0
    lc=pivot.to_dict()[(0,)*R.nvars()]
    e={}
    for n in range(1,CUTOFF+1):
        residual=subst(fs[0],powers(e,n),n)
        assert all(sum(m)==n for m in residual)
        e.update({m:-p/lc for m,p in residual.items()})
    epows=powers(e,CUTOFF)
    assert not subst(fs[0],epows,CUTOFF)
    return [subst(f,epows,CUTOFF) for f in fs[1:]]


def order(m):
    return sum(m),-m[2],-m[0]


def primitive(f):
    if not f:
        return f
    content=None
    for coeff in sorted(f.values(),key=len):
        content=coeff if content is None else content.gcd(coeff)
        if content.total_degree()==0:
            break
    return {m:c//content for m,c in f.items()} if content.total_degree()>0 else f


def echelon(fs):
    pivots={}
    for f in fs:
        if not f:
            continue
        initial=min(sum(m) for m in f)
        for exp in monomials(3,CUTOFF-initial):
            g={tuple(x+y for x,y in zip(m,exp)):k for m,k in f.items() if sum(m)+sum(exp)<=CUTOFF}
            while g:
                m=min(g,key=order)
                if m not in pivots:
                    pivots[m]=primitive(g)
                    break
                base=pivots[m]
                gcd=base[m].gcd(g[m])
                left,right=base[m]//gcd,g[m]//gcd
                g={k:c*left for k,c in g.items()}
                for k,c in base.items():
                    add_term(g,k,-c*right)
                g=primitive(g)
    return pivots


def verify(centre):
    fs=remove_eta(original(centre))
    print("centre", centre, "implicit eta verified, 23 remaining rows", flush=True)
    for power in (0,1,2,3):
        extra=[{(0,0,power):ONE}] if power else []
        pivots=echelon([*extra,*fs])
        standard=sorted(set(monomials(3,CUTOFF))-set(pivots),key=order)
        print("extra h power",power,"rank",len(pivots),"dimension",len(standard),
              "standard exponents",standard,flush=True)
        assert len(standard)=={0:17,1:10,2:16,3:17}[power]


if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--centre",choices=["u","v"],default="v")
    verify(ap.parse_args().centre)
