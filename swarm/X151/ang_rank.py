from ang_lin import *
def first(q,h):
    # linear part in x,a,s,P,K and terms c*m,c²,c*y 
    g=q.g
    base=dict(c=0,m=0,y=0,x=0,a=0,s=0,K=0)
    L=[rem(q,h.derivative(q.idx[i]).subs(base)) for i in ['x','a','s','K']]
    t=h.subs(base)
    p=rem(q.P.subs(dict(y=0))) if False else q.P.subs(dict(y=0))
    while t.degrees()[q.idx['b']]>=2:
        a,z=divmod(t,g['b']**2)
        t=z+a*(g['b']**2-p)
        if len(z)>400:raise RuntimeError
    assert not t
    # coefficient of P via differential quotient modulo P
    t=h.subs(base)
    v=q.zero
    while t.degrees()[q.idx['b']]>=2:
        a,z=divmod(t,g['b']**2)
        v+=a
        t=z+a*(g['b']**2-p)
    v=rem(q,v).subs(dict(y=0))
    L.insert(3,v)
    ht=vals(q,h)
    assert min(ht,default=2)>=2
    h2=ht.get(2,q.zero)
    def co(**env):
        return h2.subs({nm:env.get(nm,0) for nm in []})
    extra={'c':1,'m':0,'y':0,'n':1,'ni':1,'b20':0,'b02':0,'d':2,'I2':0}
    z0=h2.subs(extra)
    z1=h2.subs({**extra,'m':1})-z0
    z2=h2.subs({**extra,'I2':1})-z0
    z3=h2.subs({**extra,'I2':1,'y':1})-z0-z2
    z4=h2.subs({**extra,'d':1,'y':1})-z0
    c,m,y,n,ni,I,d,b20,b02=[g[k] for k in 'c m y n ni I2 d b20 b02'.split()]
    assert not h2-(z1*c*m*n+z0*c*c*n*n+z2*c*c*I*I+z3*c*y*I+z4*c*y*ni*(2-4*b20+2*b02-d))
    return L+[z1,z0,z2,z3,z4]
def rank(q,N=15):
    # normal vars x,a,s,P,K; n c m, n² c², I² c², I c y, pp/n c y
    fields=[q.field[i] for i in ['x','a','s']]+[q.D(q.P),q.field['K']]
    M=[first(q,h) for h in fields]
    g=q.g
    v,b,y=g['v'],g['b'],g['y']
    other=[v*b-2,2*v*b,2*v*b,v*b+2,v*b+2]
    for j,h in enumerate(other):M.append([q.zero]*5+[h*int(j==i) for i in range(5)])
    F=first(q,q.R)
    def red(f):
        return rem(q,f).subs(dict(y=0))
    M=[[red(f) for f in row] for row in M]
    F=[red(f) for f in F]
    for line in M[:5]+[F]:print('L',line,flush=True)
    rows=[F]
    def deriv(h):
        return red(b*(1+v**2)*h.derivative(q.idx['v'])+b*(v*b-2)*h.derivative(q.idx['b']))
    for i in range(N):
        F=[red(deriv(F[j])+sum((r*c[j] for r,c in zip(F,M)),q.zero)) for j in range(10)]
        rows.append(F)
    for u in [fmpq(8,7),fmpq(-12,7)]:
        env=dict(v=fmpq(1,7),b=u)
        J=sy.Matrix([[sy.Rational(str(f.subs(env))) for f in row] for row in rows])
        print(u,'ranks',J.rref()[1],J.T.rref()[1],flush=True)
        for v0 in J.nullspace():
            print('null',[str(a) for a in v0],flush=True)
if __name__=='__main__':rank(prepared())
