# Last updated 2026-11-27 10:30 by X48
"""Exact finite base of the relative-rank-at-most-24 locus."""
from functools import lru_cache
from itertools import combinations
import pickle

from flint import fmpq_poly,nmod_poly,fmpz_mod_poly_ctx,fq_default_ctx,fq_default_poly_ctx
from i105_exact import P,FREE,Laurent,SCRATCH
from i105_order2 import load_normal,normalized_direction


def main():
    ring=Laurent(FREE)
    _,_,normal,M,_,rows,cols,*_=load_normal(ring)
    R,n=normalized_direction()
    h=fmpq_poly([0,1])
    H=336*h**4+73*h**2+7

    def inv(f):
        d,u,_=f.xgcd(H)
        assert d.degree()==0 and d
        return (u/d[0])%H

    s=(-32*h**3*(h*h+1)*inv(3*(16*h*h+1)))%H
    a=((8192*h**11+8704*h**9-1568*h**7-2240*h**5-160*h**3)
       *inv(9*(16*h*h+1)**2))%H
    v=[h,s,inv(h),inv(s),a,None,fmpq_poly([])]
    ib,ic=(ring.names.index(x) for x in FREE[1:])
    js=ring.names.index("ps")

    @lru_cache(maxsize=None)
    def power(j,e):
        if e==0:
            return fmpq_poly([1])
        k,r=divmod(e,2)
        return (power(j,k)**2*(v[j] if r else 1))%H

    def evaluate(f):
        co={}
        for mon,c in f.to_dict().items():
            res=fmpq_poly([c])
            for j,e in enumerate(mon):
                if j!=ib and e:
                    res=res*power(j,e)%H
            k=mon[ib]
            co[k]=co.get(k,fmpq_poly([]))+res
        return {k:f%H for k,f in co.items() if f%H}

    f=R.derivative(js)
    z=fmpq_poly([])
    d=evaluate(f.derivative(ic))
    f0=evaluate(f)
    assert set(d)=={0} and set(f0)<={0}
    v[ic]=(-f0.get(0,z)*inv(d[0]))%H
    power.cache_clear()
    assert not evaluate(R)
    assert all(not evaluate(R.derivative(j)) for j in [0,1,4,5,6])
    assert all(not evaluate(n[j]) for j in cols)
    print("quartic",H,"s",s,"a",a,"c",v[ic],flush=True)
    print("R, gradient of R, and active n vanish over Q[H]",flush=True)
    F=[[evaluate(M[i][j]) for j in cols] for i in rows]
    count=0
    for x,y in combinations(F,2):
        for j,k in combinations(range(3),2):
            co={}
            for j0,k0,sign in [(j,k,1),(k,j,-1)]:
                for u,c0 in x[j0].items():
                    for w,c1 in y[k0].items():
                        co[u+w]=(co.get(u+w,z)+sign*c0*c1)%H
            assert not any(co.values()),(j,k,co)
            count+=1
    print("exact vanishing of all",count,"2x2 minors, b arbitrary",flush=True)
    assert all(int(c.q)%P for pol in v if pol is not None for c in pol.coeffs())
    def red(f):
        return nmod_poly([int(c.p)*pow(int(c.q),-1,P)%P for c in f.coeffs()],P)
    mod=red(H)
    assert mod.gcd(mod.derivative()).degree()==0
    assert all(mod.gcd(red(f)).degree()==0 for f in [h,s,16*h*h+1,h*h+1])
    print("residue quartic degrees",[f.degree() for f,_ in mod.factor()[1]],
          "and all required inverses are p-units",flush=True)
    with (SCRATCH/"i105_k1_chart.pkl").open("wb") as obj:
        pickle.dump((H.coeffs(),[f.coeffs() if f is not None else None for f in v]),obj)
    aug=[row+[evaluate(-M[i][-1])] for row,i in zip(F,rows)]
    for phi,_ in mod.factor()[1]:
        K=fq_default_ctx(modulus=fmpz_mod_poly_ctx(P)([int(c) for c in phi.coeffs()]))
        pol=fq_default_poly_ctx(K)

        def conv(f):
            return pol([K([int(c) for c in red(f.get(i,z)).coeffs()])
                        for i in range(max(f.keys(),default=0)+1)])

        B=[list(map(conv,row)) for row in aug]
        jg=pol.zero()
        for row in B:
            for f in row[:3]:
                jg=jg.gcd(f)
        cg=pol.zero()
        for x,y in combinations(B,2):
            for i,j in combinations(range(4),2):
                cg=cg.gcd(x[i]*y[j]-x[j]*y[i])
        print("quartic residue factor",[int(c) for c in phi.coeffs()],
              "relative entry gcd degree",jg.degree(),
              "augmented 2-minor gcd degree",cg.degree(),flush=True)


if __name__=="__main__":
    main()
