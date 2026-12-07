"""Normal to h=0 at q0 in the exceptional case g=k=0, at all positions."""
from collections import defaultdict
from math import comb

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx

from generators import DEGREES,data,own
from weights import UNITS


def main():
    # In the first-h coefficients use 1/(tcd)^M as a common denominator.
    remaining=[p for p in own.PROF if p not in ("omF","lFG")]
    coeff=fmpq_mpoly_ctx.get(("t","c","d",*remaining))
    mat=[]
    rhs=[]
    for i,dg in enumerate(DEGREES):
        row=[fmpq(0) for _ in range(3)]
        hpart=defaultdict(fmpq)
        for (t,c,d,a,u,v,e,*p),co in data(i):
            hp=dg-(a+u+v+2*e)
            # omega_F=4, l_FG=-2 omega_G.
            prof=dict(zip(own.PROF,p))
            co*=4**prof.pop("omF")
            l=prof.pop("lFG")
            co*=(-2)**l
            prof["omG"]+=l
            if hp==0 and not any(prof.values()):
                # Boundary polynomials after normalizing the position unit can be
                # evaluated at t=c=d=1 [X88, Sec. 3].
                if u+v+e==1:
                    row[0]+=v*co
                    row[1]+=e*co
                if u+v+e==2:
                    row[2]+=(-1)**v*co
            if hp==1 and u+v+e==0:
                ex=(t-UNITS[i//3]+4,c-1+4,d-1+4,*(prof[p] for p in remaining))
                assert min(ex)>=0
                hpart[ex]+=co
        mat.append(row)
        rhs.append(coeff.from_dict(dict(hpart)))
    piv=[0,3,6]
    inv=fmpq_mat([mat[i] for i in piv]).inv()
    tangent=[-sum((inv[i,j]*rhs[k] for j,k in enumerate(piv)),coeff.constant(0)) for i in range(3)]
    for i in range(24):
        assert not rhs[i]+sum((p*v for p,v in zip(mat[i],tangent)),coeff.constant(0))
    # The three entries include the common (tcd)^4.
    print("g=k=0: all 24 constant first-h remainders vanish on the boundary point")
    print("normalization (tcd)^4; derivatives of (v0,e0,s0)",*[str(p) for p in tangent])


if __name__=="__main__":
    main()
