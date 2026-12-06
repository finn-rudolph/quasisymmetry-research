"""Characteristic-zero reductions at X=1, in normalized slope coordinates."""
from flint import fmpq,fmpq_mpoly_ctx,fmpz_mat,Ordering
from exceptional_core import reduce_rows,single
from physical_cert import clean
from slope_scalars import rows as slope_rows


C=fmpq_mpoly_ctx.get(["e04","c03","b11","d","S","L","N"],Ordering.degrevlex)
e,c,b,d,S,L,N=C.gens()


def without_affine(ps,variable,unit):
    """Keep constant syzygies among the coefficients, after aligning unit powers."""
    ctx=variable.context()
    index=ctx.names().index(str(variable))
    j=ctx.names().index(str(unit))
    affine={k:p for k,p in ps.items() if p.degrees()[index]>0}
    if not affine:return dict(ps)
    assert all(p.degrees()[index]==1 for p in affine.values())
    coef={k:p.derivative(index) for k,p in affine.items()}
    orders={k:min(m[j] for m in q.monoms()) for k,q in coef.items()}
    max_order=max(orders.values())
    weighted={k:p*unit**(max_order-orders[k]) for k,p in affine.items()}
    coeffs=[p.derivative(index).to_dict() for p in weighted.values()]
    support=sorted(set().union(*coeffs))
    mat=fmpz_mat([[int(q.get(m,0)) for q in coeffs] for m in support])
    assert all(v.q==1 for q in coeffs for v in q.values())
    ker,nullity=mat.nullspace()
    result={k:p for k,p in ps.items() if k not in affine}
    for a in range(nullity):
        q=sum((ker[j,a]*p for j,p in enumerate(weighted.values())),ctx.constant(0))
        assert q.degrees()[index]<=0
        if q:result["upper"+str(a)]=clean(q,[unit])
    return result


def c_difference(ps,k1,k2):
    a,q=ps[k1],ps[k2]
    ctx=a.context()
    vals=dict(zip(ctx.names(),ctx.gens()))
    j=ctx.names().index("c03")
    av,qv=a.derivative(j),q.derivative(j)
    shift=[g if k!="p" else g+2*vals["i"]+vals["N"]/2 for k,g in vals.items()]
    return a*qv.compose(*shift).leading_coefficient()-q*av.compose(*shift).leading_coefficient()


def chart_one(depth,zero_s,zero_l,extra=True,natural=False,compress=True,
              flux_coordinates=False,flux_zero=False,short_lower=False):
    ps=slope_rows(1,depth)
    orig=next(iter(ps.values())).context()
    if short_lower:
        for stored,reference in (("Q4_h5","C42_h5"),("C54_h5","C52_h5")):
            ps[stored]=c_difference(ps,stored,reference)
            assert ps[stored].degrees()[orig.names().index("c03")]<=0
    if not zero_s or not zero_l:
        first,second=("C42_h5","C52_h5") if zero_s else ("C42_h5","C43_h5")
        ps[second]=c_difference(ps,first,second)
    if flux_coordinates:
        assert not zero_s and not zero_l
        ell=C.constant(0) if flux_zero else L
        t=(ell-fmpq(47,2)-17*S)/16
        value_i=N*t
        value_p=N*(S+fmpq(1,2)+2*t)
        bguard=2*ell-29-26*S-24*S**2
    elif natural:
        assert not zero_s and not zero_l
        value_i=L
        value_p=S+2*L+N/2
        bguard=12*S**2-4*S*N-16*L*N-9*N**2
    else:
        s=C.constant(0) if zero_s else S
        l=C.constant(0) if zero_l else L
        t=(l-9-4*s+12*s**2)/16
        value_i=N*t
        value_p=N*(s+fmpq(1,2)+2*t)
        bguard=L
    img={"e04":e,"c03":c,"b11":b,"d":d,"i":value_i,"p":value_p,"N":N}
    for p in ps.values():
        assert all(v<=0 or name in img for name,v in zip(orig.names(),p.degrees()))
    images=[img.get(k,C.constant(0)) for k in orig.names()]
    ps={k:clean(v.compose(*images),[N]) for k,v in ps.items()}
    if extra:ps=without_affine(ps,e,N)
    else:ps={k:v for k,v in ps.items() if v.degrees()[0]<=0}
    p,i=img["p"],img["i"]
    ps["flux"]=clean(15*N*(d+4*p)+d*(17*p-18*i)+36*i*i+540*p*i-270*p*p-16*p,[N])
    guards=[N]+([] if zero_s else [S])+([] if zero_l else [bguard])
    if not zero_s or not zero_l:
        check=ps[second]
        print('c-pivot candidate',str(check.derivative(1)),flush=True)
        assert clean(check.derivative(1),guards).is_constant()
        single(ps,second,"c03",guards)
    if not zero_l:
        single(ps,"Q4_h4","b11",guards)
    if not compress:return ps,guards
    lower=reduce_rows({k:p for k,p in ps.items() if k=="flux" or k.endswith(("4","5"))},guards)
    lower.update({k:p for k,p in ps.items() if k!="flux" and not k.endswith(("4","5"))})
    return reduce_rows(lower,guards),guards


def open_unit_native(depth=6):
    """S=p-2i-N/2, L=i; both S and the quadratic b pivot are nonzero."""
    ps,guards=chart_one(depth,False,False,natural=True,short_lower=True,compress=False)
    return reduce_rows(ps,guards,5)
