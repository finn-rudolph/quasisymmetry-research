from principal_basis import load,Tangent
import sympy as sp
def iso():
    ctx,names,F=load()
    x,p,t,a,b,s=sp.symbols('x p t a b s')
    I=sp.I
    A=x*p/2+x*a/2+2*p*a-2*a*a
    env={t:-I*p,b:I*(a+2*p),s:I*(A-4*p*p)}
    def D(f):
        return sp.expand(x*x*f.diff(x)-2*p*p*f.diff(p)+A*f.diff(a))
    B=sp.sympify(str(Tangent(ctx).values[-1]),locals=dict(zip(names,[x,p,t,a,b,s]))).subs(env)
    r=sp.factor((B-D(env[s]))/I)
    print("B defect",r)
    print("D",sp.factor(D(r)))
    for nm,f in F.items():
        z=sp.expand(sp.sympify(str(f),locals=dict(zip(names,[x,p,t,a,b,s]))).subs(env))
        print(nm,sp.factor(z))
if __name__=="__main__":iso()
