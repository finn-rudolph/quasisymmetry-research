from spin_pull import *
from spin_kill import kg,guard
def clean(j,x):
    y=s.cancel(x)
    p,w=y.as_numer_denom()
    assert not guard(j,w).free_symbols,w
    return guard(j,p)
def tests(j,src=None):
    tags=("Q","C") if j<2 else ("Q",)
    h=do(j,tags,src,0)
    q=h['Q',(0,0,0)]
    qs=[clean(j,u) for u in q.values()]
    print('Q',[(a,s.degree(z,m),s.degree(z,v)) for a,z in zip(q.keys(),qs)],flush=True)
    if j>=2:
        print(qs[0],flush=True)
        return kg(j,qs)
    c0=h['C',(0,1,1)]
    B,c12=s.symbols("B c12")
    cs=[]
    for f in c0.values():
        q=s.cancel(f)
        a,b=q.as_numer_denom()
        assert not guard(j,b).free_symbols
        cs.append(a)
    A,rho=s.linear_eq_to_matrix(cs,[c12,B])
    M=A.row_join(rho)
    print('pivots',s.factor(A[0,0]),s.factor(A[1,1]),flush=True)
    assert not A[0,1]
    eq=[]
    for i in [2,3,4,5]:
        g0=guard(j,M[[0,1,i],:].det())
        print("eq",i,len(str(g0)),s.degree(g0,m),flush=True)
        eq.append(g0)
    r0=kg(j,qs+eq)
    print('gcd initial',s.factor(r0),flush=True)
    if r0.free_symbols:
        r2=kg(j,[qs[1],qs[0],qs[2],*eq])
        r0=s.factor(s.gcd(r0,r2))
        print("gcd joint",r0,flush=True)
    return r0
if __name__=='__main__':
    import sys
    src=load(0)
    for k in sys.argv[1:] or [0,1,2,3]:print('result',k,tests(int(k),src),flush=True)
