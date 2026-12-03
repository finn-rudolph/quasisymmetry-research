"""Eliminate the two first normal displacements without division."""
from critical_lift import Lift
from flint import fmpq as Q
from functools import reduce
from itertools import combinations
import argparse

def main():
    ap=argparse.ArgumentParser();ap.add_argument("branch",type=int,choices=[1,2,3,4]);ap.add_argument("--order",type=int,default=0)
    ap.add_argument("--six",action="store_true")
    a=ap.parse_args();m=Lift();C=m.r;g=m.g
    c,ic,d,id,x,U,V,Z,b=C.gens()[:9]
    r=U if a.branch in (1,4) else V
    # Branch four uses r=16U-1 and stores 1/r in Z after substitution.
    branch={1:(r,0,r*id/8,6,7),2:((c+d-8*c*r)*id/8,r,(c+d-8*c*r)*(1-8*r)*id**2/64,5,7),
            3:(0,r,0,5,7),4:((r+1)/16,(Z+1)/16,0,6,7)}[a.branch]
    gens=list(C.gens());gens[5:8]=[m.one*v for v in branch[:3]]
    def red(f):
        f=m.red(f)
        if a.branch!=4:return f
        # Reduce modulo r*Z=1.
        out=m.zero
        for e,co in f.terms():
            n=min(e[5],e[7]);ex=list(e);ex[5]-=n;ex[7]-=n
            out+=C.term(co,tuple(ex))
        return out
    def sub(f):return red(f.compose(*gens))
    def mul(f,g):return red(f*g)
    rr=m.evaluate(("H30","W30","W31","H40","H41","H42")+ (("H50","H51","H52","H53","H54","H55","W40","W41","W42") if a.six else ()))
    eq=list(rr.items());last=eq
    for i in range(a.order):
        last=[(n+"D",(m.field(p,0),m.red(m.field(p,1)+m.field(q,0)))) for n,(p,q) in last]
        eq+=last
    nr=[]
    for n,(p,q) in eq:
        assert not sub(p)
        nr.append((n,sub(p.derivative(branch[3])),sub(p.derivative(branch[4])),sub(q)))
    def no_units(f):
        if not f:return f
        e=f.term_content().degrees()
        ex=[0]*len(e);ex[:4]=e[:4]
        return f//C.term(exp_vec=tuple(ex))
    def denfree(f):
        if not f:return f
        # remove inverse variables by multiplying a common position monomial.
        return no_units(red(f*c**f.degrees()[1]*d**f.degrees()[3]*(r**f.degrees()[7] if a.branch==4 else 1)))
    minors=[]
    for i,j in combinations(range(len(nr)),2):
        ni,fi,li,qi=nr[i];nj,fj,lj,qj=nr[j]
        M=red(fi*lj-fj*li)
        if M:minors.append((len(denfree(M)),i,j,M))
    if not minors:
        n,f,l,q=next((r for r in nr if r[1] or r[2]),nr[0])
        print("normal rank",int(bool(f or l)),"pivot",n,denfree(f).factor(),denfree(l).factor(),flush=True)
        for nn,ff,ll,qq in nr:
            o=denfree(red((f or l)*qq-(ff if f else ll)*q))
            if o:print(nn,"obstruction if integral normal",[(str(h)[:150],v) for h,v in o.factor()[1]],flush=True)
        return
    _,i,j,M=min(minors)
    print('minor row pair',nr[i][0],nr[j][0], 'normal rank drop gcd',reduce(lambda a,b:a.gcd(b),(denfree(y[3]) for y in minors)).factor(),flush=True)
    ni,fi,li,qi=nr[i];nj,fj,lj,qj=nr[j]
    F=red(lj*qi-li*qj);L=red(fi*qj-fj*qi)
    print('chosen minor',denfree(M).factor(),flush=True)
    for k,(n,f,l,q) in enumerate(nr):
        if k in (i,j):continue
        obs=denfree(red(M*q-f*F-l*L))
        if obs:
            cs,fs=obs.factor()
            print(n,[(str(o) if len(o)<36 else str(o)[:250]+'...',power,len(o)) for o,power in fs],flush=True)
if __name__=='__main__':main()
