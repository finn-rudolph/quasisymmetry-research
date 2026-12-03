"""Successive normalized rows at (m,p)=(1/2,3/4)."""
from irregular_weight import *
import sympy as sp

def main():
    field,(c,w,sm,di)=exact_rows()
    pol=di-deriv(c,field)+(2*js+2*jx)*c
    mix=sm-fmpq(35,4)*w
    cap=18;ray=Ray(4,3,2,True,cap)
    cp,wp,pp,mm=[ray.raw(f,off) for f,off in ((c,1),(w,2),(pol,3),(mix,3))]
    A,B=ray.solve(cp,wp)
    pf,mf=ray.eval([pp,mm],A,B)
    X0,S0,Y0,Z0,H=sp.symbols("X s y z H")
    t=X0**2
    V2=-X0*((8*S0+6*H)+(720*S0+480*H)*t)/(4+302*t)
    Sc=-H*(32640*t**2+365*t-2)/(48960*t**2+1008*t)
    ct=sp.Rational(-7,340)
    def cv(a):
        e=sp.sympify(str(a).replace("^","**"))
        return e.subs(sp.Symbol("omG"),H/sp.Symbol("hF")).cancel()
    def reduced(a):
        return sp.factor(sp.rem(cv(a),Z0**2-V2,Z0))
    for key,fi in (("P",pf),("M",mf)):
        f=fi;order=cap
        for j in range(5):
            k=min(f);order-=k
            v=reduced(f[k])
            gen=sp.factor(v.subs(S0,Sc))
            v0=sp.factor(v.subs(H,0))
            zeroH=sp.factor(sp.rem(sp.fraction(v0)[0],X0**2-ct,X0))
            print(key,j,"k",k,"red",str(v)[:330],"general",str(gen)[:400],"H=0",str(zeroH)[:220],flush=True)
            ray.cap=order
            if order<=0:break
            f=ray.E({l-k:q for l,q in f.items()},A,B,0)
            if not f:break
    print("EXIT 0")
if __name__=="__main__":main()
