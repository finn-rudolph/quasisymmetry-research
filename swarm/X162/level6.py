"""Exact comparison through shape degree five (ten terminal equations).

Two separate regimes. For variable transform take every profile
jet free, including c03, and no transported additions. For a forced
plateau use all six pairs and c03=0. Compare the two disk projections
before any pole or variable elimination.
"""
import sys
import traceback
import cartesian as src


def check(plateau):
    print("forced plateau" if plateau else "variable transform, particular", flush=True)
    actual = src.raw(top=5,plateau=plateau)
    assert len(actual)==10
    print("derived Cartesian terms", {key:len(f) for key,f in actual.items()}, flush=True)
    # The alternative equations are imported after the derivation.
    from rounds.R22.strategy.review.rows import Disk
    pairs = [(1,1,"a","b"),(2,2,"c","d"),(3,1,"a3","b3"),
             (3,3,"c3","d3"),(4,2,"a4","b4"),(4,4,"c4","d4")]
    extra = ["X"]+[s+str(i) for s in "PT" for i in range(13)]
    extra += [a for _,_,p,q in pairs for a in [p,q]]
    r = Disk(" ".join(extra))
    X,p,y,k,n,h,L,I2 = r.get("X P0 T0 k n h L I2")
    r.sigma=-X*h
    r.tau=y+I2-n*L**2
    r.d.update(k=k*(p-X),L=L*(X-p),X=n**2*(1+r.sigma**2+L**4)+2*n*L**2*(r.tau-I2))
    for a in "PT":
        for i in range(12):
            r.d[a+str(i)]=r.g[a+str(i+1)]
        r.block.append(a+"12")
    for order,index,a,b in pairs:
        A,B=r.get(a+" "+b)
        r.d[a],r.d[b]=-index*n*B,index*n*A
        if plateau:
            c,s=r.one,r.z
            for _ in range(index):
                c,s=r.x*c-r.y*s,r.y*c+r.x*s
            term=(A*c+B*s)*r.q**((order-index)//2)
            r.osc[order]=r.osc.get(order,r.z)+term
    if plateau:
        r.p.update(j2=0,j4=0,c03=0)
    aliases=dict(ki="L",ni="h",nu="n",x="X",u="x",v="y")
    mp=[r.g[aliases.get(name,name)] for name in src.names]
    for name,poly in zip(src.names,mp):
        if name not in {"P12","T12"}:
            assert not r.red(r.D(poly)-src.D(src.g[name]).compose(*mp)),name
    print("derivations intertwine")
    r.start(5)
    for m in range(2,6):
        expected=r.step(m)
        for name,f in expected.items():
            left=actual.pop(name)
            j2,j4,pp4=(left.degrees()[src.names.index(s)] for s in ("j2","j4","pp4"))
            assert pp4<=0
            i6={"Q5":-4*src.n,"C52":-2*src.one,"C54":-src.one}
            assert left.derivative("I6")==i6.get(name,src.zero)
            if plateau:
                assert j2<=0 and j4<=0
            diff=left.compose(*mp)-f
            print(name,"terms",len(f),"residual",len(diff),
                  "transform degrees",max(0,j2),max(0,j4),flush=True)
            assert not diff,name
    assert not actual
    print("PASS. All ten level-six rows agree identically.")


if __name__=="__main__":
    try:
        assert len(sys.argv)==2 and sys.argv[1] in ("variable","plateau")
        check(sys.argv[1]=="plateau")
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
