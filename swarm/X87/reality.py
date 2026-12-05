"""Real-profile consequences of the raw, unreduced full-speed rows."""
import json
from flint import fmpq_mpoly,fmpq_mpoly_ctx,Ordering
from pole_paths import SCRATCH


def check():
    data=json.loads((SCRATCH/"full7.json").read_text())
    names=data["names"];ctx=fmpq_mpoly_ctx.get(names,Ordering.lex);g=dict(zip(names,ctx.gens()))
    nu,I,d,X=(g[s] for s in ("nu","I2","d","X1"))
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
