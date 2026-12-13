"""Compare each required nominal face, before amplitude evaluation.
Old side is X151 with n=1, b02=c03=pp=j2=0. New side unrestricted.
"""
from vrows import *
from itertools import product
from fractions import Fraction as Fr
from swarm.X87.boozer import AxisRing
def twin(top=4):
    a,Y,F=make(top)
    r,v=source(top,True,(a,Y,F))
    F.update({n:Y[n] for n in ('Q2','C32','Q3')})
    old={n:f.subs(dict(nu=1,ni=1,b02=0,c03=0,pp=0,j2=0)) for n,f in F.items()}
    return a,old,v
def image(r,f,t,E):
    env={**t.g,**E}
    assert all(x<=0 or n in env for n,x in zip(r.names,f.degrees()))
    return t.red(f.compose(*[env.get(n,t.zero) for n in r.names]))
def sign(src,N=6):
    r,F,H=src
    t=AxisRing(['J','ki','ni','k','nu','x']+[f'{m}{i}' for m in ('R','q') for i in range(N+1)])
    g=t.g
    t.rules=[g['J']**2+1,g['ki']*g['k']-1]
    E={}
    for i in range(N+1):
        E[f'P{i}']=(g[f'R{i}']+g[f'q{i}'])/2
        E[f'T{i}']=g['J']*(g[f'q{i}']-g[f'R{i}'])/2
    def reform(F):return {n:image(r,y,t,E) for n,y in F.items()}
    return t,reform(F),reform(H)
def common(src,env):
    r,A,B=src
    def change(t):return {n:sub(r,v,**env) for n,v in t.items()}
    return r,change(A),change(B)
def ws(sgn,x,d,p,t,k=1):
    return dict(k=k,ki=-k,x=x,**{f'{f}{i}':z+d*i for f,z in zip('Rq' if sgn else 'PT',(p,t)) for i in range(7)})
def extreme(r,f,w,sg):
    g=group(r,f,**w)
    b=max(g) if sg==1 else min(g)
    return b,g[b]
def edge(src,sig,side,which,V,R=(),label=''):
    r,A,B=src
    args=[(*v,1) for v in V]+[(*v,0) for v in R]
    for n in which:
        bounds=[]; common=None
        for a in args:
            w=ws(sig,*a)
            b,f=extreme(r,A[n],w,side)
            if common is None:common=set(f.monoms())
            else:common.intersection_update(f.monoms())
            b0=extreme(r,B[n],w,side)[0]
            assert b0==b,(label,n,side,a,b0,b)
            bounds.append(b)
        assert common,(label,n,V,R)
        w=ws(sig,*[sum(q) for q in zip(*args)])
        assert extreme(r,A[n],w,side)[0]==sum(bounds)
        diff=extreme(r,B[n],w,side)[1]-extreme(r,A[n],w,side)[1]
        assert not diff,(label,n,V,R,len(diff),str(diff)[:350])
    print('pass',label,side,which,V,R,flush=True)
