"""Full residual degree seven after lowering C43."""
from at8 import *
from zero_norm import coeff
from middle_faces import Fr,t,Y,sy
from flint import fmpq_mpoly
def base():
    r,F,jets,f=to8()
    u,h=solve(r,cut(r,f,8),filtered(r,jets,"QCM"),(2,4),2)
    assert not h
    return r,dict(Q=jets["Q"],M=jets["M"],N=apply(r,f,jets,u))
def get(recalc=False):
    file=Path(__file__).resolve().parent/"scratch"/"N.json"
    if not recalc and file.exists():
        r,rows,F=cached()
        return r,{j:fmpq_mpoly(v,r.ctx) for j,v in json.loads(file.read_text()).items()}
    r,F=base()
    file.write_text(json.dumps({k:str(f) for k,f in F.items()}))
    return r,F
def value(r,f,ac,tc):
    q=blocks(r,f)
    deg,m=faces(q,ac,tc)
    print("front",ac,tc,deg,sorted(m),flush=True)
    h=sum(q[j] for j in m)
    v=sy.Symbol('v')
    # normalize x~k^a if a<1, L/x=v
    X=Y if ac==1 else sy.S.One
    if ac==1:v=sy.S.One
    env=dict(x=X,nu=n,ni=1/n,k=1,ki=1,pp=2-4*s.Symbol("b20")+2*s.Symbol("b02")-d)
    P=X*(v+1)
    U=t if tc else 0
    for i in range(10):
        env[f'P{i}']=P
        P*=(i+1)*X
        env[f'T{i}']=U
        U*=X*(v*tc+i)
    return coeff(r,h,env)
def main(recalc=0):
    r,F=get(recalc)
    v=sy.Symbol('v')
    for ac in (Fr(1,2),1):
        for tc in (0,1):
            g=(4*Y**2 if ac==1 else 0)+(t**2 if tc else 0)
            dr=4+4*g+4*(1+4*g)*(1 if ac==1 else v)
            out={}
            for name,f in F.items():
                u=value(r,f,ac,tc)
                u=sy.factor(u.subs(d,dr))
                out[name]=u
                print(name,"red",u,flush=True)
            J=sy.Symbol("j2")
            withM=sy.factor(out["N"]-out["M"]*sy.cancel(out["N"].diff(J)/out["M"].diff(J)))
            print("after M",withM,flush=True)
            if tc:
                dd=sy.Rational(29,16)-4*Y**2 if ac==1 else (6+14*v+9*v*v)/(6+10*v)
                print("after c",sy.factor(sy.rem(withM.as_numer_denom()[0],t*t-dd,t)),flush=True)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
