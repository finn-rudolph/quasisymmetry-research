from tilt_low import *
def additional(y):
    tags=[('C',j) for j in [-2,-1,0]]+[('M',j) for j in [-1,0,1,2]]
    A,rhs=sy.linear_eq_to_matrix([y[k] for k in tags],[C,H,f])
    M=A.row_join(rhs)
    out=[kill(M[[0,1],[0,3]].det())]
    for k in [4,5,6]:
        assert A[k,0]*3==sy.expand(A[k,1]*4) or sy.expand(A[k,0]*3-A[k,1]*4)==0
        out.append(kill(M[[0,2,k],[0,2,3]].det(method='domain-ge')))
    return out
def finish(src=None):
    su,y,out=pull(src,verbose=0)
    uz=sy.factor(u-out['N2']/out['N2'].diff(u))
    assert u not in uz.free_symbols
    print('U',uz,flush=True)
    p=[out[('Q',1)]]+additional(y)
    print("initial sizes",list(map(lambda w:len(str(w)),p)),flush=True)
    after=[]
    for j,z in enumerate(p):
        if not z:continue
        h=kill(sy.cancel(z.subs(su,simultaneous=True)))
        print("step",j,len(str(h)),str(h)[:150],flush=True)
        if j:
            w=sy.Poly(h,u,t,i,domain=sy.QQ).rem(sy.Poly(p[0],u,t,i,domain=sy.QQ)).as_expr()
            if not w:continue
            h=w
        q=sy.factor(h.subs(u,uz))
        print("fin",j,len(str(q)),str(q)[:240],flush=True)
        if q:after.append(q.as_numer_denom()[0])
    print('final sizes',list(map(lambda w:len(str(w)),after)),flush=True)
    for x in [i,t]:
        res=[]
        for j in range(1,len(after)):
            z=sy.factor(sy.resultant(after[0],after[j],x))
            res.append(z)
            print("res",x,j,len(str(z)),str(z)[:180],flush=True)
        if res:print("gcd",sy.factor(sy.gcd_list(res)),flush=True)
    return su,uz,after
if __name__=='__main__':finish()
