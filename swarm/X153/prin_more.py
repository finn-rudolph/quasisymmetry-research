"""Stationary directions and angular linearizations."""
from directions import *
from flint import fmpq_mpoly
from hnormal import expr, sp
import json
def additional():
    ctx,names,R,D,F=quartic()
    x,p,t,a,b,s=ctx.gens()
    fs={k:fmpq_mpoly(v,ctx) for k,v in json.loads(Path('swarm/X151/principal_rows.txt').read_text()).items()}
    assert R==fs['Q3']
    for case in [dict(x=0,a=fmpq(2,3),p=1,b=0,s=0),dict(x=1,a=1,p=1,b=0,s=0),dict(x=0,a=0,p=1,b=0,s=0),dict(x=0,a=0,p=0,t=1,b=0,s=0)]:
        print('case',case,flush=True)
        G=[f.subs(case) for f in fs.values()]
        print('F',G,flush=True)
        I=G[0]
        for f in G[1:]:I=I.gcd(f)
        print('gcd',I)
def angular(N=8):
    q=Chart('u')
    g=q.g
    v,b,s,x,a,c,z,m,ni,n,y=[g[k] for k in 'v b s x a c z m ni n y'.split()]
    # use normalized chart with integrated variables m,z as independent
    for val in [1,-1]:
        wt={'x':1,'v':1,'a':1,'b':1,'s':1,'c':1,'z':1,'m':1}
        env={'v':v+val}
        ff={nm:q.cut(q.map(f,**env),1,wt) for nm,f in q.field.items()}
        R=q.cut(q.map(q.R,**env),1,wt)
        rows=[]
        for j in range(N+1):
            row=[expr(q,R.derivative(q.idx[k])) for k in wt]
            rows.append(row)
            R=q.cut(q.D(R,ff),1,wt)
        M=sp.Matrix(rows)
        print('angular',val,'lin',M[:3,:],flush=True)
        print('rank',M.rank(),'ker',M.nullspace(),flush=True)
if __name__=='__main__':
 additional();angular()
