"""Recheck the logarithmic comparison at F leaving the shifted coefficient Z free."""
import section
from fast_space import PolyLog,build

def check():
    r=PolyLog(3,2,build()).basic()
    g=r.g
    X,V,U,Z,R,H,W,S,n=[g[k] for k in 'X V U Z R H W S nu'.split()]
    # No raw coefficient contains the formal integration constant Z.
    # Clear the solved third order and leave the degree-two integration constant free.
    for t in (r.X,r.V,r.U):del t[3:]
    r.V[2]=Z
    f=r.current(X,V,R+H*W)
    for key,var in [('Ric','X'),('Q','V'),('C','H')]:
        r.pivot_at(f,key,var)
    assert all(not f[k] for k in ('Ric','Q','C','M'))
    assert r.unlog(f['N'],0).derivative(r.idx['Z'])==32*n*S/3
    assert not r.U[3].derivative(r.idx['W']).derivative(r.idx['Z'])
    assert r.U[3].derivative(r.idx['W']).derivative(r.idx['t'])==n*n/4
    print('third order re-solved with arbitrary Z',flush=True)
    for i in range(4,9):
        names=['Ric','Q','C']+(['N'] if i==7 else ['M'] if i==8 else [])
        f=r.next(i,names,False) if i==4 else r.higher(i,names,False)
        replay=r.evaluate(i,names)
        assert all(not r.red(replay[k]-v) for k,v in f.items())
        assert all(not f[k] for k in ('Ric','Q','C'))
        print('at',i,'jet sizes',[len(s[i]) for s in (r.X,r.V,r.U)],flush=True)
        if i in (7,8):
            top=r.red(544*S*n*R**2/5-192*R*H/5 if i==7 else 36*S*n*R**2-12*R*H)
            v=f[names[-1]].subs(dict(W=0))
            res=v-top
            for j in 'RH':
                for k in 'RH':
                    rem=res.derivative(r.idx[j]).derivative(r.idx[k])
                    assert not rem,(i,j,k,rem)
            assert all(not res.derivative(r.idx[k]) for k in 'X V U A P W Y J'.split())
            print('quadratic',i,top,'independent of Z',flush=True)
if __name__=='__main__':
    try:check()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

