"""Exact classification of positive modes at P by polynomial identities."""
from P_matrix import Matrix,generate,remove,Lift,sp,expr,Path,fmpq_mpoly,fmpq
from n_end import build,signed,liftN
from P_extra import check
def regen():
    q=Lift('u');q.extend()
    r,F=build()
    z,H=signed(r,{'N':F['N']})
    N=liftN(q,z,H['N'])
    stored=Path(__file__).with_name('n_form.txt').read_text().strip()
    assert fmpq_mpoly(stored,q.ctx)==N
    print('N lift agrees with cache PASS',flush=True)
def bases(G):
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
    check(dict(X=0,Y=1),[b,v,a],[(16*a+1)**3])
    check(dict(X=0,Y=1,A=fmpq(-1,16)),[b,v],[v*(16*v-b*b-b),(2*b+1)*(b*b+b-16*v)])
    w0=G.extra[1].subs(dict(X=0,Y=1,A=fmpq(-1,16)))
    assert not w0.compose(X,Y,B,B*(B+1)/16,A,C,W,d,h)
    assert not w0.subs(dict(B=fmpq(-1,2),V=0))
    check(dict(X=0,Y=0,B=1),[v,a],[a,16*v-1],[(dict(A=0,V=fmpq(1,16)),0)])
    check(dict(X=0,Y=0,B=0,V=1),[a],[a-1],[(dict(A=1),-G.one*416/3)])
    assert G.F[4].subs(dict(X=0,Y=0,B=0,V=0,A=1))==G.one*240
    print('small sectors and W slots PASS',flush=True)
def mixed(G):
    for case,deg in [(1,14),(2,15)]:
        M=Matrix()
        M.setup(G,case,deg)
        M.solve(1)
if __name__=='__main__':
    regen()
    G=remove(generate(10))
    bases(G);check();mixed(G)
    print('P SECTION PASS',flush=True)
