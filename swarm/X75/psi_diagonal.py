"""Highest logarithmic degree along the ray t^r log(t).
Scale all state coordinates by their nominal Laurent powers. Only the raw
initial-weight rows survive on the diagonal. All arithmetic is rational.
"""
from flint import fmpq,fmpq_mpoly_ctx
from pole_series import Expansion,PARAMS,RESIDUALS

class Diagonal(Expansion):
    def __init__(self,n,r,v,w):
        self.n=n
        self.ring=ring=v[0].context()
        X,*others=ring.gens()
        params=dict(zip(sorted(PARAMS),others))
        env={p:(0,[c]) for p,c in params.items()}
        for var,e,c in [("K0",-1,1),("Kb0",-1,-4),("g0",-1,X),("gb0",-1,-4*X),("u0",1,1),("ub0",1,fmpq(-1,4))]:
            env[var]=(e,[ring.constant(c) if isinstance(c,(int,fmpq)) else c])
        for base,sign,c in [("Q",1,fmpq(-1,8)),("Qb",-1,-2)]:
            q=[c*(v[i]+sign*fmpq(1,2)*w[i]) for i in range(n+1)]
            for j in range(7):
                e=-1-j
                env[base+str(j)]=(e,q)
                deriv=self.product(v,[(e+i*r)*p for i,p in enumerate(q)])
                tw=self.product(w,q)
                q=[d-sign*z for d,z in zip(deriv,tw)]
        self.env=env

    def top_row(self,name):
        # row() normally shifts a term of higher nominal t order to a
        # later series coefficient; on the highest-log ray it contributes none.
        orig=RESIDUALS[name]
        weight=lambda mon:sum(self.env[var][0]*k for var,k in mon if var!="I")
        floor=min(weight(m) for _,_,m in orig)
        RESIDUALS[name]=[(a,b,m) for a,b,m in orig if weight(m)==floor]
        try:
            return self.row(name)[floor+self.n]
        finally:
            RESIDUALS[name]=orig

def test(first,max_order):
    ring=fmpq_mpoly_ctx.get(("X",)+tuple(sorted(PARAMS)))
    zero=ring.constant(0)
    one=ring.constant(1)
    # Rescale the nonzero first logarithm coefficient to one.
    v=[one,one if first==2 else zero]
    w=[zero,zero if first==2 else one]
    for j in range(2,max_order+1):
        v.append(zero);w.append(zero)
        e=Diagonal(j,first,v,w)
        n=j*first
        av=-16*(n-2)*(n-1)
        bw=4*(n-4)*(n-3)*(n-1)
        v[j]=-e.top_row("C3")/av
        base=e.top_row("L4_W11")
        if bw:w[j]=-base/bw
        else:assert not base
        e=Diagonal(j,first,v,w)
        pairs={row:e.top_row(row) for row in ["C3","L4_W11","L5_W12","L5_W21","L4_H03","L5_H22"]}
        assert not pairs["C3"] and not pairs["L4_W11"]
        print(first,j,"scale",v[j],w[j],"obstructions",{k:str(p) for k,p in pairs.items() if p},flush=True)
        if any(pairs.values()): return j
    return None
if __name__=="__main__":
    for n in (2,3,4):test(n,8)
