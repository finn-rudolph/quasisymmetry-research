"""M164 step 5: specialize both checked generic eliminants at r=5 and link the gcd inputs.

SW_CORES=12-15 SW_MEM_GB=6 swarm/sw run X106 lean/gen/stored_specialize.py
"""
import math
import re
import sys

from stored_io import ROOT, Modules
from stored_elim import primitive
from cert_elim_det import zlit

def line_at_five(mods,name,q,index):
    """Use step 4's packed numerator and the actual specialized gcd operand."""
    from stored_series import packed
    den,_=packed(q)
    degree=int(q.degrees()[1])
    specialized=(den*q).subs({"r":5})
    content,_=primitive(specialized,["v"])
    assert int(specialized.degrees()[1])==degree and content.denominator==1 and content>0
    mod="M164"+name.upper()+"AtFive"
    st=mod+"Accept"
    label=(f"M164 G_cert step 4, {name} at r=5 retains v-degree {degree} "
           "and is a positive multiple of the corresponding gcd operand")
    cond=(f"Cert.lineAtFive Cert.Data.M164LineDivision.{name} {degree} {content.numerator} "
          f"Cert.Data.M164LineGCD.cert0.P{index} = true")
    mods.write("Statements",st,["QS.Defs.CertLineSpecialize","QS.Data.M164LineDivision","QS.Data.M164LineGCD"],
               "@[expose] public section\n\nnamespace QS\n\n"
               f"/-- {label}. -/\ndef {st} : Prop :=\n  {cond}\n\nend QS",f"`QS.{st}`",label)
    mods.write("Proofs",st,["QS.Statements."+st],f"namespace QS\n\npublic theorem {st}.proof : {st} := by\n"
               f"  unfold {st}\n  decide +kernel\n\nend QS","","")

def main():
    sys.path.insert(0,str(ROOT/"swarm/M164/cert"))
    from polyparse import parse
    sources=["swarm/M164/cert/phi.txt","swarm/M164/cert/G_cert.txt","swarm/M164/cert/G_cert.py","swarm/M164/cert/polyparse.py"]
    mods=Modules(__file__,sources)
    pp={s:parse(re.sub(r"\ba\b","u",p)) for s,p in (l.split(" ",1) for l in (ROOT/sources[0]).read_text().splitlines() if l and not l.startswith("#"))}
    for i,(n,k) in enumerate([("RA","N30"),("RB","M31_41")],1):
        res=pp["N31"].resultant(pp[k],"v")
        _, terms=primitive(res,["u","r"])
        d=max(a for a,r in terms)
        cs=[sum(c*5**r for (j,r),c in terms.items() if j==a) for a in range(d+1)]
        content=math.gcd(*cs)
        _,spec=primitive(res.subs({"r":5}),["u"])
        assert cs[-1] and cs==[content*spec.get((i,),0) for i in range(d+1)]
        mod="M164"+n+"AtFive"
        ns="QS.Cert.Data."+mod
        body=f"""@[expose] public section

namespace {ns}

noncomputable section

/-- Substitute r=5 in the full list of terms (a-degree, r-degree), preserving the degree bound. -/
def specialized : Option (List ℤ) :=
  QS.Cert.Data.M164{n}.cert.elim.foldlM (fun cs t => do
    let [a,r] := t.2 | none
    if a > {d} then none else
      return cs.modify a (fun old => old + t.1 * (5:ℤ)^r)) (List.replicate {d+1} 0)

def agrees : Bool := (do
  let cs ← specialized
  let q ← densifyE QS.Cert.Data.M164EliminantGCD.cert0.P{i}
  return cs == q.map (fun z => ({zlit(content)}) * z) && cs.getLast? != some 0).getD false

end

end {ns}"""
        claim=f"M164 G_cert step 5, {n} at r=5 with a-degree {d} retained and the recorded positive content"
        mods.write("Data",mod,["QS.Data.M164"+n,"QS.Data.M164EliminantGCD"],body,f"`{ns}.agrees`",claim)
        st=mod+"Accept"
        mods.write("Statements",st,["QS.Data."+mod],"@[expose] public section\n\nnamespace QS\n\n"
                   f"/-- {claim}. The specialized polynomial is precisely the operand of the gcd test. -/\n"
                   f"def {st} : Prop := Cert.Data.{mod}.agrees = true\n\nend QS",f"`QS.{st}`",claim)
        depth=(f"-- Specializing this {len(terms)}-term eliminant exceeds Lean's default kernel recursion depth.\n"
               "set_option maxRecDepth 16384 in\n") if n=="RA" else ""
        mods.write("Proofs",st,["QS.Statements."+st],f"namespace QS\n\n{depth}public theorem {st}.proof : {st} := by\n"
                   f"  unfold {st}\n  decide +kernel\n\nend QS","","")
    mods.register()

if __name__=="__main__":
    main()
