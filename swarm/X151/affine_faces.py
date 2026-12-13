"""Fixed T=t+b nu/k^2. Leading rows at all poles at infinity."""
from fast_faces import *
from sympy import symbols
b,X,p,pp,B,I=symbols("b X p pp B I2")
def ar(r,F):
    e=r.g
    # store t,b as independent higher unused jets T10,T11
    t=e['T10']
    b=e['T11']
    y=b*r.nu*r.ki**2
    sub=dict(e)
    sub["T0"]=t+y
    r.derivatives["T11"]=r.zero
    r.derivatives["T10"]=r.zero
    r.derivatives["x"]=r.red(r.derivatives["x"].compose(*[sub[k] for k in r.names]))
    for j in range(1,4):
        y=r.D(y)
        sub["T"+str(j)]=y
    cutoffs={k:v for k,v in F.items() if k not in ("J0",)}
    out={}
    for k,f in cutoffs.items():
        assert all(f.degrees()[r.idx["T"+str(i)]]<=0 for i in range(4,13))
        out[k]=r.red(f.compose(*[sub[z] for z in r.names]))
    return out
def ws(deg,fast=False):
    return dict(ki=-1,k=1,x=0 if fast else deg,**{f'P{i}':(i+1)*deg for i in range(4)})
def lead(r,F,A=1,fast=False):
    X0=X if fast else A*Y
    env=dict(nu=n,ni=1/n,k=1,ki=1,T10=t,T11=b,b11=B,I2=I,x=X0,pp=2+2*sy.Symbol("b02")-4*sy.Symbol("b20")-d)
    P=(1 if fast else A+1)*Y
    for i in range(4):
        env["P"+str(i)]=P
        P*=(i+1)*A*Y
    out={}
    for name,f in F.items():
        hw=group(r,f,**ws(Fr(1,2) if A==a else A,fast))
        q=max(hw)
        y=hw[q]
        w=coeff(r,y,env)
        print(name,"weight",q,len(y),w if len(str(w))<640 else "...",flush=True)
        if A==a:u=sy.factor(w.subs(d,4+4/a))
        elif not fast:u=sy.factor(w.subs(d,8+80*Y**2))
        else:u=sy.factor(sy.rem(w,4*Y**2+1,Y))
        print("reduced",u if len(str(u))<900 else "...",flush=True)
        out[name]=u
    return out
def main():
    r,F=allrows()
    F=ar(r,F)
    print({j:len(f) for j,f in F.items()})
    lead(r,F,a)
    lead(r,F,1)
    lead(r,F,1,True)
if __name__=="__main__":main()
