from ang_limit import *
sy=sp
def transform(q,sign=0):
    g=q.g
    I,x,c,v,s,b,a,y,m,W,n,ni=[g[k] for k in 'I2 x c v s b a y m K n ni'.split()]
    # old a=-Y/4 + A, old b=b-I c, old angular s=S(b,Y)+2I c + s.
    # current coordinates have old angular s=S(old b,Y)+s_pre.
    # hence s_pre=s+I c*y/4.
    pre=dict(q.field)
    h=q.R
    pre['s']-=I*(pre['c']*y+pre['y']*c)/4
    pre['b']+=I*pre['c']
    mp=dict(s=s+I*c*y/4,b=b-I*c)
    q.field={k:q.map(v0,**mp) for k,v0 in pre.items()}
    q.R=q.map(h,**mp)
    return q
def vals(q,h):
    z=rem(q,h.subs(dict(x=0,a=0,s=0,K=0)))
    return q.parts(z,dict(c=1,y=1,m=1))
def inspect(q):
    g=q.g
    for k,h in {**q.field,'P':q.D(q.P),'R':q.R}.items():
        if k not in ('x','a','s','P','R'):continue
        parts=vals(q,h)
        print(k,[(j,len(z)) for j,z in sorted(parts.items())[:4]],flush=True)
        h2=parts.get(2,q.zero)
        print('h2',h2,flush=True)
def prepared():
    q=load()
    setup(q)
    transform(q)
    return q
if __name__=='__main__':inspect(prepared())
