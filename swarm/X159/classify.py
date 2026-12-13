"""Small rational bases after the weighted product test at P."""
from positive import Positive,boundary,sp,fmpq
from section import expr
def classify(q):
    for tag,depth in [('B2',4),('B3',6),('P',12)]:
        T=Positive(q,tag,depth).solve()
        y,b,t,a,v,w=sp.symbols('Y B T A V W')
        def basis(mp,vars,targets):
            rows=[sp.expand(expr(T,f.subs(mp))) for f in T.rows if f.subs(mp)]
            B=sp.groebner(rows,*vars,order='grevlex',domain=sp.QQ)
            print(tag,mp,'through',depth,'basis size',len(B),'targets',targets,flush=True)
            for p in targets:
                rem=B.reduce(sp.expand(sp.sympify(p)))[1]
                assert not rem,(p,sp.factor(rem))
        if tag=='B2':
            basis(dict(V=1),[v],[1])
            print('B2 fourth order',T.by[-1],flush=True)
        if tag=='B3':
            basis(dict(Y=1),[t,v],[1])
            basis(dict(Y=0,V=1),[t],[1])
            assert not any(f.subs(dict(Y=0,V=0)) for f in T.rows)
        if tag=='P':
            basis(dict(Y=1,V=fmpq(-1,54)),[b,t,a],[16*a+1,3*b+2,t])
            basis(dict(Y=1,V=0),[b,t,a],[(16*a+1)**8])
            basis(dict(Y=1,V=0,A=fmpq(-1,16)),[b,t],[t*(16*t-b*b-b),(2*b+1)*(16*t-b*b-b)])
            basis(dict(Y=0,V=0,B=1),[a,t],[a,16*t-1])
            basis(dict(Y=0,V=0,B=0,T=1),[a],[1])
            basis(dict(Y=0,V=0,B=0,T=0,A=1),[a],[1])
    print('Classification PASS')
if __name__=='__main__':
    try:classify(boundary())
    except Exception:
        import traceback;traceback.print_exc(); raise SystemExit(3)
