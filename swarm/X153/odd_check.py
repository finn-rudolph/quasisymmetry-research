"""Fourth-order H2 obstruction for d=-3/4. All coefficients rational or symbolic."""
from h2odd import *
Q=sp.Rational

def frac(z):return fmpq(int(z.p),int(z.q))

def check_graph():
    q=Odd();q.build(12,True)
    # verify completeness with polynomial degree in the original field
    assert all(max(q.parts(f),default=0)<11 for f in list(q.F.values())+[q.Q])
    g=q.g
    v,a,b,s,c,L,Y,K,I,B,J=[g[j] for j in 'v a b s c m y K I2 b11 J'.split()]
    mp=dict(c=q.zero,u=v)
    ff={nm:q.map(f,**mp) for nm,f in q.field.items()}
    R=q.map(q.R,**mp)
    assert ff['v']==ff['u']
    mp2=dict(b=a+2*v)
    N=q.map(q.D(b-a-2*v,ff),**mp2)
    assert N.derivative(q.idx['s'])==1
    mp2['s']=s-N
    F={nm:q.map(f,**mp2) for nm,f in ff.items()}
    rem=q.map(q.D(N,ff),**mp2)
    D=1+4*v
    num=-v*Y*D/4+v*((I*I-3*J*B)*L*Y-1)
    assert rem==-9*(D*a-num)/2
    def sub(f):
        if not f:return q.zero
        deg=int(f.degrees()[q.idx['a']])
        return q.red(sum(((h//(a**e))*num**e*D**(deg-e) for e,h in q.parts(f,dict(a=1)).items()),q.zero))
    assert not sub(q.D(rem,F))
    assert not sub(q.map(R,**mp2)+12*v**3*Y+3*K/4)
    assert F['v']==-v-2*v*v
    assert q.D(K+16*v**3*Y,F)==(-5+4*v-2*a+Y/8)*(K+16*v**3*Y)-128*v**4*Y
    print('exact graph and order-four defect checked',flush=True)


def quartic(Z,inv):
    t=Odd();t.build(4,False);t.jets(6,1)
    assert t.V==Z and t.inv==inv
    env={k:t.zero for k in t.piv}
    for j in range(1,5):
        rhs=[t.parts(t.map(f,**env)).get(j,t.zero) for f in t.Fs[:5]]
        for nm,row in zip(t.piv,inv.tolist()):
            env[nm]-=sum((h*frac(cc) for h,cc in zip(rhs,row)),t.zero)
    res=[t.cut(t.map(f,**env),4) for f in t.Fs[:6]]
    v=t.g['v']
    assert not any(res[:5]) and res[5]==867195*v**4/244
    assert t.cut(env['K'],3)==-16*v**3 and t.cut(env['u'],3)==v
    print('H2 pure quartic',res[5],flush=True)
