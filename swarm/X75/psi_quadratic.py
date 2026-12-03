"""Quadratic obstruction to the first logarithm at positive resonances 2,3,4."""
from collections import defaultdict
import sympy as s
from pole_series import RESIDUALS, PARAMS

def mul(a,b):
    return (a[0]*b[0], a[0]*b[1]+a[1]*b[0], a[0]*b[2]+a[1]*b[1]+a[2]*b[0])

def test(index):
    X,V,Z=s.symbols("X V Z")
    a,b=(1,0) if index==2 else (0,1)
    v=(1,a,V)
    spin=(0,-b,-Z)
    env={p:(0,(s.Symbol(p),0,0)) for p in PARAMS}
    for var,e,c in [("K0",-1,1),("Kb0",-1,-4),("g0",-1,X),("gb0",-1,-4*X),
                     ("u0",1,1),("ub0",1,-s.Rational(1,4)),("I",0,s.I)]:
        env[var]=e,(c,0,0)
    for base,sign,c in [("Q",1,-s.Rational(1,8)),("Qb",-1,s.Integer(-2))]:
        q=(c,c*(a+sign*s.Rational(b,2)),c*(V+sign*Z/2))
        for j in range(7):
            e=-1-j
            env[base+str(j)]=e,q
            deriv=mul(v,tuple((e+k*index)*u for k,u in enumerate(q)))
            twist=mul(spin,q)
            q=tuple(s.expand(x+sign*y) for x,y in zip(deriv,twist))
    values={}
    for name in ("C3","L4_W11","L5_W12","L5_W21","L4_H03","L5_H22"):
        terms=RESIDUALS[name]
        floor=min(sum(env[var][0]*power for var,power in mon) for n,d,mon in terms)
        top=defaultdict(lambda:0)
        for n,d,mon in terms:
            if sum(env[var][0]*power for var,power in mon)!=floor:continue
            factors=[]
            co=s.Rational(n,d)
            for var,power in mon:
                _,p=env[var]
                if p[1] or p[2]:
                    factors.extend([var]*power)
                else:
                    co*=p[0]**power
            top[tuple(sorted(factors))]+=co
        ans=0
        for key,co in top.items():
            q=(1,0,0)
            for var in key:q=mul(q,env[var][1])
            ans+=co*q[2]
        if "_W" in name:ans/=s.I
        values[name]=s.factor(ans)
    print("first log order",index, values,flush=True)
    A,y=s.linear_eq_to_matrix(list(values.values()),[V,Z])
    print("coefficient/augmented ranks",A.rank(),A.row_join(y).rank(),flush=True)
    return values
if __name__=="__main__":
    for n in (2,3,4):test(n)
