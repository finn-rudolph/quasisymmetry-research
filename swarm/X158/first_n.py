"""Direct change in scaled N at first activation on the signed section."""
from first import delta
from full import build
from collections import defaultdict


def inspect():
    r,q=build()
    f=delta(r,q['N'],'a b')
    groups=defaultdict(dict)
    for m,co in f.to_dict().items():
        w=dict(zip(r.names,m))
        a=sum(w[k] for k in ('a','b'))
        b=sum(w[k] for k in ('c','d'))
        v=sum((i+1)*w[nm+str(i)] for nm in 'PT' for i in range(10))
        assert not (w['k']-w['L'])%2
        L=(w['k']-w['L'])//2
        t0=5-v-a-3*b
        ell=1-L
        y0=1-a-b
        k=max(0,-ell,-y0)
        groups[a,b,t0-2*k,ell+k,y0+k,k][m]=co
    for key,terms in sorted(groups.items()):
        print(key,len(terms),flush=True)
        assert min(key[2:5])>=0
        if key[2]==key[3]==0:
            assert key==(1,0,0,0,0,0)
            p,p1,t1,t2,t3,X,h,a,b,k=r.get('P0 P1 T1 T2 T3 X h a b k')
            z=2*(a*X*h-b)*k*k*((-4*p*p+2*p1)*t1+4*p*t2-t3)/15
            assert r.R.from_dict(terms)==z
            print('section contribution before scaling',z,flush=True)


if __name__=='__main__':inspect()
