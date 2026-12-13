"""Recheck the first-pair section with B=V=0, U and N both unconstrained."""
from first_cert import First,Expansion,check,membership,fmpq,sp,expr


def run(N=12):
    T=check(N,'H')
    X,Y,V,W,d,h=T.ctx.gens()
    F=T.xs['z'][2]
    U=T.xs['u'][4]
    repl=d+(h-F)/4
    def fix(f):
        g=f.compose(X,Y,V,W,repl,h)
        assert not g.derivative(4)
        return g
    assert fix(F)==h
    rows=[fix(f) for f in T.rows]
    failures=[]
    def cert(env,targets):
        failures.extend(v for v in membership(T,rows,env,targets) if v!='0')
    z=16*W+1
    l=2*h-X*X-X
    cert(dict(Y=1,V=0),[(X*z)**4,(z*(2*h-3*z))**4,fix(U)**4])
    cert(dict(Y=1,V=0,W=fmpq(-1,16)),[(l*h)**3,(l*(2*X+1))**3,fix(U)**3])
    cert(dict(Y=1),[V**3*z,V**3*(l+16*V),fix(U)**3])
    print('failures',len(failures),flush=True)
    assert not failures


def secondary():
    q=First('u')
    q.section(False,'H')
    for g in [2,3]:
        T=Expansion(q,10,g)
        X,Y,V,W,d,h=T.ctx.gens()
        T.free={2:{1:[('z',W)]},3:{1:[('y',Y),('z',W)],3:[('v',V)]}}[g]
        T.solve(False)
        for i,rows in enumerate(T.by,1):
            for f in rows:
                print(g,i,sp.factor(expr(T,f)) if len(f)<15 else len(f),flush=True)
        if g==2:
            assert any(v.subs(dict(W=1)) for v in T.rows)
        if g==3:
            f=[expr(T,z.subs(dict(Y=1))) for z in T.rows]
            basis=sp.groebner(f,*sp.symbols('W V'),domain=sp.QQ)
            print('Y=1',list(map(sp.factor,basis)),flush=True)
            assert list(basis)==[sp.Symbol('W')-12,sp.Symbol('V')]
            assert all(not z.subs(dict(Y=0)) for z in T.rows)
            print('Y=0 all zero',flush=True)


if __name__=='__main__':
    secondary()
    run()
