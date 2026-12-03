"""Project the nonzero-spin alternative-2 chart to the profile plane."""
from collections import defaultdict
from flint import fmpq, fmpq_mpoly_ctx
from jet_ideal import equations
from triangular import eliminate

def coefficients(p,j):
    """Return coefficient polynomials (in the original ring)."""
    groups=defaultdict(dict)
    for exp,c in p.terms():
        ex=list(exp)
        a=ex[j]
        ex[j]=0
        groups[a][tuple(ex)]=c
    return {a:p.context().from_dict(terms) for a,terms in groups.items()}

def transformed(n, reduced=None):
    if reduced is None:
        e,eq=equations(n,1,["C3","L4_W11","W","L4_H03","L5_H22"])
        eq=eliminate(e,eq,False)
    else:
        e,eq=reduced
    ring=fmpq_mpoly_ctx.get(("B","Z","J","U","V"))
    B,Z,J,U,V = ring.gens()
    mapping={"b":B,"z0":Z,"z2":J, "omF":U-V+Z,"omG":V-Z*fmpq(1,2)}
    for _,p in eq:
        assert all(var in mapping or d==0 for var,d in zip(e.vars,p.degrees()))
    vec=[mapping.get(v,ring.constant(0)) for v in e.vars]
    eq=[(row,p.compose(*vec,ctx=ring)) for row,p in eq]
    first=dict(eq)["W_common-2"]
    assert first.derivative(0) == -fmpq(12,5)*Z**2
    S=first*fmpq(5,12)+B*Z**2
    assert tuple(S.degrees()[:3])==(0,0,0)
    print("S=B Z^2 =",S,flush=True)
    # In the chart Z != 0 use W=1/Z and jet ratio J=z2/Z.
    # Then b=S W^2, z0=1/W, z2=J/W. Retain the smallest W exponent as common factor.
    rr=fmpq_mpoly_ctx.get(("J","W","U","V"))
    jj,ww,uu,vv=rr.gens()
    S=S.compose(rr.constant(0),rr.constant(0),rr.constant(0),uu,vv,ctx=rr)
    out=[]
    for row,p in eq:
        groups=defaultdict(dict)
        minw=min(2*b-z-j for (b,z,j,u,v),c in p.terms())
        for (b,z,j,u,v),c in p.terms():
            ex=(j,2*b-z-j-minw,u,v)
            groups[b][ex]=c
        val=sum((S**b)*rr.from_dict(vals) for b,vals in groups.items())
        if val:
            # Remove the largest common powers of the known units W and S.
            wmin=min(ex[1] for ex,c in val.terms())
            if wmin:val=val//ww**wmin
            while True:
                q,r=divmod(val,S)
                if r:break
                val=q
            out.append((row,val))
            print(row,val.degrees(),len(val),flush=True)
    return rr,S,out

def base_project(n,reduced=None):
    r,S,eq=transformed(n,reduced)
    # Eliminate the affine jet J using minors of its linear rows. Every
    # common zero satisfies these minors; no leading coefficient guard.
    lin=[(row,*[coefficients(p,0).get(i,r.constant(0)) for i in (0,1)]) for row,p in eq if p.degrees()[0]==1]
    quad=dict(eq)["W_diff-1"]
    print("quadratic W",quad.degrees(),len(quad),flush=True)
    assert quad.degrees()[0]==0 and quad.degrees()[1]==2
    out=[]
    from itertools import combinations
    for a,b in combinations(lin,2):
        p=a[1]*b[2]-a[2]*b[1]
        if not p:continue
        # Clear units before the next projection.
        j,w,u,v=r.gens()
        low=min(ex[1] for ex,c in p.terms())
        if low:p=p//w**low
        while True:
            q,rem=divmod(p,S)
            if rem:break
            p=q
        # Eliminate W by a Sylvester resultant. Leading degree drops
        # on parameter specialization still preserve its necessary vanishing.
        res=p.resultant(quad,1)
        if not res:continue
        factors=res.factor()
        print("minor",a[0],b[0],p.degrees(),len(p)," resultant factors",[(f.degrees()[2:],k) for f,k in factors[1]],flush=True)
        val=r.constant(1)
        for f,k in factors[1]:
            if divmod(S,f)[1]:val*=f
        if val:out.append((a[0]+"_"+b[0],val))
    return r,S,out

if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument("n",type=int,nargs="?",default=7)
    a.add_argument("--project",action="store_true")
    args=a.parse_args()
    if args.project: base_project(args.n)
    else:transformed(args.n)
