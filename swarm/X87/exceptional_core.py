"""Eliminate the linear scalar blocks of the complex zero-slope chart."""
from itertools import combinations
from flint import fmpq_mpoly_ctx,Ordering
from physical_cert import clean
from slope_scalars import rows as exceptional_rows


C=fmpq_mpoly_ctx.get(["e13","e04","c12","c03","b","d","z","i","W"],Ordering.degrevlex)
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
                           ("e13","e04","c12","c03","b11","d","p","i","N"))
            e=tuple(m[pos[s]] for s in ("e13","e04","c12","c03","b11","d"))+(0,m[pos["i"]],m[pos["N"]]//2)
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
    determinant=ax*by-ay*bx
    assert clean(determinant,[])==clean(known,[]),(keys,determinant)
    for key,p in list(ps.items()):
        assert all(m[ix]+m[iy]<=1 for m in p.monoms()),key
        px,py=p.derivative(ix),p.derivative(iy)
        if px or py:
            v=clean(determinant*p-(px*by-py*bx)*a-(py*ax-px*ay)*b,guards)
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


def zero_open():
    ps=chart_zero()
    guards=[W,z]
    pair(ps,["C42_h5","C43_h5"],["e13","e04"],guards,W**2)
    pair(ps,["C43_h4","Q4_h4"],["c12","c03"],guards,z**2)
    single(ps,"Q3_h4","b",guards)
    return ps,guards


if __name__=="__main__":
    ps,guards=zero_open()
    for k,p in ps.items():
        print(k,len(p),list(p.degrees()),flush=True)
        if len(p)<=30:print("  ",p,flush=True)
