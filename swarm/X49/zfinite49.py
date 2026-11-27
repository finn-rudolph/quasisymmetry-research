# Last updated 2026-11-27 12:26 by X49
"""Contract the finite off-Q algebra and convert to lexicographic order."""
from pathlib import Path
from hashlib import sha256
from flint import nmod_poly
from qslib import singular,msolve
from edge49 import P

path = Path("swarm/X49/scratch/ZUNIT-offQ.ms")
g = msolve.read_answer(path.with_suffix(".ms.out"),mode="g2")
data = msolve.parse_input(path.read_text())
names = ("Y","z","h","s","iv")
weights = (4,2,1,1,4)
assert g.ok and g.char==P and tuple(g.variables)==names and tuple(data.variables)==names


def contract(f):
    assert all(all(a%b==0 for a,b in zip(m,weights)) for m in f)
    return {tuple(a//b for a,b in zip(m,weights)):c for m,c in f.items()}


basis = [contract(msolve.parse_polynomial(f,names)) for f in g.basis]
rows = [contract(f) for f in data.polys]
script = [singular.ring(P,names,order="wp(4,2,1,1,4)",name="rWeighted"),
          singular.ideal(basis,names,char=P,name="B"),
          singular.ideal(rows,names,char=P,name="A"),
          'attrib(B,"isSB",1);',
          singular.emit("dimension","dim(B)"),
          singular.emit("length","vdim(B)"),
          singular.emit("inputNF","size(reduce(A,B))"),
          singular.ring(P,("iv","Y","z","s","h"),order="lp",name="rLex"),
          "option(redSB); ideal L=fglm(rWeighted,B);",
          singular.emit("lexSize","size(L)"),
          singular.emit("hProjection","string(L[1])"),
          singular.emit("lex","string(L)")]
ans = singular.run("\n".join(script),timeout=180,cores="4-7",max_rss_gb=2.5)
if not ans.ok:
    print(ans.summary(),ans.reason,flush=True)
    raise SystemExit(3)
out = ans.values
assert out["inputNF"]=="0" and out["dimension"]=="0"
terms = msolve.parse_polynomial(out["hProjection"],("h",))
d = max(e[0] for e in terms)
coeffs = [0]*(d+1)
for (i,),c in terms.items():
    coeffs[i] = int(c)%P
poly = nmod_poly(coeffs,P)
_,fac = poly.factor()
lex = out["lex"]+"\n"
dest = path.with_name("ZUNIT-offQ-lex.txt")
dest.write_text(lex)
print(ans.summary(),
      {k:v for k,v in out.items() if k not in {"hProjection","lex"}},flush=True)
print("h degree",d,"distinct roots",sum(f.degree() for f,_ in fac),
      "factor degrees and multiplicities",sorted((f.degree(),e) for f,e in fac),flush=True)
print("lex sha256",sha256(lex.encode()).hexdigest(),flush=True)
