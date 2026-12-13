"""Small rational bases after the weighted product test at P."""
from positive import Positive,boundary,sp,fmpq
from section import expr
from qslib import singular as sg
import sys
def classify(q):
    for tag,depth in [('B2',4),('B3',6),('P',12)]:
        T=Positive(q,tag,depth).solve()
        y,b,t,a,v,w=sp.symbols('Y B T A V W')
        def basis(mp,vars,targets):
            rows=[f.subs(mp) for f in T.rows if f.subs(mp)]
            ns=list(map(str,vars))
            assert all(k in ns or e<=0 for f in rows for k,e in zip(T.names,f.degrees()))
            if '--sympy' in sys.argv:
                B=sp.groebner([sp.expand(expr(T,f)) for f in rows],*vars,order='grevlex',domain=sp.QQ)
                size=len(B)
                for p in targets:
                    rem=B.reduce(sp.expand(sp.sympify(p)))[1]
                    assert not rem,(p,sp.factor(rem))
            else:
                data=[sg.ring(0,ns),sg.ideal(rows,T.names),'option(redSB); ideal G=std(I);',sg.emit('len','size(G)')]
                for i,p in enumerate(targets):
                    target=sg.poly(sp.Poly(sp.sympify(p),*vars),ns)
                    data.append(sg.emit('test'+str(i),'reduce(poly('+target+'),G)'))
                r=sg.run('\n'.join(data),timeout=65,max_rss_gb=1.4)
                if not r.ok:raise RuntimeError(r.summary()+' '+r.output[-300:])
                size=int(r.value('len'))
                for i,p in enumerate(targets):assert r.value('test'+str(i))=='0',p
            print(tag,mp,'through',depth,'basis size',size,'targets',targets,flush=True)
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
