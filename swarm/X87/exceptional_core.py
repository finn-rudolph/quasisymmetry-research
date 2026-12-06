"""Eliminate the linear scalar blocks of the complex zero-slope chart."""
from flint import fmpq_mpoly_ctx,Ordering
from physical_cert import clean
from slope_scalars import rows as exceptional_rows


C=fmpq_mpoly_ctx.get(["g14","g05","e13","e04","c12","c03","b","d","z","i","W"],Ordering.degrevlex)
G=dict(zip(C.names(),C.gens()))
W,z=G["W"],G["z"]


def chart_zero(vanishing=False,depth=5):
    source=exceptional_rows(0,depth)
    ctx=next(iter(source.values())).context()
    pos={s:j for j,s in enumerate(ctx.names())}
    ps={}
    for name,q in source.items():
        blocks={}
        for m,k in q.to_dict().items():
            assert m[pos["N"]]%2==0
            assert not any(m[j] for j,s in enumerate(ctx.names()) if s not in
                           ("g14","g05","e13","e04","c12","c03","b11","d","p","i","N"))
            e=tuple(m[pos[s]] for s in ("g14","g05","e13","e04","c12","c03","b11","d"))+(0,m[pos["i"]],m[pos["N"]]//2)
            b=blocks.setdefault(m[pos["p"]],{});b[e]=b.get(e,0)+k
        p=sum((C.from_dict(b)*((0 if vanishing else z)+2*G["i"])**h for h,b in blocks.items()),C.constant(0))
        if p:ps[name]=clean(p,[W])
    return ps


def pair(ps,keys,variables,guards,known):
    ctx=next(iter(ps.values())).context()
    ix,iy=[ctx.names().index(v) for v in variables]
    a,b=[ps[k] for k in keys]
    ax,ay=a.derivative(ix),a.derivative(iy)
    bx,by=b.derivative(ix),b.derivative(iy)
    assert all(m[ix]+m[iy]<=1 for p in (a,b) for m in p.monoms())
    determinant=ax*by-ay*bx
    assert clean(determinant,[])==clean(known,[]),(keys,determinant)
    x,y=ctx.gen(ix),ctx.gen(iy)
    a0,b0=a-x*ax-y*ay,b-x*bx-y*by
    nx,ny=ay*b0-by*a0,bx*a0-ax*b0
    for key,p in list(ps.items()):
        degree=max(m[ix]+m[iy] for m in p.monoms())
        if degree==0:continue
        if degree==1:
            px,py=p.derivative(ix),p.derivative(iy)
            v=clean(determinant*p-(px*by-py*bx)*a-(py*ax-px*ay)*b,guards)
        else:
            blocks={}
            for m,coef in p.to_dict().items():
                powers=(m[ix],m[iy])
                m=list(m);m[ix]=m[iy]=0
                blocks.setdefault(powers,{})[tuple(m)]=coef
            v=sum((ctx.from_dict(block)*nx**u*ny**t*determinant**(degree-u-t)
                   for (u,t),block in blocks.items()),ctx.constant(0))
            v=clean(v,guards)
        assert v.degrees()[ix]<=0 and v.degrees()[iy]<=0
        if v:ps[key]=v
        else:del ps[key]
    print("linear pair",keys,variables,"determinant",determinant,flush=True)


def single(ps,key,var,guards):
    pivot=ps[key];idx=pivot.context().names().index(var)
    assert pivot.degrees()[idx]==1
    g=pivot.context().gen(idx);den=pivot.derivative(idx);num=g*den-pivot
    assert clean(den,guards).is_constant()
    for label,p in list(ps.items()):
        degree=p.degrees()[idx]
        if degree<1:continue
        blocks={}
        for m,k in p.to_dict().items():
            m=list(m);e=m[idx];m[idx]=0
            blocks.setdefault(e,{})[tuple(m)]=k
        v=clean(sum((p.context().from_dict(b)*num**e*den**(degree-e) for e,b in blocks.items()),p.context().constant(0)),guards)
        if v:ps[label]=v
        else:del ps[label]
    print("linear pivot",key,var,"coefficient",den,flush=True)


def prepare_zero(vanishing,depth):
    ps=chart_zero(vanishing,depth)
    if depth>=6:pair(ps,["C52_h6","C53_h6"],["g14","g05"],[W],W**2)
    pair(ps,["C42_h5","C43_h5"],["e13","e04"],[W],W**2)
    return ps


def zero_open(depth=5):
    ps=prepare_zero(False,depth)
    guards=[W,z]
    pair(ps,["C43_h4","Q4_h4"],["c12","c03"],guards,z**2)
    single(ps,"Q3_h4","b",guards)
    return ps,guards


def zero_closed(depth=5):
    ps=prepare_zero(True,depth)
    guards=[W,G["i"]]
    ps["Q4_h4"]=clean(ps["Q4_h4"]-4*ps["C43_h4"],guards)
    single(ps,"Q4_h4","b",guards)
    single(ps,"C43_h4","c12",guards)
    single(ps,"C54_h5","c03",guards)
    return ps,guards


def reduce_rows(ps,guards,rounds=4):
    """Polynomial row remainders and cancellation of invertible factors only."""
    def priority(item):
        name,p=item
        return p.total_degree(),len(p),str(p.leading_coefficient()),name
    for _ in range(rounds):
        basis={}
        changed=False
        for key,p in sorted(ps.items(),key=priority):
            original=p
            while p:
                previous=p
                for divisor in basis.values():
                    p=clean(divmod(p,divisor)[1],guards)
                    if not p:break
                if p==previous:break
            if p:basis[key]=p
            changed|=(original!=p)
        ps=basis
        if not changed:break
    return ps


def reduced_zero(closed,depth):
    if closed:
        ps,guards=zero_closed(depth)
    else:
        ps,guards=zero_open(depth)
        # The new i and W coordinates are i_old/z and nu^4/z^2.
        images=list(C.gens())
        images[-2]=z*G["i"]
        images[-1]=z**2*W
        ps={k:clean(p.compose(*images),guards) for k,p in ps.items()}
    lower=reduce_rows({k:p for k,p in ps.items() if k.endswith(("4","5"))},guards)
    if depth>5:lower.update({k:p for k,p in ps.items() if k.endswith("6")})
    return reduce_rows(lower,guards)


def zero_origin():
    ps=chart_zero(True)
    images=[C.constant(0) if s=="i" else g for s,g in zip(C.names(),C.gens())]
    q=ps["Q3_h4"].compose(*images)
    r=(ps["Q4_h4"]-4*ps["C43_h4"]).compose(*images)
    assert clean(q,[W])==3*G["d"]-2
    assert clean(r,[W])==5*G["d"]-4
    assert 5*clean(q,[W])-3*clean(r,[W])==2
    print("z=i=0: 5(3d-2)-3(5d-4)=2")


if __name__=="__main__":
    zero_origin()
