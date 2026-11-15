"""Exact map covariance and finite zero preservation for the order2 gauge."""
import sys,json,time
from decimal import Decimal
import numpy as np
from exact_tower import Tower,Series
from order2_gauge import normalize_order2

start=time.monotonic()
if len(sys.argv)>1:
    from decimal_tower import DecimalTower
    source=sys.argv[1];data=json.load(open(source));tw=DecimalTower(5,data['K'],True,digits=260)
    x=np.array([Decimal(v) for v in data['xf']],dtype=object)
    r,_=tw.residual(x);y,info=normalize_order2(tw,x);rr,_=tw.residual(y)
    before=max(abs(v) for v in r);after=max(abs(v) for v in rr)
    print('ORDER2 SAVED ZERO',dict(source=source,before=str(before),after=str(after)),flush=True)
    assert after<Decimal('1e-120')
    out='swarm/X1/runs/decimal_N5_K15_pl1_order2_gauged.json'
    with open(out,'w') as f:json.dump(dict(N=5,K=tw.K,planar=True,infl=False,digits=260,
        status='gauge_transformed_needs_independent_check',source=source,
        rawmax=str(after),xf=[str(v) for v in y]),f,indent=2)
else:
    for p in (65537,786433):
        for K in (16,30):
            tw=Tower(5,K,p,True);x=tw.random(19)
            y,info=normalize_order2(tw,x);old=info['old_build'];new=tw.build(y)
            h,k=info['h'],info['k'];X=old['X'];Xt=old['Xt'];r=tw.r
            X0dd=tw.dth(Xt[0]);X1dd=tw.dth(Xt[1])
            expected={2:[X[2][i]+h*Xt[0][i] for i in range(3)],
                3:[X[3][i]+h*Xt[1][i] for i in range(3)],
                4:[X[4][i]+h*Xt[2][i]+h*h*X0dd[i]/2+k*Xt[0][i] for i in range(3)],
                5:[X[5][i]+h*Xt[3][i]+h*h*X1dd[i]/2+k*Xt[1][i] for i in range(3)]}
            for n in range(2,6):
                for i in range(3):
                    v=min(new['X'][n][i].v,expected[n][i].v)
                    assert np.all((new['X'][n][i].c[:,:v+1]-expected[n][i].c[:,:v+1])%p==0),(p,K,n,i,v)
            # Check Q_new=A^2 Q_old(theta+h r^2+k r^4) in every retained row.
            oq={n:tw.phi(n,old['X'],old['Xt'],old['Xz']).ds() for n in range(2,7)}
            nq={n:tw.phi(n,new['X'],new['Xt'],new['Xz']).ds() for n in range(2,7)}
            b,e=info['b'],info['e']
            for n in range(2,7):
                expected=oq[n]
                if n>=4:expected=expected+h*oq[n-2].ds()+2*b*oq[n-2]
                if n>=6:expected=expected+h*h*oq[n-4].ds().ds()/2+(k+2*b*h)*oq[n-4].ds()+(b*b+2*e)*oq[n-4]
                v=min(expected.v,nq[n].v)
                assert np.all((expected.c[:,:v+1]-nq[n].c[:,:v+1])%p==0),(p,K,'phi',n,v)
            print('ORDER2 EXACT GAUGE PASS',dict(p=p,K=K,seconds=round(time.monotonic()-start,2)),flush=True)
