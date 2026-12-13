"""Positive modes using the transported C43 condition instead of zero."""
import sys,types
sys.dont_write_bytecode=True
sys.path[:0]=['swarm/X153','swarm/X151']
# X153/testhor imports a local temporary directory. Its Singular helper is unused.
def unused(*args,**kw):
    raise RuntimeError('not used')
sys.modules['testhor']=types.SimpleNamespace(run=unused)
from P_ideal import generate,remove
from verify_P import bases
from P_matrix import Matrix


def modified(n=10):
    G=generate(n)
    # Impose (delta+7a-5bt) N=0; t=1+v, b=2+b_shift.
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    def lift(f):
        return f.compose(X,Y,B,V,A,G.C0,W,d,h)
    def shift(k,i,r):
        return lift(G.xs[k][i]) if i else G.one*r
    p=[7*shift('a',i,0)-5*sum(shift('b',l,2)*shift('v',i-l,1) for l in range(i+1)) for i in range(n+1)]
    assert p[0]==-10*G.one
    G.NR=[2*i*G.NR[i]+sum(p[j]*G.NR[i-j] for j in range(i+1)) for i in range(n+1)]
    print('new N sizes',list(map(len,G.NR)),flush=True)
    return remove(G)


# Small-sector checks adapted from X153/verify_P.py with higher power.
from verify_P import sp,expr,fmpq
def clock_bases(G):
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    assert G.C0==(-3*X**2+4*X*Y+3*X*B-3*Y**2-Y*B)/8+4*V-5*A
    assert G.extra[1].derivative(G.idx['h'])==-8*X*X*Y*Y*V/3
    b,v,a=sp.symbols('b v a')
    def check(mp,sym,targets,slots=None):
        pol=[sp.expand(expr(G,f.subs(mp),dict(B=b,V=v,A=a))) for f in G.F]
        basis=sp.groebner(pol,*sym,order='grevlex',domain=sp.QQ)
        print('point',mp,'basis',list(map(sp.factor,basis)),flush=True)
        for p in targets:assert not basis.reduce(sp.expand(p))[1],p
        if slots:
            for ss,r in slots:
                point={**mp,**ss}
                assert not (G.extra[1]-r).subs(point)
    check(dict(X=1,Y=0),[b,v,a],[16*a+1,v,b],
          [(dict(A=fmpq(-1,16),V=0,B=0),0)])
    check(dict(X=0,Y=1),[b,v,a],[(16*a+1)**5])
    check(dict(X=0,Y=1,A=fmpq(-1,16)),[b,v],[v*(16*v-b*b-b),(2*b+1)*(b*b+b-16*v)])
    w0=G.extra[1].subs(dict(X=0,Y=1,A=fmpq(-1,16)))
    assert not w0.compose(X,Y,B,B*(B+1)/16,A,C,W,d,h)
    assert not w0.subs(dict(B=fmpq(-1,2),V=0))
    check(dict(X=0,Y=0,B=1),[v,a],[a,16*v-1],[(dict(A=0,V=fmpq(1,16)),0)])
    check(dict(X=0,Y=0,B=0,V=1),[a],[a-1],[(dict(A=1),-G.one*416/3)])
    assert G.F[4].subs(dict(X=0,Y=0,B=0,V=0,A=1))==G.one*240
    print('small sectors and W slots PASS',flush=True)

def main():
    G=modified(11)
    for i in [1,2]:
        a=Matrix()
        a.setup(G,i,14+i)
        a.solve(1)
    clock_bases(G)
    print('passed transported P checks',flush=True)


if __name__=='__main__':
    try:main()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)
