"""Tie the two high-degree M152 resultants, their stored W0-divisions and the last gcd.

SW_CORES=12-15 SW_MEM_GB=6 swarm/sw run X106 lean/gen/stored_univ.py
Form 7b uses unbounded univariate exponents. Its first quotient is 1; its second
factorization tests the complete divided operand of the subsequent gcd.
"""
import json
import re
from stored_io import ROOT, Modules

def main():
    source="swarm/M152/cert/curve_ii_full.json"
    data=json.loads((ROOT/source).read_text())
    def walk(x):
        if isinstance(x,dict):
            yield x
            for v in x.values(): yield from walk(v)
        elif isinstance(x,list):
            for v in x: yield from walk(v)
    srcs=[source,"swarm/M152/check.py"]
    mods=Modules(__file__,srcs)
    for st in walk(data["steps"]):
        if st.get("op")!="divide" or st["eq"] not in ("RUY3PY34","RUY3PY45"): continue
        power=int(re.fullmatch(r"W0\^(\d+)",st["by"])[1])
        op=st["eq"]
        slot=1 if op.endswith("34") else 2
        r="M152Elim"+op
        g="M152ElimgStep2"
        mod="M152Divide"+op
        ns="QS.Cert.Data."+mod
        body=f"""@[expose] public section

namespace {ns}

noncomputable section

def witness : Option CoprimeCert := do
  let q ← densifyE QS.Cert.Data.{g}.cert0.P{slot}
  let m : List ℤ := List.replicate {power} 0 ++ [1]
  return {{ p := 65521, P1 := [(1,[{power}])], P2 := QS.Cert.Data.{r}.cert.elim.reverse,
            G1 := m, G2 := m, S1 := [1], S2 := q }}

end

end {ns}"""
        label=f"M152 curve_ii_full, {op} divided by W0^{power} on W0 nonzero"
        mods.write("Data",mod,["QS.Data."+g,"QS.Data."+r],body,f"`{ns}.witness`",label)
        name=mod+"Accept"
        mods.write("Statements",name,["QS.Data."+mod],"@[expose] public section\n\nnamespace QS\n\n"
                   f"/-- {label}. The subsequent gcd operand is the full quotient of the checked primitive eliminant. -/\n"
                   f"def {name} : Prop := Cert.Data.{mod}.witness.any Cert.coprimeCheck = true\n\nend QS",f"`QS.{name}`",label)
        mods.write("Proofs",name,["QS.Statements."+name],f"namespace QS\n\npublic theorem {name}.proof : {name} := by\n"
                   f"  unfold {name}\n  decide +kernel\n\nend QS","","")
    mods.register()

if __name__=="__main__":
    main()
