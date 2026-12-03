"""First residual on the skew chart is linear in rr=(Re w)^2."""

from mixed_reduced import universal
from fractions import Fraction
import argparse

par=argparse.ArgumentParser()
par.add_argument("--n",type=int,default=5)
par.add_argument("--p",type=int,default=0)
par.add_argument("--show",action="store_true")
par.add_argument("--degenerate",action="store_true")
par.add_argument("--std",action="store_true")
par.add_argument("--resultants",action="store_true")
par.add_argument("--secs",type=int,default=6)
op=par.parse_args()
names,rows,guard=universal("skew",op.n,op.p)
_,_,_,F=rows[0]
ctx=F.context()
rr,t,g,l=ctx.gens()
C=F.derivative("rr")
D=F-C*rr
assert C and not C.derivative("rr") and not D.derivative("rr")
print("leading", C.factor(),flush=True)
for line in (g+3*ctx.constant(1)/2,ctx.constant(1)/2-g):
    # composition via dictionary; FLINT compose takes positional target polynomials
    B=D.compose(rr,t,g,line)
    print("degenerate",line,B.factor(),flush=True)
if op.degenerate:
    from qslib import singular
    L=g+3*ctx.constant(1)/2
    B=D.compose(rr,t,g,L)
    A=B.derivative("t")
    V=-(B-A*t)
    print("rational T",V.factor(),A.factor(),flush=True)
    assert (A*V) and not (V*A).derivative("t")
    faces=[]
    originals=[]
    for m,k,j,f in rows[1:]:
        f=f.compose(rr,t,g,L)
        M=int(f.degrees()[1])
        coeffs=[ctx.constant(0) for _ in range(M+1)]
        for (er,et,eg,_),val in f.terms():
            coeffs[et]+=val*rr**er*g**eg
        f=sum((v*V**i*A**(M-i) for i,v in enumerate(coeffs)),ctx.constant(0))
        if not f: continue
        for fac in [g,rr,A]+[fac for fac,k in V.factor()[1]]:
            while not f%fac: f=f//fac
        faces.append({(e[0],e[2]):v for e,v in f.terms()})
        originals.append(f)
        print("boundary",m,k,j,len(f),f.degrees(),flush=True)
    if op.resultants:
        common=None
        for f in originals[1:]:
            elim=originals[0].resultant(f,"rr")
            if not elim: continue
            common=elim if common is None else common.gcd(elim)
            print("gcd",elim.degrees(),common.factor() if common.degrees()[2]<16 else common.degrees(),flush=True)
            for fac in [g,A]+[fac for fac,k in V.factor()[1]]:
                while not common%fac: common=common//fac
            if common.is_constant():
                print("PASS: characteristic-zero exclusion on the full singular leading chart",flush=True)
                break
        else:
            print("UNFINISHED: surviving gcd",common.factor() if common is not None else "zero",flush=True)
            raise SystemExit(3)
    if op.std:
        scr=singular.ring(op.p,["rr","g"])+singular.ideal(faces,["rr","g"],op.p)
        scr+="ideal G=std(I);"+singular.emit("G","G")
        ans=singular.run(scr,timeout=op.secs,max_rss_gb=1.3)
        print(ans.summary(),flush=True)
        if not ans.ok: print("UNFINISHED: no basis");raise SystemExit(3)
        print("basis",ans.value("G"),flush=True)
    raise SystemExit(0)
for m,k,j,f in rows[1:]:
    M=int(f.degrees()[0])
    cols=[ctx.constant(0) for _ in range(M+1)]
    for e,v in f.terms():
        i,et,eg,el=e
        cols[i]+=v*t**et*g**eg*l**el
    f=sum((cols[i]*(-D)**i*C**(M-i) for i in range(M+1)),ctx.constant(0))
    for fac in [g,2*g-2*l+3,2*g+2*l-1]:
        while f and not f%fac: f=f//fac
    print("resultant",m,k,j,M,len(f),f.degrees(),flush=True)
    if op.show and m<=5: print(f.factor(),flush=True)
