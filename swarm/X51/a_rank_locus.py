# Last updated 2026-11-27 15:28 by X51
"""Factor the pole tangent components and characterize its vanishing locus."""
from a_f2 import geometry,P
from a_residue import Laurent
from qslib import singular


def exact_tangent_locus():
    r,J,Q,R,labels,v=geometry()
    h,s,ih,iss,b,e42=r.ctx.gens()
    A=17*h**3*s+24*h*h*s*s+5*h*s+3*s*s-3*h*b
    D=32*h**3*(h*h+1)+3*s*(16*h*h+1)
    unit,rem=r.divide(v[1],A)
    assert not rem and r.unit(unit)
    print("exact n_d / A",unit,flush=True)
    b0=r.norm((A+3*h*b)*ih/3)
    image=[h,s,ih,iss,b0,e42]
    for name,f in zip(("n_c","n_r","R"),[v[0],v[2],R]):
        quo,rem=r.divide(r.evaluate(f,image),D)
        assert not rem and all(int(c.q)%P for c in quo.coeffs())
        print("exact after A=0",name,"/ D:",quo,flush=True)
        if name=="n_c":
            assert r.unit(quo)


def main():
    exact_tangent_locus()
    r,J,Q,R,labels,v=geometry(P)
    h,s,ih,iss,b,e42=r.ctx.gens()
    fs=[r.clear(f)[0] for f in v]
    for name,f in zip(("n_c","n_d","n_r","R"),fs):
        print(name,"factorization",[(str(t) if len(t)<12 else len(t),e) for t,e in f.factor()[1]],flush=True)
    nd=v[1]
    p=nd.derivative(r.names.index("e3_1"))
    assert r.unit(p)
    b0=r.norm(-(nd-p*b)*r.inv(p))
    image=[h,s,ih,iss,b0,e42]
    print("tangent-zero e3_1",b0,flush=True)
    for name,a in zip(("n_c","n_r","R"),[v[0],v[2],R]):
        f=r.clear(r.evaluate(a,image))[0]
        print("after solving n_d",name,[(str(x) if len(x)<12 else len(x),m)
                                      for x,m in f.factor()[1]],flush=True)
    names=["ph","ps","e3_1","e4_2","inv"]
    # No Laurent inverse remains once each polynomial has been cleared.
    text=lambda f:singular.poly(f,r.names,P)
    script=singular.ring(P,names)+"ideal II="+",".join(map(text,fs))+",inv*ph*ps-1;\n"
    script+="""
LIB "primdec.lib";
option(redSB);
ideal BB=std(II);
print("dimension "+string(dim(BB)));
list LL=minAssGTZ(BB);
int i; int j; ideal PPx;
for(i=1;i<=size(LL);i++){
  PPx=std(LL[i]);
  print("component "+string(i)+" dim "+string(dim(PPx))+" rows "+string(size(PPx)));
  for(j=1;j<=size(PPx);j++){if(size(PPx[j])<15){print(PPx[j]);}}
}
"""
    out=singular.run(script,timeout=60)
    print(out.summary(),out.output.strip(),flush=True)
    if not out.ok:
        raise SystemExit(3)


if __name__=="__main__":
    main()
