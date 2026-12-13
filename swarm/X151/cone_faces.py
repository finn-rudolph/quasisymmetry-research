from cone import *
from fractions import Fraction as Fr
from zero_norm import coeff

a,Y,t,g,d,A,n,Z=sy.symbols("a Y t g d A n Z")
def face(r,f,aa,ar,case,t=t):
    E=4*g+1
    env=dict(k=1,ki=1,nu=n,ni=1/n,x=ar*Y,p=(ar+1)*Y,T=t,g=g)
    if case=="bounded":
        aT=1; ab=-1; at=0
        env["x"]=J*n
        env["p"]=J*n+Y
        y=Y*(J*n+Y)/t
    elif case=="small":
        aT=1; ab=2*aa-1; at=2*ar-1
        y=(1-ar*ar)*Y**2/t
    elif case=="large":
        aT=aa; ab=aa; at=ar
        env['T']=t=J*(ar+1)*Y
        y=(1-ar*ar)*Y**2/t
    elif case=="tie":
        aT=1; ab=1; at=1
        y=0
    elif case=="aligned":
        aT=0; ab=0; at=0
        # T->t finite, b p = DT-LT
        y=-t/2
    elif case=="slowtheta":
        aT=Fr(1,2);ab=aT;at=Z
        y=(Z-1)*t/2
    else:raise ValueError
    if case=="bounded":at=-1
    for i,name in enumerate(["b"]+[f"b{j}" for j in range(1,9)]):
        env[name]=y
        y=y*(at+i*ar)*Y
    w=dict(k=1,ki=-1,x=aa,p=aa,T=aT,b=ab,**{f'b{i}':ab+aa*i for i in range(1,9)})
    parts=group(r,f,**w)
    mx=max(parts)
    h=parts[mx]
    z=coeff(r,h,env)
    z=z.subs(sy.Symbol("pp"),2+2*sy.Symbol('b02')-4*sy.Symbol('b20')-d)
    if case in ["small","bounded"]:z=z.subs(g,t*t)
    if case in ["slowtheta","aligned"]:z=z.subs(g,4*Y**2)
    if case=="tie":z=z.subs(g,4*Y**2+t*t)
    return mx,len(h),sy.factor(sy.expand(z).xreplace({sy.I:sy.Symbol("im")})).subs(sy.Symbol("im"),sy.I)

def main(mmax=3):
    from reduced import to_cone
    r,F=to_cone()
    e=r.g
    F["J"]=F["J"].compose(*[e[z] if z!="c03" else e["c21"]+e["b11"]*(10*e["b02"]-8*e["b20"]+e["pp"])/4 for z in r.names])
    for case,aa,ar in [("bounded",0,0),("small",Fr(1,2),a),("large",Fr(3,2),a),("tie",1,1),("slowtheta",1,1),("aligned",1,1)]:
        print(case,flush=True)
        for name,f in F.items():
            if name not in ["J"]:continue
            z=face(r,f,aa,ar,case)
            print(name,*z,flush=True)
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
