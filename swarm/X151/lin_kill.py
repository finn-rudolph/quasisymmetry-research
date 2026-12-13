"""Cubic local obstruction for linear divergent spin."""
from lin_elim import ind
from lin_full import *
def test(src=None):
    if src is None:src=load(3)
    det=ind(src)
    assert all(v<=0 for v in sy.Poly(det,sy.Symbol("R")).ground_roots())
    r=lin2(src,True)
    g=r.g
    print("order1",*[r.show(z[-1]) for z in (r.X,r.V,r.U)],flush=True)
    y2=r.step(2,0)
    i4=r.pivot(y2['M'],'I4')
    r.replace(dict(I4=i4))
    y2=r.plug(y2,dict(I4=i4))
    y3=r.step(3,0)
    n,ni,W,S=(g[j] for j in ('nu','ni','W','S'))
    # remove the S factor of the imaginary part
    polys=[r.map(r.red(z),S=r.one)-r.map(r.red(z),S=r.zero) for z in (y3['C43'],y3['M'],n**2*y3['Q4'],n*y3['C42'])]
    polys.append(r.red(W*ni*y2['C43']))
    polys.append(n)
    assert r.red(polys[0]-polys[1]*463232/11133+polys[3]/3-polys[4]*1237/433569-n*602796/1237)==0
    print("sizes",list(map(len,polys)),flush=True)
    terms=[v.to_dict() for v in polys]
    allm=sorted({h for y in terms for h in y})
    mat=sy.Matrix([[sy.Rational(str(z.get(mon,0))) for z in terms] for mon in allm])
    for l in mat.nullspace():print(list(l),flush=True)
    for cols in [[0,1,2,4,5],[0,1,3,4,5]]:
        h=mat[:,cols].nullspace()
        assert any(z[-1] for z in h)
        for z in h:
            if z[0] and z[-1]:print("relation",cols,[sy.cancel(u/z[0]) for u in z],flush=True)
if __name__=='__main__':test()
