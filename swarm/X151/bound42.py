from bdiv import *
def draft(j=2):
    r,F=load(j)
    R=r.red(F['C42']+2*r.nu**3*r.k**4*F["Q"]-r.nu**2*r.k**2*F['C']*16/5-r.nu**2*r.k**2*r.g["T0"]*F["Q"]*77/10)
    g=r.g
    for deg,y in group(r,R,k=1,ki=-1,**{f'T{i}':1 for i in range(9)}).items():
        print(deg,len(y),str(y)[:640] if deg>=5 else "",flush=True)
    return r,F,R
def check():
    r,F,R=draft()
    F["C42"]=R
    out=bval(r,F)
    b02,b20,c30,j2,c,L,B=sy.symbols("b02 b20 c30 j2 c r b11")
    eq=out["Q"]
    b=sy.cancel(b02-eq/eq.diff(b02))
    out={k:fac(y.subs(b02,b)) for k,y in out.items()}
    z=out["M"]
    y=out["C42"]
    mul=fac(y.diff(c30)/z.diff(c30))
    p=fac(y-mul*z)
    print("C42",mul,p,flush=True)
    for sub in [{L:-1},{t**2:(9*L+4)/2}]:
        print("case",sub,fac(p.subs(sub)),flush=True)
if __name__=='__main__':check()
