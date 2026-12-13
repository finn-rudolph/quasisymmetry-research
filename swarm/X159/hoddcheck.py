"""Exact rank comparison for v^2(z-12 v^2 y), v^5 y and v*c at y=1."""
from hoddspan import *
def check(n=7,broad=False):
    q,h,P,V,M,VC,C,den=run(n,broad)
    g=q.g
    Cu=C['u']
    assert not q.red(C['K']+17*Cu/144)
    X=P*aux(n)
    P0=X[:,0];G=X[:,1]
    T=q.combo.subs(dict(d=fmpq(-3,4)))
    mat,_=ratm([[f] for f in VC])
    m0,_=ratm([[f.subs(dict(m=0))] for f in VC])
    for A in [m0,mat]:
        print('ranks',A.rank(),X.rank(),A.row_join(X).rank(),A.row_join(P0).rank(),A.row_join(G).rank())
    if not broad:assert mat.row_join(P0).row_join(G).rank()==mat.row_join(P0).rank()+1
    J2=g['j2']
    j=g['J'];n0=g['n']
    val=q.red(J2+j*n0**2*Cu/144)
    assert not val.derivative(q.idx['j2']) and not q.map(Cu,j2=val)
    z0=[q.map(f,j2=val) for f in VC]
    print('Cu=0',list(map(len,z0)))
    assert not any(z0)
    # Determine the endpoint VC as a combination of Cu and Cu*H.
    Z=[f.subs(dict(m=0)) for f in VC]
    MA,_=ratm([[f] for f in [Cu,q.red(Cu*T)]+Z])
    print('Cu,Cu*h and entries rank',MA.rank())
    I=MA[:2,:].rref()[1]
    coeff=MA[2:,I]*MA[:2,I].inv()
    print('ratios',coeff[5:8,:],P0[5:8,:])
    assert MA.rank()==2
    assert MA[2:,:]==coeff*MA[:2,:]
    assert coeff.rank()==2 and 4*coeff[:,1]==P0
    print('P = 4 * Cu*H coefficient. Independent first column verified.')
if __name__=='__main__':
    try:check(broad=(len(sys.argv)>1))
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

