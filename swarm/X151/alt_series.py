from alt_angle import *
from flint import fmpq_poly
from math import prod
def get(s):return sy.Rational(str(s))
def run(q,N):
    vars=['v','a','b','s']
    env=dict(zip(vars,[1,0,2,-4]))
    M=sy.Matrix([[get(q.field[k].derivative(q.idx[j]).subs(env)) for j in vars] for k in vars])
    print(M,flush=True)
    def poly(h):
        f=fmpq_poly([])
        for mon,c in h.to_dict().items():
            f+=c*prod(vals[s]**int(i) for s,i in zip(q.names,mon) if i)
        return f.truncate(N+1)
    t=fmpq_poly([0,1])
    vals={s:fmpq_poly([v,m]) for (s,v),m in zip(env.items(),[1,1,-1,-2])}
    for i in range(2,N+1):
        errs=sy.Matrix([get((poly(q.field[k])-poly(q.field['v'])*vals[k].derivative())[i]) for k in vars[1:]])
        sol=(4*i*sy.eye(3)-M[1:,1:]).inv()*errs
        for k,v in zip(vars[1:],sol):vals[k]+=t**i*fmpq(int(v.p),int(v.q))
    vals['K']=poly(q.R.subs(dict(K=0)))*fmpq(4,3)
    for k,S in vals.items():
        diff=(poly(q.field[k])-poly(q.field['v'])*S.derivative()).truncate(N+1)
        print(k,str(S)[:370],'check',str(diff)[:180],flush=True)
        L=S.coeffs()
        while len(L)<N+1:L.append(fmpq(0))
        t0=sy.Symbol("t")
        for d in range(1,N//2):
            A=sy.Matrix([[get(L[i-j]) for j in range(d+1)] for i in range(d+1,N+1)])
            ker=A.nullspace()
            if ker:
                p=sum(v*t0**j for j,v in enumerate(ker[0]))
                h=(sy.Poly(p*sum(get(v)*t0**j for j,v in enumerate(L)),t0).rem(sy.Poly(t0**(N+1),t0))).as_expr()
                print('fit',k,d,sy.factor(h/p),flush=True)
                break
if __name__=='__main__':run(boundary(),int(sys.argv[1]) if len(sys.argv)>1 else 18)
