# Last updated 2026-11-27 11:02 by X48
"""Classify the exact Z2A1SQ finite algebra by full quadratic compatibility."""
import argparse
from hashlib import sha256
from pathlib import Path
import re

from qslib import msolve,singular,weights
from i105_exact import P,SCRATCH

SOURCE=SCRATCH/"i105_wall_A1_p2_m0156_square_g16.ms"
ALTERNATE=SCRATCH/"i105_wall_A1_p0_t015_t056_square_g1.ms"
SOURCE_HASH="70928b8ea14be13d9e8df0281395e42d8a94f9dd8098d9dc1dcdc35448e6465c"
ALTERNATE_HASH="785d12870c796c7b88920dc3a7273e61f56e981cb8e35fdc3d3061e7938c4fc8"
L=("ph*(36692*ph^2+47175*ph+53891)*ps^2"
   "+(ph^4+24898*ph^3+9746*ph^2+24038*ph+37219)*ps"
   "+2621*ph^4+43244*ph^3+819*ph^2+25717*ph")


def unweight_basis(polynomial):
    def contract(match):
        exponent,remainder=divmod(int(match[2] or 1),16)
        if remainder:
            raise ValueError(f"unexpected guard exponent in {match[0]}")
        return match[1]+(f"^{exponent}" if exponent!=1 else "")
    return re.sub(r"\b(zg[01])(?:\^(\d+))?\b",contract,polynomial.replace(" ",""))


def terms_text(polynomial,variables):
    terms=[]
    for powers,coefficient in polynomial.items():
        factors=[str(coefficient)]
        for name,e in zip(variables,powers):
            if e:
                factors.append(f"{name}^{e}" if e!=1 else name)
        terms.append("*".join(factors))
    return "+".join(terms) or "0"


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("basis",type=Path)
    args=p.parse_args()
    basis=msolve.read_answer(args.basis,mode="g2")
    assert basis.ok and not basis.is_unit and basis.char==P
    print("basis SHA-256",sha256(args.basis.read_bytes()).hexdigest(),flush=True)
    normal=",\n".join(map(unweight_basis,basis.basis))
    source,s_hash=weights.read_input(SOURCE)
    alternate,a_hash=weights.read_input(ALTERNATE)
    assert (s_hash,a_hash)==(SOURCE_HASH,ALTERNATE_HASH)
    assert source.variables==alternate.variables==basis.variables==(
        "zg0","zg1","ph","ps","e5_1","e6_4")
    originals=",\n".join(unweight_basis(terms_text(f,source.variables)) for f in source.polys)
    compatibility=[]
    for f in alternate.polys:
        if not any(m[0] or m[1] for m in f):
            compatibility.append(terms_text(f,alternate.variables))
    assert len(compatibility)==13
    tests=",\n".join(compatibility)
    script=f"""
ring cc={P},({','.join(basis.variables)}),wp(16,16,1,1,1,1);
ideal projected={normal};
attrib(projected,"isSB",1);
ideal originals={originals};
ideal more={tests};
poly A2=32*ph^2-16*ph-3;
poly L={L};
proc supported_on(poly f, ideal g, int length)
{{
  poly v=1;
  f=reduce(f,g);
  while (length>0)
  {{
    if (length%2) {{ v=reduce(v*f,g); }}
    length=length div 2;
    if (length>0) {{ f=reduce(f*f,g); }}
  }}
  return(v==0);
}}
print("projected length"); print(vdim(projected));
print("source normal forms"); print(size(reduce(originals,projected)));
print("projected support lies in A2*L=0"); print(supported_on(A2*L,projected,317));
option(redSB);
ideal compatible=std(projected+reduce(more,projected));
print("compatible length"); print(vdim(compatible));
print("compatible support lies in A2=0"); print(supported_on(A2,compatible,317));
"""
    result=singular.run(script,timeout=180,script_path=SCRATCH/"i105_a1_algebra.sing")
    if not result.ok:
        raise SystemExit(result.reason+"\n"+result.output[-6000:])
    print(result.output.strip(),flush=True)
    lines=result.output.splitlines()
    assert lines[lines.index("projected length")+1]=="317"
    assert lines[lines.index("source normal forms")+1]=="0"


if __name__=="__main__":
    main()
