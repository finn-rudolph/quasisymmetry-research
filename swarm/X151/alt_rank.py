from angular_cert import *
def full():
    q=Horizon('u').extend()
    g=q.g
    j,v,b,s,y,a,x,K=[g[t] for t in 'J v b s y a x K'.split()]
    H=q.R.subs(dict(K=0))-3*K/4
    q.field['K']+=3*K*(x-a+b*v)
    mp=dict(v=-j*v,b=j*b,s=j*s)
    F={nm:q.map(h,**mp) for nm,h in q.field.items()}
    for k in ('v','b','s'):F[k]=q.red((j if k=='v' else -j)*F[k])
    H=q.map(H,**mp)
    q.field=F
    q.R=H
    return q
def tosy(q,f):
    return sy.Add(*(sy.Rational(int(c.p),int(c.q))*sy.Mul(*[sy.Symbol(k)**int(i) for k,i in zip(q.names,m) if i]) for m,c in f.to_dict().items()))
def initial(q):
    t=sy.Symbol("t")
    v=sy.Symbol('v')
    cols='x a b s y K'.split()
    u=sy.Matrix(sy.symbols(' '.join(cols)))
    env=[0,2*t/(t+2),4/(t+2),-8*(3*t+2)/(t+2)**2,0,-832*t**3/(3*(t+2))]
    vals=sy.Matrix(env)
    H={**dict(zip(u,env)),v:1+t}
    FF=sy.Matrix([tosy(q,q.field[k]) for k in cols])
    z=tosy(q,q.field['v'])
    assert sy.cancel(z.subs(H)-4*t)==0
    assert all(sy.cancel(f)==0 for f in FF.subs(H)-4*t*vals.diff(t))
    R=sy.Matrix([tosy(q,q.R)])
    assert sy.cancel(R[0].subs(H))==0
    A=(FF-vals.diff(t)*z).jacobian(u).subs(H).applyfunc(sy.factor)
    L=R.jacobian(u).subs(H).applyfunc(sy.factor)
    return A,L,t
def rank():
    q=full()
    A,L,t=initial(q)
    print('A',A,flush=True)
    print('L',L,flush=True)
    for val in [1]:
        rows=[L]
        for i in range(7):
            L=(4*t*L.diff(t)+L*A).applyfunc(sy.cancel)
            rows.append(L)
        M=sy.Matrix.vstack(*rows).subs(t,val)
        print('pivots',M.rref()[1],M.T.rref()[1],flush=True)
        print('null',M.nullspace(),flush=True)
if __name__=='__main__':rank()
