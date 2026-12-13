from spin_qc import *
def unitpoly(j,src):
    h=do(j,("Q",),src,0)
    q=h['Q',(0,0,0)]
    qs=[clean(j,u) for u in q.values()]
    assert len(qs)==3
    A=kg(j,qs)
    B=kg(j,[qs[1],qs[0],qs[2]])
    G=s.factor(s.gcd(A,B))
    print("bound v",G,flush=True)
    H=s.Poly(G,v,domain=s.QQ).sqf_part()
    if j==0:
        print("negative roots",H.count_roots(-s.oo,0),flush=True)
        assert not H.count_roots(-s.oo,0)
        return
    print("large roots",H.count_roots(1,s.oo),flush=True)
    assert H.count_roots(1,s.oo)==1
    for g0,mu in s.factor_list(H.as_expr())[1]:
        g0=s.Poly(g0,v,domain=s.QQ)
        if not g0.count_roots(1,s.oo):continue
        def reduce(x):
            num,den=s.cancel(x).as_numer_denom()
            return (s.Poly(num,v,domain=s.QQ)*s.Poly(den,v,domain=s.QQ).invert(g0)).rem(g0).as_expr()
        def reduce2(q):
            p=s.Poly(q,W)
            return sum(reduce(u)*W**i for (i,),u in p.terms())
        f0=qs[0]
        F=[reduce2(s.resultant(f0,u,m)) for u in qs[1:]]
        y=reduce2(s.prem(F[1],F[0],W))
        assert s.degree(y,W)==1
        w0=reduce(-y.subs(W,0)/y.diff(W))
        m0=reduce(-f0.subs({m:0,W:w0})/f0.diff(m))
        print("root",g0.as_expr(),"w",w0,"m",m0,flush=True)
        L,R=rat(103728271198,10**11),rat(103728271199,10**11)
        assert g0.count_roots(L,R)==1
        print("isolated",L,R,flush=True)
        terms=s.Poly(m0,v).terms()
        lo=sum(c0*(L if c0>0 else R)**i for (i,),c0 in terms)
        hi=sum(c0*(R if c0>0 else L)**i for (i,),c0 in terms)
        assert -16<lo<=hi<-15
        print("certified -16 < m < -15",flush=True)
        yield g0,w0,m0
if __name__=='__main__':
    src=load(0)
    for j in [0,1]:list(unitpoly(j,src))
