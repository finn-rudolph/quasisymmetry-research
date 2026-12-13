from angular_cert import *
from collections import defaultdict
def layer(q,h):
    g=q.g
    b,c,m,y,n,ni=(g[t] for t in 'b c m y n ni'.split())
    sub=dict(c=0,m=0,x=0,a=0,s=0,K=0)
    def rr(f):return rem(q,f)
    cols=[rr(h.derivative(q.idx[i]).subs(sub)) for i in ['x','a','s','K']]
    z=h.subs(dict(x=0,a=0,s=0,K=0))
    div=q.zero
    while z.degrees()[q.idx['b']]>=2:
        t,u=divmod(z,b*b)
        z=q.red(u+t*(b*b-q.H))
        div+=t
    cols.insert(3,rr(div.subs(sub)))
    assert not z.subs(dict(c=0))
    assert not z.derivative(q.idx['c']).subs(dict(c=0,m=0))
    env=dict(c=0,m=0)
    v=rr(q.red(ni*z.derivative(q.idx['c']).derivative(q.idx['m']).subs(env)))
    t=rr(q.red(ni**2*z.derivative(q.idx['c']).derivative(q.idx['c']).subs(env)/2))
    return cols+[v,t]
def init(q):
    g=q.g
    c,m,y,n,ni,I,d,b20,b02,v,b,s,a,x,w=[g[k] for k in 'c m y n ni I2 d b20 b02 v b s a x K'.split()]
    pp=2-4*b20+2*b02-d
    shift=(2*b+4*v)*I-y*((b-v/2)*I-ni*pp*b/2)+v*y*y*(I-ni*pp/2)/4
    q.H=q.P+shift*c+2*I*I*c*c
    hlist=[q.field[i] for i in ['x','a','s']]+[q.D(q.H),q.field['K'],q.D(n*c*m),q.D(n*n*c*c)]
    A=[layer(q,h) for h in hlist]
    L=layer(q,q.R)
    return A,L
def branch(q,vals,theta=1):
    g=q.g
    j,y=g['J'],g['y']
    env=dict(v=-j,b=j*(2+theta*y/4))
    return [q.map(f,**env) for f in vals]
def expr(q,f):
    return sy.Add(*(sy.Rational(int(c.p),int(c.q))*sy.Mul(*[sy.Symbol(k)**int(i) for k,i in zip(q.names,m) if i]) for m,c in f.to_dict().items()))
def pretty(q,f):
    return sy.factor(expr(q,f)).subs(sy.Symbol('J'),sy.I)
def describe(q,A,L,theta=1):
    for row in A+[L]:
        h=branch(q,row,theta)
        print([str(pretty(q,f)) for f in h[:6]],flush=True)
        print("last",len(h[-1]),str(pretty(q,h[-1]))[:330],flush=True)
def main(theta=1):
    q=start()
    A,L=init(q)
    if theta==0:
        for row in A+[L]:
            print('row',row[:5],str(row[5])[:140],len(row[6]),flush=True)
    else:describe(q,A,L,theta)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
