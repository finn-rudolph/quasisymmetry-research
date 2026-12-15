"""Matched powers computed directly on the unsolved recurrence."""
from gen import steps, degree
import sympy as s
from fractions import Fraction as Q
r,rs=steps()
rr = {k:r.sub(f,H40=0,H50=0) for k,f in rs.items()}
def wt(b):
    d={n:0 for n in r.names}
    for i in range(7):
        d['p'+str(i)]=b*(i+1)
        d['t'+str(i)]=2+(2+i)*b
    d.update(X=b,K=2,r=-2)
    return d

def weight(d,m):
    return sum(d[n]*int(j) for n,j in zip(r.names,m) if j)

def levels(b):
    d=wt(b)
    print('exponent',b,flush=True)
    for k,f in rr.items():
        h=max(weight(d,m) for m,v in f.terms())
        d[k]=h
        d['D'+k]=h+b
        print(k,h,sum(weight(d,m)==h for m,v in f.terms()),'of',len(f))
    return d

def test():
    for b in [Q(-1,2),Q(-2,3)]:levels(b)

def split0():
    import reduce
    rr,rs,vs,cs=reduce.evaluate()
    b=Q(-1,2)
    d=wt(b)
    d.update((k,0) for k in rr.names if k not in d)
    def w(r,m):return sum(d[n]*int(i) for n,i in zip(r.names,m) if i)
    def sub(r,f):return r.sub(f,H40=0,H50=0)
    from collections import Counter
    def freqs(r,f):return Counter(w(r,m) for m,c in sub(r,f).terms())
    def fmt(ds,n):return ' '.join(f'{i}:{ds[i]}' for i in sorted(ds,reverse=True)[:n])
    for k,f in rs.items():
        if not vs[k]: continue
        ds=freqs(rr,vs[k])
        if not ds: continue
        m=max(ds)
        d[k]=m
        d['D'+k]=m+b
        print(k,'sol',fmt(ds,4),'raw',fmt(freqs(rr,f),4))
    for k in ['R40','R42','f4','L31','N40']:
        others=[(i,v) for i,v in zip(rr.names,rs[k].degrees()) if v and i.startswith('D')]
        print(k,others)
    req={'R40':1,'R42':2}
    for k in reversed(list(rs)):
        if k not in req:continue
        f=sub(rr,rs[k])
        lim=req[k]
        for m,c in f.terms():
            top=w(rr,m)
            if top<lim:continue
            for n,i in zip(rr.names,m):
                if not i:continue
                n=n.removeprefix('D')
                if n not in vs:continue
                req[n]=min(req.get(n,100),d[n]+lim-top)
        def count(r,f):return sum(v for k,v in freqs(r,f).items() if k>=lim)
        print('need',k,lim,'terms',count(rr,vs[k]),count(rr,cs[k]),count(rr,rs[k]))

