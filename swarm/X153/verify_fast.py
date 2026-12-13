"""Exact checks for the absence of a lift of the angular boundary at the fast point."""
from end2 import Lift,sp,expr
from fast_space import PolyLog,build
def linear():
    q=Lift('u');q.lift(True)
    pt=q.point(-4,0,0)
    vars='x v a b s y c'.split()
    assert not any(sp.expand(expr(q,q.FF[k],pt)) for k in vars)
    M=-sp.Matrix([[sp.expand(expr(q,q.FF[w].derivative(q.idx[k]),pt)) for k in vars] for w in vars])
    print('fast matrix',M,flush=True)
    z=sp.Symbol('lambda')
    assert sp.expand(M.charpoly().as_expr()-(z-1)**4*(z-2)*(z-3)*(z-4))==0
    assert (M-sp.eye(7)).rank()==3
    print('fast spectrum and semisimple degree one PASS',flush=True)
def test():
    r=PolyLog(3,2,build()).basic()
    g=r.g
    S,n,ni,t,R,H,W=[g[k] for k in 'S nu ni t R H W'.split()]
    # Neither N at order 7 nor M at order 8 has any terms of higher degree in R,H.
    assert r.U[3].derivative(r.idx['W']).derivative(r.idx['t'])==n*n/4
    for i in range(4,9):
        chosen=['Ric','Q','C']+(['N'] if i==7 else ['M'] if i==8 else [])
        if i==4:f=r.next(i,chosen,False)
        else:f=r.higher(i,chosen,False)
        # Evaluate again from the solved jet arrays
        replay=r.evaluate(i,chosen)
        for k,u in f.items():
            rem=r.red(replay[k]-u)
            if rem:print('replay discrepancy',i,k,len(rem),rem if len(rem)<22 else [(r.names[j],v) for j,v in enumerate(rem.degrees()) if v>0],flush=True)
        assert all(not r.red(replay[k]-v) for k,v in f.items())
        assert all(not f[k] for k in ['Ric','Q','C'])
        print('re-evaluate order',i,'PASS',flush=True)
        if i>=7:
            h=f['N' if i==7 else 'M']
            v=h.subs(dict(W=0))
            top=r.red( (544*S*n*R**2/5-192*R*H/5) if i==7 else (36*S*n*R**2-12*R*H) )
            rem=v-top
            assert all(not rem.derivative(r.idx[a]).derivative(r.idx[b]) for a in 'RH' for b in 'RH')
            print('quadratic',i,top,'rem size',len(rem),flush=True)
    print('FAST POINT PASS',flush=True)
if __name__=='__main__':
    linear();test()
