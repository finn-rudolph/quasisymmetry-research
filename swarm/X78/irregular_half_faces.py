"""Derivatives on the subcritical center half-order wall."""
from math import gcd
from irregular_weight import *
import sympy as sp

def main():
    field,(c,w,sm,di)=exact_rows()
    pol=di-deriv(c,field)+(2*js+2*jx)*c
    mix=sm-fmpq(35,4)*w
    xx,ss,yy,zz,gg,hh=sp.symbols("X s y z omG hF")
    groups={}
    for e in range(4,24,2):
        m=e//2
        for p in range(m+1,e):
            if gcd(gcd(e,p),m)>1:continue
            choices=[-2*m,e-m-2*p];init=3*p+min(choices)
            cap=init+e
            ray=Ray(e,p,m,True,cap);pf=ray.raw(pol,3)
            ray.cap=max(e,cap-min(k for k,fac in pf))
            A,B=ray.solve(ray.raw(c,1),ray.raw(w,2))
            ray.cap=cap
            f,=ray.eval([pf],A,B)
            assert min(f)==init
            ray.cap=e
            df=ray.E({k-init:v for k,v in f.items()},A,B,0)
            cv=lambda h:sp.sympify(str(h).replace("^","**"))
            PP=cv(f[init])
            if 4*p<3*e:
                gen=xx; root=-(8*ss+6*hh*gg)/(720*ss+480*hh*gg)
            elif 4*p>3*e:
                gen=xx; root=sp.Rational(-2,151)
            else:
                gen=zz;root=-xx*((8*ss+6*hh*gg)+(720*ss+480*hh*gg)*xx**2)/(4+302*xx**2)
            def red(co):return sp.factor(sp.rem(co,gen**2-root,gen))
            assert red(PP)==0
            k=min(df);dp=red(cv(df[k]))
            H=hh*gg;T=xx**2
            if 4*p<3*e:
                expected=xx*(3*H+4*ss)*(13*H+16*ss)/(60*(2*H+3*ss))
                label="below 3/4"
            elif 4*p>3*e:
                expected=3744*zz**2/sp.Integer(22801)
                label="above 3/4"
            else:
                expected=2*xx**3*((32640*T*T+365*T-2)*H+(48960*T*T+1008*T)*ss)/(151*T+2)
                label="at 3/4"
            assert sp.cancel(dp-expected)==0
            groups[label]=groups.get(label,0)+1
    print("Checked half-order cases",groups,flush=True)
    print("EXIT 0")
if __name__=="__main__":main()
