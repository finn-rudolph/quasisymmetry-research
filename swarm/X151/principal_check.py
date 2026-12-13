"""Recheck the infinite-speed field, cached quartics, and 16 known degrees over Q."""
from principal import top_system
from principal_basis import load,Tangent
import sympy as sy

def verify():
    c,n,R,D,field=top_system()
    ctx,names,F=load()
    assert c==ctx and n==names and F["Q3"]==R
    assert field==Tangent(ctx).values
    x,p,t,a,b,s=sy.symbols("x p t a b s")
    local=dict(zip(names,[x,p,t,a,b,s]))
    V=[sy.sympify(str(y),locals=local) for y in field]
    def deriv(f):return sy.expand(sum(f.diff(y)*v for y,v in zip(local.values(),V)))
    h=4*a*p+a*x+p*x
    J=sy.I
    C=[
        ("vertical",{x:0,p:0,t:0},s*s+4*a**4,(s,a,b)),
        ("angular",{x:0,a:0,s:-2*p*b},(b+2*t)**2-2*(p*p+t*t),(b,p,t)),
        ("isotropic",{t:-J*p,b:J*(a+2*p),s:J*(V[3]-4*p*p)},h,(x,p,a)),
    ]
    for name,env,z,vars in C:
        for f in [y-c for y,c in env.items()]+[z]:
            y=sy.expand(deriv(f).subs(env))
            assert sy.reduced(y,[z],*vars,extension=J)[1]==0,(name,f,y)
        for key,f in F.items():
            y=sy.expand(sy.sympify(str(f),locals=local).subs(env))
            assert sy.reduced(y,[z],*vars,extension=J)[1]==0,(name,key,y)
        print(name,"tangent + all four rows pass",flush=True)
    print("top field and quartic matched")
if __name__=='__main__':verify()
