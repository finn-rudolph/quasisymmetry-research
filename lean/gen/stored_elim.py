"""Convert actual elimination operands of the named certificates to frozen forms 7a and 7b.

SW_CORES=12-15 SW_MEM_GB=4 swarm/sw run X106 lean/gen/stored_elim.py
--family chooses M152, M155, C8 or M164. In M152 the full chart contains the alt2 branch.
Track the existing reader's state to read the operands, without modifying its input or steps.
FLINT computes the signed Sylvester resultant on primitive integer operands. A positive
rational scale on either operand is recorded; the printed eliminant retains its full content.
"""
import argparse
import hashlib
import inspect
import json
import math
import re
import sys
from fractions import Fraction

from flint import fmpq_mpoly_ctx, fmpz_mpoly_ctx, fmpz_poly

import cert_elim_det as fmt
from stored_closings import reader, ratio
from stored_io import ROOT, Modules, ls

MERSENNE = fmt.MERSENNE + [9941, 11213, 19937, 21701, 23209, 44497, 86243, 110503, 132049, 216091]
SRC = ROOT / "swarm"
HEADER = "@[expose] public section\n\nnamespace QS.Cert.Data.{}\n\nnoncomputable section\n\n"


def primitive(f, names):
    all_names = list(f.context().names())
    rem = [all_names.index(n) for n in names]
    assert all(d <= 0 or v in names for v, d in zip(all_names, f.degrees(), strict=True))
    terms = {tuple(int(e[i]) for i in rem): ratio(c) for e, c in f.terms()}
    den = math.lcm(*(c.denominator for c in terms.values()))
    numerators = {e:int(c*den) for e,c in terms.items()}
    g = math.gcd(*numerators.values()) or 1
    return Fraction(g,den), {e:c//g for e,c in numerators.items()}


def elim_text(es):
    return ls(f"({fmt.zlit(c)}, {ls(e)})" for c,e in es)


def ident(text):
    return "".join(re.findall("[A-Za-z0-9]+", text))


def header(mod, doc):
    return HEADER.format(mod) + f"/-! {doc} -/\n\n"


def write_elim(mods, mod, c, comment):
    name = "QS.Cert.Data." + mod
    body = header(mod, comment)
    imports = ["QS.Defs.CertElim"]
    # Split at term boundaries if the eliminant itself needs more than one data file.
    parts, block = [], []
    size = 0
    for t in c["elim"]:
        cost = len(elim_text([t]))
        if size + cost > 1_300_000:
            parts.append(block)
            block, size = [], 0
        block.append(t)
        size += cost
    parts.append(block)
    for i, part in enumerate(parts):
        bn = "band" + str(i)
        defn = f"def {bn} : Elim :=\n  {elim_text(part)}"
        if len(parts) == 1:
            body += defn + "\n\n"
        else:
            partmod = mod + "Part" + str(i)
            mods.write("Data", partmod, ["QS.Defs.CertElim"], header(mod, comment) + defn +
                       "\n\nend\n\nend " + name, f"`{name}.{bn}`", comment)
            imports.append("QS.Data." + partmod)
    body += f"""def cert : ResCert where
  r := {c['r']}
  f := {ls(fmt.cpoly(p) for p in c['f'])}
  g := {ls(fmt.cpoly(p) for p in c['g'])}
  content := {fmt.zlit(c['content'])}
  elim := {ls('band'+str(i) for i in range(len(parts)))}.flatten
  K := {c['K']}

end

end {name}"""
    mods.write("Data", mod, imports, body, f"`{name}.cert`", comment)


def run_resultant(mods, mod, f, g, elim_var, label):
    used = [s for s,i,j in zip(f.context().names(), f.degrees(), g.degrees(), strict=True) if max(i,j)>0]
    names = [v for v in used if v != elim_var]
    sf, F = primitive(f, [elim_var]+names)
    sg, G = primitive(g, [elim_var]+names)
    R = fmpz_mpoly_ctx.get(tuple([elim_var]+names))
    F, G = R.from_dict(F), R.from_dict(G)
    E = F.resultant(G, elim_var)
    d = math.gcd(*(int(c) for _,c in E.terms())) or 1
    es = [(int(c)//d, list(map(int, e[1:]))) for e,c in E.terms()]
    def coeffs(f):
        result = [[] for _ in range(int(f.degrees()[0])+1)]
        for e,c in f.terms():
            assert max(e[1:], default=0) < 256
            result[int(e[0])].append((int(c), sum(int(a)<<(8*i) for i,a in enumerate(e[1:]))))
        return [sorted(p, key=lambda t:t[1]) for p in result]
    c = dict(r=len(names), f=coeffs(F), g=coeffs(G), elim=es, content=d)
    Ds = fmt.res_bounds(c)
    end = [D+1 for D in Ds]
    def bound(p):
        return fmt.eval_at(end, [(abs(z), m) for z,m in p])
    N = len(c["f"])+len(c["g"])-2
    bound_bits = (math.factorial(N)*max(bound(p) for p in c["f"]+c["g"])**N +
                  d*fmt.elim_at(end, [(abs(z), e) for z,e in es])).bit_length()+1
    c["K"] = next(k for k in MERSENNE if k >= bound_bits)
    assert fmt.res_head(c)
    count = math.prod(end)
    note = f"{label}; eliminate {elim_var}, remaining variables {names}; source operands equal {sf}, {sg} times the stored integer operands, respectively."
    write_elim(mods, mod, c, note)
    cert = f"Cert.Data.{mod}.cert"
    st = mod+"Accept"
    mods.write("Statements", st, ["QS.Data."+mod], f"""@[expose] public section

namespace QS

/-- {label}. The frozen checker accepts the eliminant on its full degree grid. -/
def {st} : Prop :=
  Cert.resHead {cert} = true ∧ ∀ w ∈ Cert.resPoints {cert}, Cert.resAt {cert} w = true

end QS""", f"`QS.{st}`", label)
    # The frozen grid is fixed. No change of coordinates and no removal of exceptional points.
    from stored_checker_replay import grid_proof
    proof, imports = grid_proof(mod, Ds, c["K"])
    mods.write("Proofs",st,["QS.Statements."+st],proof,"","",proof_imports=imports)
    print(mod, names, "orders", len(c['f'])-1, len(c['g'])-1, "grid", end, count, "K", c['K'], flush=True)


def run_gcd(mods, mod, polys, label):
    names = list(polys[0].context().names())
    used = [v for j,v in enumerate(names) if any(p.degrees()[j]>0 for p in polys)]
    assert len(used)<=1
    def univ(p):
        _, d = primitive(p, used)
        return fmpz_poly([d.get((j,) if used else (), 0) for j in range(1+max((sum(e) for e in d), default=0))])
    fs = [univ(p) for p in polys]
    left = fs[0]
    ns = "QS.Cert.Data." + mod
    ds, conditions, proofs = [], [], []
    for i,right in enumerate(fs[1:]):
        common = left.gcd(right)
        s1, s2 = left // common, right // common
        def ints(p): return [int(z) for z in p.coeffs()]
        def es(p): return [(z, [k]) for k,z in enumerate(ints(p)) if z]
        c = dict(p=65521, P1=es(left), P2=es(right), G1=ints(common), G2=ints(common), S1=ints(s1), S2=ints(s2))
        assert fmt.coprime_check(c), (mod, i)
        nm = f"cert{i}"
        ds.append(f"""def {nm} : CoprimeCert where
  p := 65521
  P1 := {elim_text(c['P1'])}
  P2 := {elim_text(c['P2'])}
  G1 := {fmt.zlist(c['G1'])}
  G2 := {fmt.zlist(c['G2'])}
  S1 := {fmt.zlist(c['S1'])}
  S2 := {fmt.zlist(c['S2'])}""")
        conditions.append(f"Cert.coprimeCheck Cert.Data.{mod}.{nm} = true")
        proofs.append(f"private theorem factor{i} : {conditions[-1]} := by decide +kernel")
        left = common
    imports = ["QS.Defs.CertElim"]
    if sum(map(len,ds)) > 1_600_000:
        # A single large terminal gcd repeats both operands in its factor checks.
        # Store each ascending list in chunks and derive the sparse lists by indexing
        # their coefficients. These are exactly the P1/P2 used in the small encoding.
        assert len(ds)==1
        common = fs[0].gcd(fs[1])
        docs = []
        for tag,v in [("input1",fs[0]),("input2",fs[1]),("factor",common),
                      ("cofactor1",fs[0]//common),("cofactor2",fs[1]//common)]:
            cs = list(v.coeffs())
            chunks = []
            for off in range(0,len(cs),64):
                nm = tag+"Chunk"+str(off//64)
                chunk_mod = mod+nm[0].upper()+nm[1:]
                block = f"def {nm} : List ℤ := {fmt.zlist(cs[off:off+64])}"
                mods.write("Data",chunk_mod,["QS.Defs.CertElim"],header(mod,label)+block+"\n\nend\n\nend "+ns,
                           f"`{ns}.{nm}`",label)
                imports.append("QS.Data."+chunk_mod)
                chunks.append(nm)
            docs.append(f"def {tag} : List ℤ := {ls(chunks)}.flatten")
        docs.append("""def sparse (zs : List ℤ) : Elim :=
  zs.zipIdx.filterMap fun (z,i) => if z = 0 then none else some (z,[i])

def cert0 : CoprimeCert where
  p := 65521
  P1 := sparse input1
  P2 := sparse input2
  G1 := factor
  G2 := factor
  S1 := cofactor1
  S2 := cofactor2""")
        ds=docs
    mods.write("Data", mod, imports, header(mod, label) + "\n\n".join(ds) + "\n\nend\n\nend " + ns,
               f"`{ns}.cert0` and consecutive gcd steps", label)
    st = mod+"Accept"
    deps=["QS.Data."+mod]
    proof_deps=["QS.Statements."+st]
    lemmas=["factor"+str(i) for i in range(len(proofs))]
    if mod in ("M164LineGCD","M164EliminantGCD"):
        for factor in ("G1","G2"):
            conditions.append(f"Cert.Data.{mod}.cert0.{factor} = [1]")
            lemmas.append("rfl")
    if mod=="M164LineGCD":
        for link in ("M164Q30AtFiveAccept","M164Q41AtFiveAccept","M164A30RemainderAccept"):
            deps.append("QS.Statements."+link)
            proof_deps.append("QS.Proofs."+link)
            conditions.append(link)
            lemmas.append(link+".proof")
    mods.write("Statements", st, deps,
               f"@[expose] public section\n\nnamespace QS\n\n/-- {label}. The frozen gcd checks accept. -/\ndef {st} : Prop :=\n  " +
               " ∧\n  ".join(conditions) + "\n\nend QS",f"`QS.{st}`",label)
    pf = lemmas[0] if len(lemmas)==1 else "⟨" + ", ".join(lemmas) + "⟩"
    mods.write("Proofs",st,proof_deps,"namespace QS\n\n"+"\n\n".join(proofs)+
               f"\n\npublic theorem {st}.proof : {st} := {pf}\n\nend QS","","")
    print(mod, "gcd", len(proofs), "steps", flush=True)


def curve(family, only=None):
    filename = "curve_ii_full" if family=="M152" else "alt1_R1_finite"
    path = SRC/family/"cert"/(filename+".json")
    inputs = json.loads(path.read_text())["input"]
    files = [path, path.parents[1]/"check.py", *((path.parent/inputs["dir"]/f).resolve() for f in inputs["sha256"])]
    mods = Modules(__file__, [str(f.relative_to(ROOT)) for f in files])
    cls = reader(path)
    # Observe each stored instruction immediately before the original reader processes it.
    lines,start = inspect.getsourcelines(cls.run_steps)
    at = start + next(i for i,l in enumerate(lines) if l.strip()=='op = st["op"]')
    def line(frame,event,arg):
        if event=="line" and frame.f_lineno==at:
            ctx = frame.f_locals
            st,eqs = ctx["st"],ctx["eqs"]
            if st["op"] in ("resultant","gcd"):
                label = f"{family}/{filename} {ctx['label']} step {st['name']}"
                mod = family + "Elim" + ident(st["name"])
                if st["op"]=="resultant":
                    if only and mod != only: return line
                    run_resultant(mods,mod,eqs[st["a"]],eqs[st["b"]],st["var"],label)
                else:
                    # M152 uses 'g' at three different leaves.
                    mod += "Step"+str(len(gcds))
                    gcds.append(mod)
                    if only and mod != only: return line
                    run_gcd(mods,mod,[eqs[n] for n in st["eqs"]],label)
                mods.register()
        return line
    def calls(frame,event,arg):
        return line if frame.f_code is cls.run_steps.__code__ else None
    gcds = []
    sys.settrace(calls)
    try:
        cls(path).run()
    finally:
        sys.settrace(None)


def c8():
    path = "swarm/X89/collision_certificate.txt"
    mods = Modules(__file__, [path])
    g, data = fmt.parse_x89()
    pc, qc, guard, printed = data["(1, 2, 3)"]
    ctx = fmpq_mpoly_ctx.get(("Y","g"))
    def flint(cs):
        return ctx.from_dict({(i,int(m[0])):int(z) for i,p in enumerate(cs) for m,z in p.terms() if z})
    f,h = flint(pc), flint(qc)
    actual = f.resultant(h, "Y")
    _, raw = primitive(actual, ["g"])
    ref = {(int(m[0]),):int(z) for m,z in printed.terms() if z}
    assert raw==ref, "the printed C8 primitive must keep its sign"
    run_resultant(mods, "NZeroC8Res123", f,h,"Y", "X89 collision_certificate.txt, M165 C8 at (1,2,3)")
    mods.register()


def centre(only=None):
    sys.path.insert(0, str(ROOT/"swarm/M164/cert"))
    from polyparse import parse
    source = "swarm/M164/cert/phi.txt"
    log = "swarm/M164/cert/G_cert.txt"
    mods = Modules(__file__, [source,log,"swarm/M164/cert/G_cert.py","swarm/M164/cert/polyparse.py"])
    assert mods.hashes[source] == "0aa08ac6760611369092c7d7ee86304e4a659dda6160d91b1145259a15452130"
    phi = {n:parse(re.sub(r"\ba\b","u",s)) for n,s in
           (l.split(" ",1) for l in (ROOT/source).read_text().splitlines() if l and not l.startswith("#"))}
    ref = (ROOT/log).read_text()
    special = []
    for n,k in [("RA","N30"),("RB","M31_41")]:
        f,g = phi["N31"], phi[k]
        res = f.resultant(g,"v")
        spec = res.subs({"r":5})
        for name,p in [(n,res),(n+"(5)",spec)]:
            h = hashlib.sha256((str(p).replace("u","a")+"\n").encode()).hexdigest()
            assert any(line.startswith(name+" sha256") and h in line for line in ref.splitlines()), name
        special.append(spec)
        if only in (None,"M164"+n):
            run_resultant(mods,"M164"+n,f,g,"v","M164 G_cert step 5, generic "+n+" (u denotes a)")
            mods.register()
    if only in (None,"M164EliminantGCD"):
        run_gcd(mods,"M164EliminantGCD",special,"M164 G_cert step 5, gcd of RA(5,a) and RB(5,a)")
    mods.register()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--family", choices=["M152","M155","C8","M164"])
    ap.add_argument("--only-step", help="one exact M152/M155/M164 output module; retain all original source steps")
    args = ap.parse_args()
    for family in ([args.family] if args.family else ["C8","M152","M155","M164"]):
        if family == "C8":
            c8()
        elif family == "M164":
            centre(args.only_step)
        else:
            curve(family,args.only_step)
