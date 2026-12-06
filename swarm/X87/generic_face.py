"""Profile pivots and a smaller exceptional locus of the generic-slope equations."""
from itertools import combinations
from functools import reduce
from flint import fmpq
from flint import fmpq_mpoly_ctx,Ordering
from exceptional_core import single
from physical_cert import clean
from pole_system import compact,RING,c,b,d,v,R,U,A


D=fmpq_mpoly_ctx.get(["b","d","v","u","a"],Ordering.degrevlex)
bb,dd,vv,u,aa=D.gens()


def pivots():
    ps=compact("fullscalar",5)
    B=3*U**2-4*R-4*U-1
    H=(3*U+1)*A+U-3
    assert ps["Q4_h4"].derivative(1)==-9*A*B
    assert ps["C53_h5"].derivative(0)==30*A**2*B
    mixed=ps["C42_h5"]+ps["Q3_h5"]
    assert mixed.derivative(0)==96*A*H
    assert ps["Q4_h4"].degrees()[1]==ps["C53_h5"].degrees()[0]==1
    print("generic pivots: -9 A B on b, 30 A^2 B on c; C42+Q3 has 96 A H on c.")
    return ps,mixed


def fraction(p,index,numerator,denominator):
    deg=p.degrees()[index]
    if deg<=0:return p
    blocks={}
    for m,q in p.to_dict().items():
        e=m[index];mm=list(m);mm[index]=0
        blocks.setdefault(e,{})[tuple(mm)]=q
    ctx=p.context()
    return sum((ctx.from_dict(ix)*numerator**j*denominator**(deg-j) for j,ix in blocks.items()),ctx.constant(0))


def face_rows():
    src,mixed=pivots()
    source={k:src[k] for k in ("Q4_h4","Q4_h5","C53_h5","Q5_h5")}
    source["mixed"]=mixed
    # On B=H=0 the first four lower/upper compatibilities used here have no c.
    imgs=[D.constant(0),bb,dd,vv,(3*u**2-4*u-1)/4,u,aa]
    den=3*u+1
    guards=[vv,den,u-3,2*u-1]
    ps={k:clean(fraction(p.compose(*imgs),4,3-u,den),guards) for k,p in source.items()}
    return ps,guards


def test():
    ps,gs=face_rows()
    for k,q in ps.items():
        print(k,len(q),list(q.degrees()),"b",str(q.derivative(0).factor()) if k=="Q4_h5" else "",flush=True)
    E=clean(ps["Q5_h5"].derivative(1),[])
    print("flux d coefficient",E,flush=True)
    vals=dict(ps)
    single(vals,"Q5_h5","d",gs+[E])
    h4=vals["Q4_h4"]
    polys=[]
    for k,l in combinations(["Q4_h5","C53_h5","mixed"],2):
        w=clean(vals[k].resultant(vals[l],0),gs+[E])
        t=clean(h4.resultant(w,2),[u-3,3*u+1,2*u-1,E])
        print("eliminant",k,l,len(w),t.total_degree(),flush=True)
        if t:polys.append(t)
    gcd=reduce(lambda x,y:x.gcd(y),polys)
    assert gcd==u-1
    print("remaining gcd",gcd.factor(),flush=True)
    def rem(q):return clean(divmod(q,E)[1],[])
    f=rem(ps["Q5_h5"])
    print("flux on E",f,flush=True)
    assert f.degrees()[2]==1
    qs={k:rem(f.resultant(rem(p),2)) for k,p in ps.items() if k!="Q5_h5"}
    for k,l in combinations(["Q4_h5","C53_h5","mixed"],2):
        br=rem(qs[k].resultant(qs[l],0));t=rem(qs["Q4_h4"].resultant(br,1))
        print("E=0 final gcd",k,l,t.gcd(E),flush=True)
        if t.gcd(E)==1:break
    else:raise AssertionError("unresolved zero flux pivot")
    src=compact("fullscalar",5)
    img=[c,b,d,v,RING.constant(fmpq(-1,2)),RING.constant(1),RING.constant(fmpq(1,2))]
    one={k:q for k,p in src.items() if (q:=clean(p.compose(*img),[v]))}
    single(one,"Q5_h5","d",[v])
    single(one,"Q4_h5","b",[v])
    pair=[one[k] for k in ("C53_h5","Q4_h4")]
    assert all(all(t<=0 or n=="v" for n,t in zip(RING.names(),p.degrees())) for p in pair)
    assert pair[0].gcd(pair[1])==1
    print("u=1: scalar degrees",[p.total_degree() for p in pair],"gcd 1")
    print("GENERIC_B_AND_H_ZERO_EXCLUDED")


if __name__=="__main__":test()
