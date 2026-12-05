"""Characteristic-zero exclusions for real X=0 and zero boundary pressure gradient."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations
from flint import fmpq,fmpq_mpoly_ctx,Ordering
from qslib.singular import run,from_msolve_input,emit

from natural_scalars import rows as generic_rows,G as F
from pole_paths import SCRATCH
from pole_system import primitive
from real_pole_system import make,write


RING=fmpq_mpoly_ctx.get(["A","rho","w"],Ordering.degrevlex)
A,rho,w=RING.gens()
L=15-18*rho


def clean(p,units):
    for unit in units:
        while p:
            q,rem=divmod(p,unit)
            if rem:break
            p=q
    p=primitive(p)
    return -p if p and p.leading_coefficient()<0 else p


def axis_flux(rows):
    """Derive the flux identity at A=1 by exact row operations with only w=N inverted."""
    ctx=next(iter(rows.values())).context()
    imgs=[ctx.constant(1) if s=="A" else g for s,g in zip(ctx.names(),ctx.gens())]
    values={name:p.compose(*imgs) for name,p in rows.items()}
    generators=dict(zip(ctx.names(),ctx.gens()))
    d,p,i,N=[generators[s] for s in ("d","p","i","N")]
    target=clean(15*N*(d+4*p)+d*(17*p-18*i)+36*i*i+540*i*p-270*p*p-16*p,[N])
    basis={}
    for label,q in sorted(values.items(),key=lambda t:(t[1].total_degree(),len(t[1]),str(t[1].leading_coefficient()),t[0])):
        while q:
            previous=q
            for g in basis.values():
                q=clean(divmod(q,g)[1],[N])
                if not q:break
            if q==previous:break
        if q:basis[label]=q
    assert target in basis.values()
    print("A=1 flux identity recovered without dividing by A-1")


def projected(rows,axis):
    polynomials={}
    for label,q in rows.items():
        top=q.degrees()[3]
        p=RING.constant(0)
        for (c,b,a,d,pr,i,n),v in q.to_dict().items():
            assert c==b==0
            if pr:continue
            p+=v*(1 if axis else A**a)*(-36)**d*rho**(2*d+i)*w**(d+i+n)*L**(top-d)
        h=clean(p,[w,L] if axis else [w,L,A,A-1])
        if h and h not in polynomials.values():polynomials[label]=h
    return polynomials


def eliminate(ps,idx,units,maximum,final=False):
    """Pairwise resultants are necessary, including at a drop in specialized degree."""
    pairs=sorted(combinations(ps.items(),2),key=lambda t:(
        t[0][1].degrees()[idx]*t[1][1].degrees()[idx],len(t[0][1])+len(t[1][1])))
    out={};gcd=None
    for (a,p),(b,q) in pairs:
        if min(p.degrees()[idx],q.degrees()[idx])<1:continue
        res=clean(p.resultant(q,idx),units)
        if not res or res in out.values():continue
        out[a+"-"+b]=res
        if final:gcd=res if gcd is None else gcd.gcd(res)
        if len(out)==maximum:break
    return gcd if final else out


def pressure_zero():
    physical,_=make("nonzero",5)
    axis_flux(physical)
    for axis in (True,False):
        selected=dict(physical)
        if not axis:selected.update({"g"+k:v for k,v in generic_rows(5,True).items()})
        ps=projected(selected,axis)
        bivar=ps if axis else eliminate(ps,0,[w,L],20)
        gcd=clean(eliminate(bivar,2,[L],20,True),[])
        if axis:
            assert gcd==clean(rho**4*(6*rho-17),[])
            for t in (fmpq(0),fmpq(17,6)):
                rem=None
                for p in ps.values():
                    r=clean(p.compose(A,RING.constant(t),w),[w])
                    if r:rem=r if rem is None else rem.gcd(r)
                assert rem is not None and rem.is_constant()
            print("p=0 A=1 resultant gcd rho^4*(rho-17/6); both specialized systems have gcd 1 with w inverted.")
        else:
            assert gcd==rho**24
            # rho=0 then d=p=i=0, where the generic Q4_h4 is the unit 18 N^3.
            z=generic_rows(5,True)["Q4_h4"]
            gs=[F[s]*0 if s in ("d","p","i") else F[s] for s in z.context().names()]
            assert z.compose(*gs)==18*F["N"]**3
            print("p=0 A!=0,1 resultant gcd rho^24; rho=0 gives Q4_h4=18 N^3.")


def vanishing_flux_coefficient():
    # Here rho=p/N, w=d, and the coefficient of d in (1) is zero.
    # This forces i/N=(15+17 rho)/18 and N*M=16 rho.
    relative_current=(15+17*rho)/18
    M=60*rho+36*relative_current**2+540*relative_current*rho-270*rho**2
    # At rho=0, M=25 and N cannot vanish. Thus both rho and M are units.
    assert M.compose(A,RING.constant(0),w)==25
    for axis in (True,False):
        qs,_=make("nonzero",5)
        if not axis:qs.update({"g"+k:p for k,p in generic_rows(5,True).items()})
        ps={}
        for name,q in qs.items():
            top=max(sum(m[4:]) for m in q.monoms())
            z=RING.constant(0)
            for (c,b,a,d,p,i,n),v in q.to_dict().items():
                assert c==b==0
                j=p+i+n
                z+=v*(1 if axis else A**a)*w**d*(16*rho)**j*rho**p*relative_current**i*M**(top-j)
            z=clean(z,[rho,M] if axis else [rho,M,A,A-1])
            if z and z not in ps.values():ps[name]=z
        bivar=ps if axis else eliminate(ps,0,[rho,M],20)
        z=clean(eliminate(bivar,2,[rho,M],20,True),[rho,M])
        assert z==1
        print("15 N + 17 p - 18 i = 0,","A=1" if axis else "A!=0,1","resultant gcd 1.")


def zero_slope():
    path=SCRATCH/"real_X0_certificate.ms"
    with redirect_stdout(StringIO()):write("zero",5,path,0,1)
    code="\n".join(from_msolve_input(path,ring_name="poleRing"))
    code+='\noption(redSB);ideal G=std(I);\n'+emit("basis","G")
    c=run(code,timeout=45,max_rss_gb=3.5)
    if not c.ok:raise RuntimeError(c.summary())
    assert c.value("basis")=="1"
    print("Real X=0, all p: ordinary characteristic-zero standard basis [1].")


if __name__=="__main__":
    zero_slope()
    pressure_zero()
    vanishing_flux_coefficient()
    print("PHYSICAL_ZERO_SLOPE_AND_BOTH_PROFILE_DIVISORS_CERTIFIED")
