from drop_rows import *
from zero_norm import coeff,sy,J
from flint import fmpq_mpoly
Y,t,X,g,I,G,V,n,d=sy.symbols("Y t X g I2 G V n d")
def load(j=1):
    r,ps,F=cached()
    L=["C42","C43","Q4"][:j]
    h=Path(__file__).resolve().parent/"scratch"
    for name in L:F[name]=fmpq_mpoly((h/(name+"0.txt")).read_text(),r.ctx)
    return r,F
def env0(r):
    return dict(nu=n,ni=1/n,k=1,ki=1,pp=2-4*s.Symbol("b20")+2*s.Symbol("b02")-d)
def eval_inf(r,F,fast=False):
    env=env0(r)
    env["x"]=X if not fast else 0
    p=2*Y if not fast else Y
    T=t if not fast else 0
    for i in range(10):
        env[f'P{i}']=p
        p*=(i+1)*Y
        env[f'T{i}']=T
        T*=(i+1)*Y
    env["x"]=Y if not fast else 0
    out={}
    for name,f in F.items():
        if name in ("H",):continue
        w=group(r,f,**WT())
        h=w[max(w)]
        if name=="M":h=w[4]
        g=coeff(r,h,env)
        out[name]=g
    return out
def main(j=1):
    r,F=load(j)
    F={i:kill_pi(r,f) for i,f in F.items()}
    o=eval_inf(r,F)
    out={}
    j2=sy.Symbol('j2')
    for k,y in o.items():
        y=sy.factor(y.subs(d,8+20*(4*Y**2+t**2)))
        if k in ("M","Q","C"):
            out[k]=y
            continue
        p=sy.factor(y-out["M"]*sy.cancel(y.diff(j2)/out["M"].diff(j2)))
        print(k,"M multip",sy.factor(y.diff(j2)/out["M"].diff(j2)),flush=True)
        print(k,"after M",p,flush=True)
        print(k,"t=0",sy.factor(p.subs(t,0)),flush=True)
        print(k,"t!=0",sy.factor(sy.rem(p.as_numer_denom()[0],t*t-sy.Rational(29,16)+4*Y**2,t)),flush=True)
    a=eval_inf(r,F,True)
    for k,y in a.items():
        print("fast",k,sy.factor(sy.rem(y.as_numer_denom()[0],4*Y**2+1,Y)),flush=True)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
