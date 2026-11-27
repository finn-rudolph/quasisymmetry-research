# Last updated 2026-11-27 10:30 by X48
"""Measure the two rational R=D=0 charts and their K0 cuts."""
from flint import nmod_poly
from qslib import msolve
from i105_exact import FREE, P, SCRATCH
from i105_k0_chart import chart, substitute
from i105_geometry import primitive, shape


def main():
    ring,R,nums,_,cols,_,D,*_=chart(P)
    h,s=(ring.v[n] for n in ("ph","ps"))
    js,ja=(ring.names.index(n) for n in ("ps","e3_1"))
    sd=D.derivative(js)
    sn=s*sd-D
    a=ring.v["e3_1"]

    def eliminate_s(f):
        return primitive(substitute(ring.clear(f)[0],js,sn,sd,ring),ring)

    rr=eliminate_s(R)
    factors=[f for f,e in rr.factor()[1]]
    print("D=0 pivot",sd,"substitution factors",[(shape(f),f.degrees()[ja]) for f in factors],flush=True)
    for i,r in enumerate(factors):
        assert r.degrees()[ja]==1
        ad=r.derivative(ja)
        an=a*ad-r
        def project(f):
            return primitive(substitute(eliminate_s(f),ja,an,ad,ring),ring)
        eqs=[project(nums[j]) for j in cols]
        eqs=list(filter(bool,eqs))
        print("chart",i,"K0 numerator factors",
              [[(shape(f),e) for f,e in g.factor()[1]] for g in eqs],flush=True)
        if not eqs:
            continue
        path=SCRATCH/f"i105_R_D_K0_{i}.ms"
        hvars=["ph",*FREE[1:]]
        # D=0 with h,s units gives h(h^2+1)(16h^2+1) nonzero.
        w=msolve.write_input(path,eqs,P,hvars,guards=[h*(h*h+1)*(16*h*h+1)],guard_weight=1)
        print("input",w.sha256,flush=True)
        result=msolve.run_msolve(path,timeout=60,threads=4,mode="g2",linalg=2)
        print(result.summary(),flush=True)
        if not result.answer.ok:
            raise SystemExit(3)
        print("vdim",result.answer.vdim(),
              "leading monomials",result.answer.leading_monomials()[:18],flush=True)
        hv=3
        def sample(f, j, fixed):
            values=list(ring.ctx.gens())
            for k,b in fixed.items():
                values[k]=ring.ctx.constant(b)
            f=f.compose(*values)
            assert not f or all(not d or k==j for k,d in enumerate(f.degrees()))
            if not f:
                return nmod_poly([],P)
            co=[0]*(f.degrees()[j]+1)
            for m,b in f.to_dict().items():
                co[m[j]]=int(b)
            return nmod_poly(co,P)
        def ratio(top,den,j):
            return int(sample(top,j,{0:hv})[0])*pow(int(sample(den,j,{0:hv})[0]),-1,P)%P
        hs0=ratio(sn,sd,js)
        aa=ratio(an,ad,ja)
        jb,jc=(ring.names.index(x) for x in FREE[1:])
        for fix,sol in [(jc,jb),(jb,jc)]:
            f=nmod_poly([],P)
            for pol in eqs:
                f=f.gcd(sample(pol,sol,{0:hv,fix:0}))
            roots=f.roots() if f else [(0,1)]
            if not roots:
                continue
            b,c=(int(roots[0][0]),0) if sol==jb else (0,int(roots[0][0]))
            print("K0 sample h s a b c",hv,int(hs0),int(aa),b,c,flush=True)
            break


if __name__=="__main__":
    main()
