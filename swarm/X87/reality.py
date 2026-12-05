"""Real-profile consequences of the raw, unreduced full-speed rows."""
import json
from flint import fmpq_mpoly,fmpq_mpoly_ctx,Ordering
from full_jets import FullPole
from pole_paths import SCRATCH


def check():
    data=json.loads((SCRATCH/"full7.json").read_text())
    names=data["names"];ctx=fmpq_mpoly_ctx.get(names,Ordering.lex);g=dict(zip(names,ctx.gens()))
    nu,I,d,X=(g[s] for s in ("nu","I2","d","X1"))
    lower=FullPole(7)
    lower.val["j2"]=nu*d/2
    pending={key:fmpq_mpoly(q,ctx) for key,q in data["raw"].items()
             if int(key.split("_h")[1])<=2 and key!="Ric_h2"}
    assert fmpq_mpoly(data["raw"]["Ric_h2"],ctx)==1-X**2+2*X*g["P1"]-2*g["T1"]-2*g["X2"]
    unknowns=["b02","b20","pp","c30"]
    while pending:
        pending={k:p for k,q in pending.items() if (p:=lower.image(q))}
        if not pending:break
        assert any(lower.pivot(q,s,k) for k,q in sorted(pending.items(),key=lambda x:len(x[1])) for s in unknowns)
    assert all(lower.val[s]==fmpq_mpoly(data["solved"][s],ctx) for s in unknowns)
    print("Unrestricted raw boundary rows reproduce b02, b20, pp, c30 by unit pivots:",lower.pivots)
    i=nu*I
    P=fmpq_mpoly(data["solved"]["pp"],ctx)
    I4=fmpq_mpoly(data["solved"]["I4"],ctx)
    assert 4*nu*I4+i*P+2*d*P-6*d*i-P+d*nu**2*X==0
    print("4 nu I4 = -i p - 2 d p + 6 d i + p - d nu^2 X")
    odd=["e13","e31","g05","g23","g41"]
    indices=[names.index(s) for s in odd]
    total=0
    for key,expr in data["raw"].items():
        p=fmpq_mpoly(expr,ctx)
        assert all(sum(m[k] for k in indices)<=1 for m in p.monoms())
        if key.startswith(("Ric_","Q2_","C32_")):
            assert all(p.degrees()[k]<=0 for k in indices)
        total+=1
    print(total,"raw nonzero coefficients jointly affine in",odd)
    print("Riccati, Q2 and C32 use no quartic or quintic odd constants.")
    print("FULLSPEED_REALITY_AND_AVERAGING_CERTIFIED")


if __name__=="__main__":
    check()
