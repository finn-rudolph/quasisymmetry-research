from ang_inf import *
from flint import fmpq
def setup(q):
    g=q.g
    x,v,a,b,s,c,y,l,K=(g[t] for t in "x v a b s c y m K".split())
    P=(b+2*v)**2-(3*y**2+16*y+32)*v**2/16-(y+4)**2/8
    S=(y/4-2)*b+v*(y*y/16+y)
    ff=dict(q.F)
    h=q.Q
    assert h.derivative(q.idx["K"])==-3*x**3/4
    h=h.subs(dict(K=0))-3*K/4
    # Knew=Kold x^3, Riccati cross terms involving Kold use Kold*c^2 = Pi y^2*(1+v²)c/n, Kold*c*m=Pi*c^2*y/n
    n,ni,Pi=(g[k] for k in 'n ni Pi'.split())
    ff['K']+=3*K*(x-a+b*v)+3*x*x*Pi*ni*(n*n*c*y*y*(1+v*v)+2*v*n*c*c*y-n*n*c**3*y*l)
    def normal(h):
        return q.map(h,a=a-y/4,s=s+S)
    f={j:normal(z) for j,z in ff.items()}
    f['a']=normal(ff['a']+ff['y']/4)
    f['s']=normal(ff['s']-q.D(S,ff))
    q.field=f
    q.R=normal(h)
    q.P=P
    return P
def rem(q,f):
    g=q.g
    b=g["b"]
    while f.degrees()[q.idx["b"]]>=2:
        a,h=divmod(f,b*b)
        f=h+a*(b*b-q.P)
    return q.red(f)
def test():
    q=load()
    P=setup(q)
    print('P',P,flush=True)
    for k,f in {**q.field,'P':q.D(P),'R':q.R}.items():
        h=rem(q,f.subs(dict(x=0,a=0,s=0,K=0)))
        print(k,[(j,len(v)) for j,v in q.parts(h,dict(c=1,m=1)).items()],flush=True)
        if k in ('x','a','s','P','R'):
            u=h.derivative(q.idx['c']).subs(dict(c=0,m=0))
            v=h.subs(dict(c=0))
            print('small',u,v,flush=True)
            F=h.subs(dict(y=0))
            env=dict(c=0,m=0)
            print("c2",F.derivative(q.idx['c']).derivative(q.idx['c']).subs(env)/2,'cm',F.derivative(q.idx['m']).derivative(q.idx['c']).subs(env),flush=True)
if __name__=='__main__':test()