def endpoints(U,S):
    # Same collection of valuation cones as X151 dominance.py and endpoint_cert.py.
    import dominance,endpoint_cert
    r,A,B=S
    g=r.g
    modes={0:U,1:S,2:common(S,dict(x=g['x']+g['J']*g['ki']**2)),3:common(S,dict(I2=0,b11=0))}
    def on_cone(name,mode,sg,V,R,args):
        edge(modes[mode],mode,sg,name,V,R,'endpoint')
    # Use these functions only as lists of cones, not to compute the expressions.
    dominance.qface=lambda mode,sg,V,R,args,expected:on_cone('Q',mode,sg,V,R,args)
    dominance.run()
    # Collect further Q,C,M comparisons explicitly.
    for sg,j in [(1,0),(-1,-2)]:
        edge(U,0,sg,'QC',[(j,j,j,2*j+2)],[(sg,sg,sg,2*sg)],'tilt ratio')
        i=2*sg
        edge(S if sg==1 else modes[3],1,sg,'QCM',[(i,i,i,2-i)],[(sg,sg,sg,-sg)],'outside')
        k=(1 if sg==1 else -2)
        edge(modes[2],1,sg,'QC',[(0,k,k,2-k)],[(0,sg,sg,-sg)],'signed speed')
    edge(U,0,1,'C',[(0,0,0,1)],[(1,1,1,1)],'excess spin')
    edge(S,1,-1,'C',[(-2,-2,-2,0)],[(-1,-1,-1,-1)],'zero a+2')
    edge(S,1,-1,'QC',[(-2,-2,-2,2)],[(-1,-1,-1,1)],'zero -a')
    edge(modes[3],1,-1,'C',[(-2,-2,-2,3),(-4,-4,-4,6)],label='zero -3a/2')
    edge(U,0,1,'QC',[(0,0,0,1),(0,1,1,1)],label='fast b<1')
    edge(U,0,1,'QC',[(0,1,1,1)],label='fast b=1')
    edge(U,0,1,'C',[(0,1,1,0),(0,1,1,1)],label='fast T<k')
    edge(modes[2],1,-1,'C',[(0,-2,-2,2)],[(0,-1,-1,1)],'signed zero fast')
    edge(U,0,-1,'QCM',[(-2,-2,-2,-2)],label='weak zero')
def other(U,S):
    def adjusted(src):
        r,A,B=src
        g=r.g
        env=dict(I2=0,b11=0,c12=0,c21=g['c21']-2*g['b20']*g['b11'])
        return r,{k:sub(r,f,**env) for k,f in A.items()},B
    U0,S0=U,S
    U,S=adjusted(U),adjusted(S)
    edge(U,0,1,'QCN',[(1,1,1,1)],label='linear')
    edge(U,0,1,'QCM',[(0,0,0,1),(1,1,1,1)],label='tilt a<1 c=1')
    edge(U,0,1,'QM',[(0,0,0,0),(1,1,1,0)],label='tilt a<1 c=0')
    edge(U,0,1,'QCM',[(i,i,i,j) for i,j in product([0,1],repeat=2)],label='tilt interior')
    edge(U,0,1,'QM',[(1,1,1,0)],label='tilt a=1 c=0')
    edge(U,0,1,'QCM',[(1,1,1,0),(1,1,1,1)],label='tilt a=1 c interior')
    edge(S,1,1,'QCM',[(1,1,1,1),(2,2,2,0)],label='larger tilt')
    edge(S,1,1,'QCMN',[(2,2,2,0)],label='double')
    for sig,src in enumerate([U,S]):
        g=src[0].g
        V=common(src,dict(c21=2*g['b20']*g['b11']))
        if sig:
            edge(V,1,1,'M',[(1,1,1,1),(2,2,2,0)],label='Pi zero')
        else:
            for a in [[0,1],[1]]:
                for c in [[0],[1]]:
                    edge(V,0,1,'MN',[(i,i,i,j) for i,j in product(a,c)],label='Pi zero')
    for src,sig,w,rows in [(U0,0,(1,1,1,1),'QCMN'),(U0,0,(1,1,1,2),['Q2','C32']),
                           (S0,1,(1,1,1,-1),'QCMN'),(S0,1,(1,1,0,0),'QCMN')]:
        r,A,B=src
        for n in rows:
            t=ws(sig,*w,k=0)
            z,f=extreme(r,A[n],t,1)
            q,h=extreme(r,B[n],t,1)
            print('generic',w,n,z,q,len(f-h))
            if sig and w[-1]==0:assert q<=z
            else:assert q==z and f==h,(n,str(f-h)[:350])
if __name__=='__main__':
    U=twin()
    S=sign(U)
    endpoints(U,S)
    other(U,S)
    print('COMPARE_PASS')
