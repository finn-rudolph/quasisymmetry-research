"""Extract transverse, flat linear and final coefficients of the ordinary rows.

The two free functions have no differential equations in these substitutions.
Every jet is differentiated before cutting to the requested power of t (Dt is
divisible by t). Lean replays the substitution and the weighted projection.
"""
from functools import lru_cache
from pathlib import Path
import re
from flint import fmpq_mpoly_ctx
import bounded_centre as bc

SOURCE_SHA = "f96981244930be3d4da109fb55be762beca3a7709316cdd12f09f1186f0dd6ff"
NAMES = ["t","x","b","h","g"] + [f"{v}{j}" for v in ("s","y") for j in range(8)]
C = fmpq_mpoly_ctx.get(tuple(NAMES))
V = C.gens()
t,x,b,h,g = V[:5]
s,y = V[5],V[13]
zero,one = C.constant(0),C.constant(1)

# The normalized H03 radial pivot, H04 transverse combination and W30 trace cancellation.
COMBOS = {
  "radial":{"C3":1}, "trace":{"W11":1},
  "pivot":{"H03":1,"C3":-38},
  "even":{"H04":1,"H03":-13,"C3":13*38-279},
  "odd":{"W30":1,"W11":-35},
}
# stage, row, absolute t cutoff, exact t divisor, set of small letters, degree cutoff.
FACES = {
    "curvedEven":("curved","even",2,1,"t",1),
    "curvedOdd":("curved","odd",2,1,"t",1),
    "parabolicEven":("parabolic","even",2,1,"t",1),
    "parabolicOdd":("parabolic","odd",2,1,"t",1),
    "pivotFirst":("flat","pivot",2,1,"y",1),
    "pivotLinear":("flat","pivot",3,1,"all",2),
    "radialLinear":("flat","radial",3,1,"all",2),
    "traceLinear":("flat","trace",2,0,"all",2),
    "lastPivot":("last","pivot",3,2,"t",1),
    "lastRadial":("last","radial",3,2,"t",1),
    "lastTrace":("last","trace",3,2,"t",1),
    "lastOdd":("last","odd",4,3,"t",1),
}

def cut(p,n):
    return C.from_dict({m:a for m,a in p.terms() if m[0]<n})

@lru_cache(None)
def source(row):
    text=(bc.OUT/"BoundedCentreRows.lean").read_text()
    parts=text.split(f"def {row}_0")[1].split(f"def {row} :")[0]
    return [(int(a) if sig=="ofNat" else -int(a)-1,int(m))
            for sig,a,m in re.findall(r"Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)",parts)]

@lru_cache(None)
def substitution(stage,n):
    S=t**(2 if stage=="last" else 1)*s
    Y=t**(2 if stage=="last" else 0)*y
    H=h if stage=="curved" else zero
    G=g if stage=="parabolic" else zero
    speeds = [2*t*(S-x), H-x*x+2*b*t*Y-b*b*t*t, zero,zero,zero]
    for j in [5,13]:
        speeds.extend([*V[j+1:j+8],zero])
    def der(p):
        return cut(sum((q*p.derivative(i) for i,q in enumerate(speeds) if q),zero),n)
    A,B=2*S,2*Y
    out=[t,x]
    for _ in range(7):
        out.extend([A,B])
        A,B=der(A),der(B)
    return out+[b,H,5*H,11*H,6*H,4*one,G,-4*one,-2*G,-G**2,8*one,6*G,4*G**2,2*G**3]

def coefficient(stage,combo,n,lo,weights,degree):
    vals=substitution(stage,n)
    result=zero
    for row,scale in COMBOS[combo].items():
        for a,m in source(row):
            if m%256>=n:
                continue
            v=one*a*scale
            for j in range(len(vals)):
                e=bc.certfmt.digit(m,j)
                if e:
                    v=cut(v*vals[j]**e,n)
                if not v:
                    break
            result+=v
    assert all(m[0]>=lo for m,_ in result.terms())
    result=result//t**lo
    def weight(m):
        return m[0]+(sum(m[13:]) if weights=="y" else sum(m[5:]) if weights=="all" else 0)
    return C.from_dict({m:a for m,a in result.terms() if weight(m)<degree})

def main():
    assert bc.sha256((bc.OUT/"BoundedCentreRows.lean").read_bytes()).hexdigest()==SOURCE_SHA
    ds=[]
    for name, spec in FACES.items():
        f=coefficient(*spec)
        vals=bc.encoded(f)
        assert max(abs(a) for a,_ in vals)<2**64
        ds.extend([bc.certfmt.lean_poly(name,vals),bc.readable(name+"Value",vals)])
        print(name,f)
    path=bc.OUT/"BoundedCentreCoefficients.lean"
    # Keep both the command and source beside their output hash in the register.
    bc.module("BoundedCentreCoefficients","\n\n".join(ds),"Bounded transverse and flat chart coefficients")
    path.write_text(path.read_text().replace("lean/gen/bounded_centre.py","lean/gen/bounded_coefficients.py"))
    reg=bc.ROOT/"lean/STATEMENTS.md"
    ls=reg.read_text().splitlines()
    key="| `QS/Data/BoundedCentreCoefficients.lean` |"
    reg.write_text("\n".join(re.sub(r"SHA-256 `[0-9a-f]{64}`",f"SHA-256 `{bc.sha256(path.read_bytes()).hexdigest()}`",
                        line.replace("lean/gen/bounded_centre.py","lean/gen/bounded_coefficients.py"))
                        if line.startswith(key) else line for line in ls)+"\n")

if __name__=="__main__":
    main()
