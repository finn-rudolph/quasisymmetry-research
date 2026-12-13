"""Match a second t=1 divisor with X152 U, including R,N and their signs."""
from shift import load
from first import build as rates
from signed import signed,normal


def restrict(q):
    y,t,a,b,s,U,V,F,B=[q.g[k] for k in q.vars]
    q.vars='y v a b s z c m'.split()
    q.FF={k:q.FF[k] for k in q.vars}
    q.FF['c']=2*(F-t)
    q.R0=q.map(q.R0,u=F*V,c=-F*B)
    q.N0=q.map(q.N0,u=F*V,c=-F*B)
    q.H0=q.D(q.N0,q.FF)+(7*a-5*b*t)*q.N0
    return q


def check():
    q=restrict(load())
    y,t,a,b,l,V,d,B=[q.g[k] for k in q.vars]
    field={k:p.subs({'v':1}) for k,p in q.FF.items()}
    v=a-b
    assert field['v']==q.zero
    W=2*a+y/2-B/4
    assert q.D(W,field)==(2-2*a-v)*W
    X=1-d
    assert q.D(X,field)==2*X
    print('W,Z logarithmic rates checked',flush=True)
    s,ff=signed()
    rows=normal(s,ff)
    env={'v':v,'U':y,'G':1+y/4,'V':W,'A':B,'D':-V,'Z':X}
    for i in range(1,6):
        v=q.D(v,field)
        env['P'+str(i)]=v
    for key in 'CMN':
        g=rows[key]
        assert all(not i or k in env for k,i in zip(s.names,g.degrees()))
        z=g.compose(*(env.get(k,q.zero) for k in s.names))
        if key=='C':
            assert not z
            print('C zero')
            continue
        h=(q.R0 if key=='M' else q.N0).subs(dict(v=1))
        assert z==h
        print(key,'agreement on',len(z),'terms',flush=True)
    print('done')


if __name__=='__main__':check()
