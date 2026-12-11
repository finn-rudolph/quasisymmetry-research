"""Convert the twelve common M155 twisted residuals using the referee's stored polynomial text.

SW_CORES=12-15 SW_MEM_GB=4 swarm/sw run X106 lean/gen/stored_twist.py
Coefficients Du and Dv in the referee's data have opposite signs to the lane's C3 and Cv.
"""
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

import certfmt
import cert_place as cp
from stored_io import ROOT, Modules, ls
from stored_checker_replay import clearing_proof

DIR = ROOT/"swarm/M155"
sys.path.insert(0,str(DIR/"review"))
from engine import parse_terms

TRANSLATE = {"C3":"Du","Cv":"Dv","W11":"De"}


def expanded(text, names, scale=1):
    if text.strip() in ("","0"):
        return {}
    out = {}
    for c, mon in parse_terms(text):
        assert not (set(mon)-set(names)), set(mon)-set(names)
        k = tuple(mon.get(v,0) for v in names)
        out[k] = out.get(k,0)+scale*c
    return {k:v for k,v in out.items() if v}


def jet_source(basic):
    if basic.startswith("R") or basic == "D(u) - D_u":
        return cp.jet_source(basic)
    y = re.fullmatch(r"D\(([veacd])\) - D_\1", basic).group(1)
    rhs = cp.laurent._read(cp.ROWS/"field.txt",cp.laurent.ALL)["D_"+y]
    p = {k+(0,)*(len(cp.SRC)-len(cp.LETTERS)):-v for k,v in cp.letters_of(rhs,cp.LETTERS).items()}
    lhs = {"v":"s2-v^2","e":"1/2*r3-1/2*u*r2-1/2*s3+1/2*v*s2","a":"A1","c":"c*r1+dl*t*c+2*c^2-2*c*d","d":"d*s1-dl*t*d-2*c*d+2*d^2"}[y]
    for k,v in expanded(lhs,cp.SRC).items():
        p[k] = p.get(k,0) + v
    return {k:v for k,v in p.items() if v}


def main():
    sources = sorted((DIR/"cert").glob("*.json"))
    configs = {}
    for p in sources:
        for r in json.loads(p.read_text())["residuals"]:
            data = (r["basic"],r["clear"],Fraction(r.get("scale","1")))
            name=r["name"]
            if name in configs:
                assert configs[name] == data
            configs[name] = data
    chart_fields = {"FieldC":"D(c) - D_c","FieldD":"D(d) - D_d"}
    assert all(set(chart_fields.values()) <= set(json.loads(p.read_text())["chart"]["field_check"]) for p in sources)
    configs.update({n:(expr,[0,0,0],Fraction(1)) for n,expr in chart_fields.items()})
    review = DIR/"review/twisted_rows.json"
    ref = json.loads(review.read_text())
    paths = [*sources,review,DIR/"review/twist_rows.py",DIR/"review/engine.py",cp.ROWS/"rows_jet.txt",cp.ROWS/"field.txt"]
    mods = Modules(__file__, [str(p.relative_to(ROOT)) for p in paths])
    for name,(basic,powers,scale) in configs.items():
        row = {"lane":[0,0,0],"poly":"0"} if name in chart_fields else ref[TRANSLATE.get(name,name)]
        assert powers == row["lane"]
        src = jet_source(basic)
        result = expanded(row["poly"],cp.RES,scale)
        checked = cp.clear(cp.twisted(src), *powers, scale)
        assert checked == result, name
        mod = "M155Clearing"+name.replace("_","")
        ns = "QS.Cert.Data."+mod
        hd = f"@[expose] public section\n\nnamespace {ns}\n\nopen QS.Cert.Place\nnoncomputable section\n\n"
        docs = []
        for label,p in [("source",src),("output",result)]:
            den,terms=certfmt.encode(p,depth=0)
            docs.append(certfmt.lean_poly(label+"Num",terms))
            docs.append(f"def {label} : Poly := ⟨{label}Num, {den}⟩")
        m,n,g = powers
        docs.append(f"""def cert : Clearing where
  jets := {cp.JETS}
  source := source
  cPower := {m}
  dPower := {n}
  tPower := {g}
  scaleNum := {cp.integer(scale.numerator)}
  scaleDen := {scale.denominator}
  result := output""")
        label = f"M155 {name}, {basic}, clearing powers {powers} in (c,d,t) order"
        mods.write("Data",mod,["QS.Defs.CertTwisted"],hd+"\n\n".join(docs)+"\n\nend\n\nend "+ns,f"`{ns}.cert`",label)
        st=mod+"Accept"
        mods.write("Statements",st,["QS.Data."+mod],"@[expose] public section\n\nnamespace QS\n\n"
                   f"/-- {label}. The transformed residual equals the recorded polynomial. -/\ndef {st} : Prop :=\n"
                   f"  Cert.Place.checkClearing Cert.Data.{mod}.cert = true\n\nend QS",f"`QS.{st}`",label)
        proof,imports=clearing_proof(mod,len(src))
        mods.write("Proofs",st,["QS.Statements."+st],proof,"","",proof_imports=imports)
        print(mod,len(src),len(result),flush=True)
    mods.register()


if __name__ == "__main__":
    main()
