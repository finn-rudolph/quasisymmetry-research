"""Residue differential system at Tz a unit on a logarithmically regular prime."""
from collections import defaultdict
from functools import lru_cache
import sympy as s
from logarithmic_faces import build, PARAMS


@lru_cache(None)
def faces(rows):
    ring,g,row=build(False)
    names=list(g)
    xx=s.symbols("x0:8")
    ll=s.symbols("l0:8")
    zz=s.symbols("z0:8")
    B=s.Symbol("B")
    dmap=dict(zip(names,(*xx,*ll,*zz,*(s.Symbol(k) for k in sorted(PARAMS)))))
    result={}
    for key in rows:
        layers=defaultdict(dict)
        for i,f in row(key).items():
            for ex,c in f.terms():
                j=sum(ex[16:24])
                layers[i,j][tuple(ex)]=c
        low=min(i-j for i,j in layers)
        active=tuple(k for k in layers if k[0]-k[1]==low)
        m=min(j for i,j in active)
        out=0
        for i,j in active:
            assert (j-m)%2==0
            for ex,coef in layers[i,j].items():
                term=s.Rational(int(coef.p),int(coef.q))*B**((j-m)//2)
                for n,p in enumerate(ex):
                    if p:term*=dmap[names[n]]**p
                out+=term
        result[key]=out.subs(zz[0],1)
    return xx,ll,zz,result


def initial(stationary=True,rows=("C3","L4_W11","W30","W31")):
    x,l,z,forms=faces(tuple(rows))
    X,B,L,P,u,v,du,dv,ddv,h=s.symbols("X B L P u v du dv ddv h")
    fix={x[0]:X,l[0]:L,l[1]:u,l[2]:du,z[1]:P,z[2]:v+P**2,z[3]:dv+3*P*v+P**3}
    for j in range(1,8):
        if j==1: fix[x[j]]=h-X*X
        else:fix[x[j]]=s.diff(fix[x[j-1]],X)*(h-X*X)
    fix[z[4]]=ddv+4*P*dv+3*v**2+6*P**2*v+P**4
    fix[s.Symbol("hF")]=h
    output={k:f.subs(fix) for k,f in forms.items()}
    if stationary:
        output={k:f.subs({X:1,h:1}) for k,f in output.items()}
    return output

def solve_tp(f,g,u,v):
    denom=s.factor(f.diff(u)*g.diff(v)-f.diff(v)*g.diff(u))
    h=f.subs({u:0,v:0});k=g.subs({u:0,v:0})
    fu=s.factor((k*f.diff(v)-h*g.diff(v))/denom)
    fv=s.factor((h*g.diff(u)-k*f.diff(u))/denom)
    return denom,fu,fv


def main():
    X,B,L,P,u,v,du,dv,h=s.symbols("X B L P u v du dv h")
    f=initial()
    C,W,M,N=(f[k] for k in ("C3","L4_W11","W30","W31"))
    det,r,s0=solve_tp(W,M,u,v)
    print("W,P speed-spin determinant",det,flush=True)
    print("u",r,"v",s0,flush=True)
    F=lambda p:s.factor(s.diff(p,B)*B*(2*P-L)+s.diff(p,L)*r+s.diff(p,P)*s0)
    N=s.factor(N.subs({du:F(r),dv:F(s0),u:r,v:s0}))
    C=s.factor(C.subs({u:r,v:s0}))
    print("N",N,flush=True)
    print("C",C,flush=True)
    for j,gen in enumerate((N,C)):
        if j:gen=F(gen)
        num=s.fraction(gen)[0]
        print("size",j,len(s.Poly(num,B,L,P).terms()),"factor",s.factor_list(num)[1][:1],flush=True)
    print("EXIT 0")

if __name__=="__main__":
    main()
