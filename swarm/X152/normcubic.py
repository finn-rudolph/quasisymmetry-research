"""X153 Proposition G after transporting C43, following X158's pilot."""
import sys
sys.dont_write_bytecode=True
sys.path[:0]=['swarm/X153','swarm/X151']
from Gscaled import Face,group
from hnormal import expr,sp


def check():
    q=Face()
    q.cached()
    x,g,z,d,h,w=sp.symbols('x g Z d h w')
    def read(f):
        return sp.expand(expr(q,f,dict(R0=h,R1=w)))
    def basis(pol,variables):
        return sp.groebner(pol,*variables,order='grevlex',domain=sp.QQ)
    for i in [1,2,3]:
        rows=q.fixed(i,0)
        for j in [0,1,2]:
            if (i,j)==(3,0):
                continue
            pol=[read(rows[k]) for k in 'QCMN']
            if j==2:
                pol=[f.diff(g) for f in pol]
                names=(x,h) if i==1 else (w,h)
            else:
                pol=[f.subs(z,0).subs(g,0) if j==0 else f.subs(z,0).subs(h,2) for f in pol]
                names={(1,0):(x,d),(1,1):(x,d,g),(2,0):(w,),(2,1):(w,g),(3,1):(w,d,g)}[i,j]
            # All but one test need only Q,C,M. Type I at a unit norm ratio
            # uses the first higher order of the derivative of N.
            test=pol[:3]
            if (i,j)==(1,1):
                test.append((3*x+2)*pol[3])
            G=basis(test,names)
            assert not G.reduce(sp.expand(pol[3]))[1]
            print('type',i,'case',j,'rows',len(test),'basis',list(map(sp.factor,G)))
    # Escaping x. The top signed polynomials have only the small jet
    # at d=0 in their largest weights. The next weight uses no small jet.
    X,G,Z,D,H,W=q.ctx.gens()[:6]
    big,small=q.one*2,G/2
    env=dict(x=q.one)
    for i in range(6):
        env['R'+str(i)]=big
        env['q'+str(i)]=small
        big=big*(W+i)
        small=small*(-H-W+i)
    eq=[]
    for m,k in enumerate('QCMN',2):
        wt=dict(x=1,**{j:int(j[1:]) for j in q.names[4:]})
        tab=group(q,q.F[k].subs(dict(d=0)),**wt)
        large=tab[m]
        low=tab[m-1].subs(dict(Z=0,**{'q'+str(i):0 for i in range(6)}))
        assert not large.subs({'q'+str(i):0 for i in range(6)})
        assert not large.derivative(q.idx['Z'])
        f=read((large+low).compose(*(env.get(j,q.g[j]) for j in q.names)))
        eq.append(f)
    eq[-1]*=w+2
    print('escaping basis',list(basis(eq,(g,h,w))))
    assert list(basis(eq,(g,h,w)))==[1]
    print('Transported norm tests passed.')


if __name__=='__main__':
    try:
        check()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)

