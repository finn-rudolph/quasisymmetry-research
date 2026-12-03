"""Compare the undifferentiated H32/H23 expression for Psi on the actual SL pencil."""
import sys
from collections import defaultdict
from math import comb
from random import Random
from line_ideal import make
from line6_reduce import originals,stats

def alternate(R,ts,i,t,a,b,raw,xi,upper,den,top,values,clean):
    p=R.p;inv=R.inv(t);zero=R.constant(0)
    Ns=['nFFFF','nFFFG','nFFGG','nFGGG','nGGGG']
    # Invert the A,B basis algebraically with N(A^4)=N(B^4)=0.
    # values[j] already includes den^top and the quotient normalization.
    quartic={}
    for k,name in enumerate(Ns):
        value=zero
        for j in (1,2,3):
            cf=zero
            for l in range(max(0,j-k),min(4-k,j)+1):
                v=j-l
                cf+=comb(4-k,l)*comb(k,v)*(-1)**(k-v+l)*a**l*b**(4-k-l)
            value+=cf*values[j]
        quartic[name]=(value*inv**4).reduced()
    def eval_h(j):
        buckets=defaultdict(list)
        for num,dd,mon in raw['L6_H'+str(j)+str(5-j)]:
            if any(v=='hFFFFF' for v,e in mon):continue
            key=tuple((v,e) for v,e in mon if v in upper or v=='hFFF' or v in Ns)
            buckets[key].append((num,dd,[(v,e) for v,e in mon if v not in upper and v!='hFFF' and v not in Ns]))
        kmax=max(sum((e if v in upper else top*e if v in Ns else 0) for v,e in k) for k in buckets)
        ans=zero
        for k,data in buckets.items():
            d=kmax-sum((e if v in upper else top*e if v in Ns else 0) for v,e in k)
            cf=den**d
            for v,e in k:cf*=((xi if v=='hFFF' else upper[v] if v in upper else quartic[v])**e)
            ans+=cf*ts.evaluate(ts.prepare(data,i),0)
        return ans.reduced(),kmax
    h3,d3=eval_h(3);h2,d2=eval_h(2)
    large=max(d3,d2)
    result=6*i*(h3*den**(large-d3)-inv*h2*den**(large-d2))
    return {'Hpsi':clean(result)}

def run(p):
    import random
    rng=random.Random(78361); lower,anchor=(tuple(rng.randrange(1,65000) for _ in range(n)) for n in (7,3))
    _,eq,_,_=make(p,'pencil',79231,True,False,lower,anchor,alternate_quartic=alternate)
    R,base,gs,divs=originals(p)
    converted={k:R.from_dict(v.to_dict()) for k,v in eq.items()}
    # Different monomial orders may give different normalization of the same row.
    for k in ('X','L','U','V','Psi'):
        f=converted[k];g=base[k]
        assert f*g.leading_coefficient()==g*f.leading_coefficient(),k
    print('row degrees and lengths',[(k,stats(f)) for k,f in converted.items()],flush=True)
    f=converted['Hpsi']; h=converted['Psi']
    for k in ('X','L','U','V'):
        g=base[k]
        f=f%g;h=h%g
    print('remainders after X,L,U,V',stats(f),stats(h),flush=True)
    print('equal up to constant after sequential remainders',f*h.leading_coefficient()==h*f.leading_coefficient(),flush=True)

if __name__=='__main__':run(int(sys.argv[1]) if len(sys.argv)>1 else 65537)
