"""Probe an alternative to the real last step in the global spin proof."""
from spin_qc import *
def project(j=1,src=None):
    data=do(j,("Q","C","M"),src,0)
    q=data['Q',(0,0,0)]
    qs=[clean(j,u) for u in q.values()]
    c0=list(data['C',(0,1,1)].values())
    m0=list(data['M',(0,0,0)].values())
    print('C first',c0[0],flush=True)
    B,c12=s.symbols("B c12")
    cs=[]
    for z in c0[:2]+m0[:3]:
        a,b=s.cancel(z).as_numer_denom()
        assert not guard(j,b).free_symbols
        cs.append(a)
    A,rho=s.linear_eq_to_matrix(cs,[c12,B])
    M=A.row_join(rho)
    print('first three rows',M[:3,:2],flush=True)
    es=[]
    for i in range(3):
        e=guard(j,s.expand(M[[0,1,i+2],:].det()))
        print(i,len(str(e)),s.degree(e,m),s.degree(e,W),flush=True)
        es.append(e)
    return qs,es
def test(j=1,src=None):
    qs,es=project(j,src)
    a,b,c=qs
    g0=kg(j,qs)
    g1=kg(j,[b,a,c])
    g=guard(j,s.gcd(g0,g1))
    print('Q=gcd',g,flush=True)
    for i,q in enumerate([a,b]):
        p=guard(j,s.resultant(q,c,m))
        for k,z in enumerate(es):
            t=guard(j,s.resultant(q,z,m))
            y=guard(j,s.resultant(p,t,W))
            g=guard(j,s.gcd(y,g))
            print('gcd',i,k,s.factor(g),flush=True)
            if not g.free_symbols:return g
    return g
if __name__=='__main__':
    import sys
    test(*map(int,sys.argv[1:]))
