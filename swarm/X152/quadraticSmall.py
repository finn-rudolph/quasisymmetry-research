"""Residual sectors of the forced degree-two section at P star."""
from quadraticP import build,sp,expr,fmpq

def check():
    G=build(11)
    A,B,V=sp.symbols('A B V')
    X0,Y0,B0,V0,A0,C,W,d,h=G.ctx.gens()
    def basis(mp,vs,expected=1):
        def convert(f):
            return sp.expand(expr(G,f.subs(mp),dict(A=A,B=B,V=V)))
        pol=[convert(f) for i,f in enumerate(G.F) if i!=4 or mp['X']]
        T=sp.groebner(pol,*vs,order='grevlex',domain=sp.QQ)
        print('point',mp,'basis',list(map(sp.factor,T)),flush=True)
        u=convert(G.top)
        for i in range(1,7):
            rem=T.reduce(sp.expand(u**i))[1]
            if not rem:
                assert i<=expected
                print('U4^',i,'zero',flush=True)
                break
        else:
            raise ValueError('U4 power did not reduce')
        return T
    basis(dict(X=1,Y=0),[A,B,V])
    basis(dict(X=0,Y=1),[A,B,V],2)
    basis(dict(X=0,Y=1,A=fmpq(-1,16)),[B,V])
    basis(dict(X=0,Y=0,B=1),[A,V])
    basis(dict(X=0,Y=0,B=0,V=1),[A])
    basis(dict(X=0,Y=0,B=0,V=0),[A],2)
    print('small bases complete',flush=True)
if __name__=='__main__':
    try:check()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)

