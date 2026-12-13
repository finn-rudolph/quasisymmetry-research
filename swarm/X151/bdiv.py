from strong_poles import *
from fractions import Fraction
def bval(r,F,reg=False):
    env=env0(r)
    c,R,U,t=sy.symbols("c r U t")
    X=J*n
    P=X*(1+R)
    b=Fraction(1,2) if reg else 1
    env.update(x=X)
    T=t
    for i in range(9):
        env[f"P{i}"]=P
        P=0
        env[f"T{i}"]=T
        T*=X*R*(c if reg else 1)
    out={}
    for name,p in F.items():
        if name=="H":continue
        weights=dict(k=1,ki=-1,**{f'T{i}':b for i in range(9)})
        w=group(r,p,**weights)
        h=w[max(w)]
        y=coeff(r,h,env)
        print(name,"weight",max(w),len(h),fac(y) if len(str(y))<450 else "...",flush=True)
        out[name]=y
    return out
def main(j=2):
    r,F=load(j)
    if "C42" in F:F["C42"]=r.red(F["C42"]+2*r.nu**3*r.k**4*F["Q"])
    for reg in (False,True):
        print("slow",reg,flush=True)
        out=bval(r,F,reg)
        b02,b20,c30,j2,c,R,B=sy.symbols("b02 b20 c30 j2 c r b11")
        eq=out["Q"]
        b=sy.cancel(b02-eq/eq.diff(b02))
        print("solve b",b,flush=True)
        out={k:fac(y.subs(b02,b)) for k,y in out.items()}
        if reg:print("rel",fac(out["C"]/t),flush=True)
        for name,y in out.items():
            if name=="C" or name=="Q" or name=="M":continue
            z=out["M"]
            m=fac(y.diff(c30)/z.diff(c30))
            p=fac(y-m*z)
            print(name,"multiple",m,"after",p if len(str(p))<800 else str(p)[:500]+"...",flush=True)
            if not reg:
                for sub in [{R:-1},{t**2:(9*R+4)/2}]:
                    print("case",sub,fac(p.subs(sub)),flush=True)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
