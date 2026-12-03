"""Polynomial-log series for the principal balance. The raw-row evaluator is shared
with the Laurent case. Inverse indicial operators integrate polynomials in log t.
"""
import argparse
from flint import fmpq,fmpq_mpoly_ctx
from pole_series import Expansion,PARAMS
from project_pole import coefficients

def invert_linear(value, shift):
    """Right-invert (shift + d/d log t); select zero integration constant at shift=0."""
    if not shift:
        return value.integral("logt")
    out=value.context().constant(0)
    while value:
        value=value/shift
        out+=value
        value=-value.derivative("logt")
    return out

class LogExpansion(Expansion):
    def __init__(self,n,ring,g,xstart,v,z):
        self.n=n
        self.ring=ring
        self.vars=g
        def d(p):
            return p.derivative("logt")
        X=xstart
        beta=g["b"]
        x=[X]
        for i in range(n):
            rhs=g["hF"] if i==0 else ring.constant(0)
            rhs-=sum(x[j]*x[i-j] for j in range(i+1))
            if i>=2:rhs-=beta*z[i-2]*fmpq(1,4)
            for j in range(1,i+1):
                k=i+1-j
                rhs-=v[j]*(k*x[k]+d(x[k]))
            x.append(invert_linear(rhs,i+1))
        z=z.copy()
        v=v.copy()
        spin=[-u for u in z]
        a=x.copy()
        ab=x.copy()
        if n>=2:
            spin[2]-=beta*fmpq(1,4)
            a[2]-=beta*fmpq(1,4)
            ab[2]+=beta*fmpq(1,4)
        env={}
        self.env=env
        for var,deg,c in [("K0",-1,1),("Kb0",-1,-4),("u0",1,1),("ub0",1,fmpq(-1,4))]:
            env[var]=(deg,[ring.constant(c)])
        env["g0"]=-1,a
        env["gb0"]=-1,[-4*c for c in ab]
        for base,sign,factor in [("Q",1,fmpq(-1,16)),("Qb",-1,-1)]:
            q=[2*u for u in v]
            for i in range(1,n+1):
                q[i]+=2*x[i-1]+sign*z[i-1]
            if n>=3:q[3]-=sign*beta*fmpq(1,4)
            q=[c*factor for c in q]
            for j in range(6):
                e=-1-j
                env[base+str(j)]=e,q
                deriv=self.product(v,[(e+i)*p+d(p) for i,p in enumerate(q)])
                tw=self.product(spin,q)
                q=[p+(sign*tw[k-1] if k else 0) for k,p in enumerate(deriv)]
        for key in PARAMS:env[key]=(0,[g[key]])


def generate(n,fix=None,free_spin=False):
    names=("X","b","z0","v2","z2","z3","A","C","E")+tuple(sorted(PARAMS))+("logt",)
    ring=fmpq_mpoly_ctx.get(names)
    g=dict(zip(names,ring.gens()))
    if fix:g.update(fix(g))
    zero=ring.constant(0)
    v=[ring.constant(1)]+[zero]*n
    z=[g["z0"]]+[zero]*n
    for i in range(2,n+1):
        e=LogExpansion(i,ring,g,g["X"],v[:i+1],z[:i+1])
        c=e.row("C3")[-6+i]/16
        for shift in (i-2,i-1):c=invert_linear(c,shift)
        if i==2:c+=g["v2"]
        v[i]=c
        w=-e.row("L4_W11")[-5+i]/4
        for shift in (i-4,i-3,i-1):w=invert_linear(w,shift)
        if i in (3,4):w+=g["z"+str(i-1)]
        if free_spin and i in (3,4):
            w=g["z"+str(i-1)]+g["logt"]*g["C" if i==3 else "E"]
        z[i-1]=w
        print("order",i,"log degrees",c.degrees()[-1],w.degrees()[-1],flush=True)
    e=LogExpansion(n,ring,g,g["X"],v,z)
    for name in ("C3","L4_W11"):
        for k,q in e.row(name).items():
            if free_spin and name=="L4_W11" and k in (-2,-1):continue
            assert not q,(name,k)
    return e,v,z

def raw_conditions(e, short=True):
    eq=[]
    l=e.row("L5_W12")
    r=e.row("L5_W21")
    raw=[("Wsum",{i:l[i]-r[i]/4 for i in l}),("Wdiff",{i:l[i]+r[i]/4 for i in l})]
    raw.extend((name,e.row(name)) for name in ("L4_H03","L5_H22"))
    for name,series in raw:
        for i,value in series.items():
            if value:
                for k,q in sorted(coefficients(value,len(e.vars)-1).items()):
                    label=f"{name}[{i},{k}]"
                    eq.append((label,q))
                    if not short or k:
                        print(label,len(q),str(q) if len(q)<=16 else "",flush=True)
    return eq

if __name__=='__main__':
    import sympy as s
    a=argparse.ArgumentParser()
    a.add_argument("n",type=int)
    a.add_argument("--reduce",action="store_true")
    args=a.parse_args()
    # Use A = [v2]_{log t}, C = [z2]_{log t}, E = [z3]_{log t}
    # in place of hFF, lFF, lFG whenever the pivots are units.
    e,v,z=generate(args.n,lambda g:{"b":g["b"]*0+1})
    for i in range(2,min(5,args.n+1)):
        for name,p in [(f"v{i}",v[i]),(f"z{i-1}",z[i-1])]:
            for j,q in coefficients(p,len(e.vars)-1).items():
                if j: print(name,j,q if len(q)<30 else len(q),flush=True)
    eq=raw_conditions(e)
    if args.reduce:
        from triangular import eliminate
        eq=eliminate(e,eq)
        for name,val in eq:
            if len(val)<40:print(name,s.factor(str(val).replace("^","**")),flush=True)
