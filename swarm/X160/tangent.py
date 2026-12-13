"""Projection of the first forcing at general T and D, C=-1."""
from normal import *

def tangent(c,fs,jet,dd=None):
    v,w,amp,d=c.get('B M R V') # low pivots
    p,t,u=c.get('y0 y1 y2')
    env,vA=family(c)
    if dd is not None:d=c.one*dd
    U=t-d
    c.rules.append(p*p-t*t+1)
    base={k:c.sub(f,H=c.z,y2=U) for k,f in env.items()}
    base.update(A=c.z,H=c.z,c=c.z,l=c.z)
    G=c.sub(vA,H=c.z,y2=U)
    assert G==4*(1-2*d*d)
    assert p-t==base['Q0']
    de=dict(P0=c.z,Q0=c.z,P1=v,Q1=v,A=amp)
    def at(f):
        assert not c.sub(c.diff(c.diff(f,"A"),"A"),**base)
        return c.red(c.sub(f,**base)*U+c.sub(c.diff(f,"A"),**base)*G)
    def row(tag,skip=()):
        f=fs[tag]
        pq=tag[0] in 'QC'
        s=c.z
        for k,x in de.items():
            if k in skip or not x: continue
            g=c.diff(f,k)
            if pq:
                assert not c.sub(c.diff(g,'A'),**base)
                s+=x*c.sub(g,**base)
            else:s+=x*at(g)
        for k in ('F','c','l','T'):
            s+=c.g[k]*at(c.diff(f,k))*(1 if pq else U)
        return c.red(s)
    q=p-t
    for j in range(2,jet+1):
        x=-3*row('Q'+str(j-2))/8
        y=-row('C'+str(j-3)) if j>=3 else w
        # q*Pj + t*Qj=x; q*Pj - p*Qj=y.
        de['P'+str(j)]=c.red(-p*x-t*y)
        de['Q'+str(j)]=c.red(q*(y-x))
        assert not row('Q'+str(j-2))
        assert j==2 or not row('C'+str(j-3))
    cols={}
    for tag in fs:
        if tag[0] in 'MN':
            y=row(tag)
            cols[tag]=[c.diff(y,k) for k in ('B','M','R')]+[c.sub(y,B=c.z,M=c.z,R=c.z)]
    a,b,e=[cols['M'+str(i)] for i in range(3)]
    def det(a,b,e):
        return c.red(a[0]*(b[1]*e[2]-b[2]*e[1])-a[1]*(b[0]*e[2]-b[2]*e[0])+a[2]*(b[0]*e[1]-b[1]*e[0]))
    def ch(v,i):return v[:i]+[v[3]]+v[i+1:]
    D=det(a,b,e)
    nums=[-det(ch(a,i),ch(b,i),ch(e,i)) for i in range(3)]
    print('det size',len(D),'evaluated',c.sub(D,y0=3*c.one/4,y1=5*c.one/4).factor(),flush=True)
    res={}
    for tag,z in cols.items():
        Y=c.red(z[3]*D+sum((x*v for x,v in zip(z,nums)),c.z))
        if Y:res[tag]=Y
    c.rules.pop()
    return D,res

