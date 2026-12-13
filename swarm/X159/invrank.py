"""Univariate minors in the profile from a fixed H2 point."""
from hinv import *
from hfnormal import jets,normal,matrix
def make(q,depth=1,dval=None,sign=1):
    q=normal(q,depth,sign=sign,extra=['z'])
    if dval is not None:
        q.fn={k:q.cut(f.subs(dict(d=dval)),depth) for k,f in q.fn.items()}
        q.rows0=[q.cut(f.subs(dict(d=dval)),depth) for f in q.rows0]
    return q
def check(n):
    q=make(reciprocal())
    hs=jets(q,n)
    rows=[hs[0]]+hs[1::2]
    D,Y=sp.symbols("d y")
    G=0
    for y in [1,2]:
        H=matrix(q,[f.subs(dict(y=y)) for f in rows])
        I=H.subs(D,1).T.rref()[1]
        p=H.subs(D,1).rref()[1]
        print(y,'rank',len(I),I,p,flush=True)
        assert tuple(I)==tuple(p)==tuple(range(6))
        det0=sp.factor(H[I,p].det(method='domain-ge'))
        det1=sp.factor(H[I,[i for i in range(7) if i!=3]].det(method="domain-ge"))
        print('det',det0,flush=True)
        print("no U",det1,flush=True)
        J=sp.Symbol("J")
        assert not sp.expand(det0*10*J+(4*D+3)*y*det1)
        G=sp.gcd(G,sp.cancel(det1/J))
        for d in [0,sp.Rational(-3,4),1]:
            H0=H.subs(D,d)
            print(d,'ker',[list(v) for v in H0.nullspace()],flush=True)
    assert sp.cancel(G/D**5).is_Rational and G
    print('gcd',G)
if __name__=='__main__':
    try:check(int(sys.argv[1]))
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

