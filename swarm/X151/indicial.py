"""Riccati first sign: k^2 L/(Jn)=m + y k^r, V=v+z k^r."""
from slow import raw,weights,group,coeff,J,n,env0
from flint import fmpq
import sympy as sy
m,y,r,z,v,d,U,K,I,B,s=sy.symbols("m y r z v d U K I2 B s")
jm=sy.Symbol("jm")
def fac(f):return sy.factor(sy.expand(f).xreplace({J:jm})).subs(jm,J)

def jet(rng,jets=10):
    env=env0()
    env.update(s=s,I2=I,pp=2+2*sy.Symbol("b02")-4*sy.Symbol("b20")-d,b11=B)
    jv=dict()
    L=J*n*m
    V=v
    dL,dV=J*n*y,z
    for j in range(jets+1):
        env["L"+str(j)]=L
        env["V"+str(j)]=V
        jv["L"+str(j)]=dL
        jv["V"+str(j)]=dV
        dL=J*n*((r-2-2*j)*m*dL+(-2-2*j)*y*L)
        dV=J*n*((r-2*j)*m*dV+(-2*j)*y*V)
        L=J*n*m*(-2-2*j)*L
        V=J*n*m*(-2*j)*V
    return env,jv
def evalrows(mmax=3):
    rng,F=raw(mmax)
    env,jv=jet(rng)
    rows=[]
    for name,f in F.items():
        if name=="H":continue
        p=group(rng,f,**weights(0,2,0,2))
        w=max(p)
        h=p[w]
        printed=coeff(rng,h,env)
        print(name,"weight",w,len(h),"leading",printed,flush=True)
        assert printed==0
        lower=fac(coeff(rng,p[w-2],env))
        lin=0
        for tag,c in jv.items():
            if h.degrees()[rng.idx[tag]]<=0:continue
            lin+=c*coeff(rng,h.derivative(rng.idx[tag]),env)
        lin=fac(lin)
        print("L",fac(lin.diff(y)),flush=True)
        print("V",fac(lin.diff(z)),flush=True)
        print("r2",fac(lin.subs(r,2)+lower),flush=True)
        rows.append((name,lin,lower))
    return rows

def main(mmax=3):
    rows=evalrows(mmax)
    A,_=sy.linear_eq_to_matrix([f.subs({n:1,v:1}) for _,f,h in rows],[y,z])
    from itertools import combinations
    ds=[]
    for i,j in combinations(range(len(rows)),2):
        a=fac(A[[i,j],:].det())
        print(i,j,"minor",a,flush=True)
        ds.append(a)
    g=fac(sy.gcd_list(ds))
    print("gcd",g,flush=True)
    a,b,c=[sy.cancel(e/g) for e in ds[:3]]
    for t in (m,r):
        print("resultant gcd",t,fac(sy.gcd(sy.resultant(a,b,t),sy.resultant(a,c,t))),flush=True)
    C,d0=sy.linear_eq_to_matrix([f.subs(r,2)+h for _,f,h in rows],[y,z])
    print("augment",fac(C.row_join(d0)[:3,:].det()),flush=True)
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
