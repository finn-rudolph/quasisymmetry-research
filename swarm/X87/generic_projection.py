"""A nonzero two-parameter eliminant for the unrestricted generic pole system."""
from hashlib import sha256
from flint import fmpq_mpoly_ctx,Ordering
from exceptional_core import reduce_rows,single
from physical_cert import clean
from pole_system import compact

D=fmpq_mpoly_ctx.get(["c","b","d","v","u","e","y"],Ordering.degrevlex)
c,b,d,v,u,e,y=D.gens()
T=fmpq_mpoly_ctx.get(["u","e"],Ordering.degrevlex)


def project_rows(depth,zero_flux=False,lower_only=False):
    # y=1/A, u=U, e=15+17U+16R. v=nu^2 X is unchanged.
    source=compact("fullscalar",depth)
    if lower_only:source={k:p for k,p in source.items() if not k.endswith("6") or k=="Q3_h6"}
    E=D.constant(0) if zero_flux else e
    R=(E-15-17*u)/16
    B=3*u**2-4*R-4*u-1
    out={}
    for k,p in source.items():
        top=p.degrees()[-1]
        blocks={}
        for (ic,ib,id_,iv,ir,iu,ia),f in p.to_dict().items():
            m=(ic,ib,id_,iv,iu,0,top-ia)
            block=blocks.setdefault(ir,{})
            block[m]=block.get(m,0)+f
        q=sum((D.from_dict(block)*R**power for power,block in blocks.items()),D.constant(0))
        out[k]=clean(q,[v,y,y-1])
    guards=[v,y,y-1,clean(B,[])]
    single(out,"C53_h5","c",guards)
    single(out,"Q4_h4","b",guards)
    if zero_flux:
        q=out["Q5_h5"]
        assert q.degrees()[2]<=0
        den=clean(q.derivative(3),[])
        constant=q-v*q.derivative(3)
        assert constant.gcd(den)==1
        guards.append(den)
        single(out,"Q5_h5","v",guards)
        guards=[g for g in guards if g!=v]+[clean(constant,[])]
    else:
        guards.append(e)
        single(out,"Q5_h5","d",guards)
    return {k:clean(p,guards) for k,p in out.items()},guards


def projected_forms(depth,zero_flux):
    ps,guards=project_rows(depth,zero_flux)
    lower=reduce_rows({k:p for k,p in ps.items() if k.endswith("5")},guards,3)
    lower.update({k:p for k,p in ps.items() if not k.endswith("5")})
    return reduce_rows(lower,guards,3)


def coefficient_blocks(p,reverse):
    top=p.degrees()[3]
    groups={}
    for m,q in p.to_dict().items():
        assert not any(m[:3])
        index=(int(m[6]),int(top-m[3] if reverse else m[3]))
        groups.setdefault(index,{})[(m[4],m[5])]=q
    return {k:T.from_dict(terms) for k,terms in groups.items()}


def determinant_edge(p,q,cut,reverse):
    """The first cut coefficients of the Sylvester determinant in v or its reverse."""
    if not cut:return []
    m,n=int(p.degrees()[-1]),int(q.degrees()[-1])
    size=m+n
    polys=[coefficient_blocks(z,reverse) for z in (p,q)]
    rows=[]
    for row_number in range(size):
        poly,shift=(0,row_number) if row_number<n else (1,row_number-n)
        row={}
        for (j,power),coef in polys[poly].items():
            if power<cut:row.setdefault(j+shift,[]).append((power,coef))
        rows.append(row)
    minors={0:{0:T.constant(1)}}
    for row in rows:
        new={}
        for mask,prior in minors.items():
            for j,entry in row.items():
                bit=1<<j
                if mask&bit:continue
                dest=new.setdefault(mask|bit,{})
                sign=-1 if (mask>>(j+1)).bit_count()%2 else 1
                for i,coef in entry:
                    for k,z in prior.items():
                        if i+k>=cut:continue
                        dest[i+k]=dest.get(i+k,T.constant(0))+sign*coef*z
        minors=new
    return [minors.get((1<<size)-1,{}).get(j,T.constant(0)) for j in range(cut)]


def obstruction():
    ps,_=project_rows(6,lower_only=True)
    anchor=ps["Q4_h5"]
    vals=[gen if key not in ("u","e") else D.constant(2 if key=="u" else 3)
          for key,gen in zip(D.names(),D.gens())]
    fixed=anchor.compose(*vals)
    raw=[]
    for label,yd,low,high in (("Q3_h5",3,2,17),("C42_h5",3,2,17),("Q3_h6",4,3,24)):
        other=ps[label]
        point=other.compose(*vals)
        assert (anchor.degrees()[6],other.degrees()[6])==(2,yd)
        assert (fixed.degrees()[6],point.degrees()[6])==(2,yd)
        res=fixed.resultant(point,6)
        cap=anchor.degrees()[6]*other.degrees()[3]+other.degrees()[6]*anchor.degrees()[3]
        assert cap-high==2 and min(m[3] for m in res.monoms())==low and res.degrees()[3]==high
        assert not any(determinant_edge(anchor,other,low,False))
        assert not any(determinant_edge(anchor,other,cap-high,True))
        raw.append(res//v**low)
        print(label,"inner resultant generic v range",low,high,"divided degree",high-low,flush=True)
    for z in raw[1:]:
        assert raw[0].gcd(z)==1
        val=raw[0].resultant(z,3)
        assert val.is_constant() and val
        coeff=val.coeffs()[0]
        print("exterior resultant at u=2,e=3 is nonzero; numerator bits",int(abs(coeff.p)).bit_length(),
              "SHA-256",sha256(str(coeff).encode("ascii")).hexdigest(),flush=True)
    print("GENERIC_PROFILE_ELIMINANT_NONZERO")


if __name__=="__main__":obstruction()
