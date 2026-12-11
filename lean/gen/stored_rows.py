"""M160 C1: frozen X91 word tables at dl=1 and six charged derivative checks.

SW_CORES=12-15 SW_MEM_GB=4 swarm/sw run X106 lean/gen/stored_rows.py
The source fixes dl=1. The dl digit stays in the universal chart alphabet at exponent zero.
The derivative uses a common positive field denominator and one extra bias depth.
"""
import argparse
import math
import re
from collections import defaultdict
from fractions import Fraction

import certfmt as cf
from cert_place import ROWS, laurent
from derivative_replay import ROWS as REPLAYED, public as replay_proof
from stored_c3 import SOURCES, generators, verify_rows
from stored_closings import ratio
from stored_io import ROOT, Modules, ls

NS="QS.Cert.Data.NZeroC1"
HD=f"@[expose] public section\n\nnamespace {NS}\n\nnoncomputable section\n\n"
END="\n\nend\n\nend "+NS


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--group",type=int,choices=[0,1,2])
    args=ap.parse_args()
    verify_rows()
    paths=[p for p in SOURCES if any(s in p for s in ["verify9","C3.txt","res_L45","generators.py","own.py","common.py"])]
    paths+=["swarm/M146/attach/rows/field.txt"]
    mods=Modules(__file__,paths)
    frozen="lean/QS/Data/TStar4.lean"
    seed_mods=Modules(__file__,[*paths, frozen])
    tables=(ROOT/frozen).read_text()
    names=laurent.ALL
    assert names==tuple(["t","c","d","a","u","v","e","dl",*generators.own.PROF])
    fields=laurent._read(ROWS/"field.txt",names)
    raw=generators.own.raw()
    values=[]
    for j,v in enumerate(names[:7]):
        p=defaultdict(Fraction)
        for e,c in fields["D_"+v].items():
            exp=list(e)
            exp[7]=0
            if j<3:
                exp[j]-=1
            p[tuple(exp)]+=c
        values.append(cf.encode({e:c for e,c in p.items() if c},1))
    field_den=math.lcm(*(d for d,t in values))
    docs=[]
    for j,(den,ts) in enumerate(values):
        docs.append(cf.lean_poly("f"+str(j),[(c*(field_den//den),m) for c,m in ts]))
    docs.append("def components : List (ℕ × CPoly) := "+ls(f"({j}, f{j})" for j in range(7)))
    docs.append(f"def fieldDen : ℤ := {field_den}\n\ndef bias : ℕ := {cf.B1}")
    mods.write("Data","NZeroC1Field",["QS.Defs.CertCheck"],HD+"\n\n".join(docs)+END,
               f"`{NS}.components` and common denominator","M146 field.txt with dl=1, as in X89 generators.py")
    for group in ([args.group] if args.group is not None else range(3)):
        source=generators.own.ROWS[group]
        charges={generators.own.charge_of(t) for _,t in raw[source]}
        assert len(charges)==1
        charge=0 if group==0 else charges.pop()
        saved=[]
        imports=["QS.Data.NZeroC1Field"]
        for order in range(3):
            i=3*group+order
            poly={e[:7]+(0,)+e[7:]:ratio(c) for e,c in generators.data(i)}
            den,terms=cf.encode(poly,order+1)
            chunks=[]
            for off in range(0,len(terms),4096):
                ch=f"row{i}Block{off//4096}"
                path="NZeroC1"+ch[0].upper()+ch[1:]
                mods.write("Data",path,["QS.Defs.CertCheck"],HD+cf.lean_poly(ch,terms[off:off+4096])+END,
                           f"`{NS}.{ch}`",f"M160 C1 row {i}, terms starting at {off}")
                imports.append("QS.Data."+path)
                chunks.append(ch)
            saved.append(f"def row{i} : CPoly := {ls(chunks)}.flatten\n\ndef den{i} : ℤ := {den}")
            if order==0:
                seed=("R0_Xi","R1_W12","R2_W21")[group]
                scale=re.search(rf"def {seed} : TermTable where\s+scale := (\d+) / (\d+)", tables)
                assert scale and den * Fraction(*map(int,scale.groups())) == 1
        # dF times beta (a - 2c) times the original charge.
        co=defaultdict(Fraction)
        for v,mul in [("a",1),("c",-2)]:
            if charge:
                co[tuple(int(x==v) for x in names)]=charge*mul*field_den
        d,log=cf.encode(co,1)
        assert d==1
        saved.append(cf.lean_poly("log"+str(group),log))
        mod="NZeroC1Group"+str(group)
        mods.write("Data",mod,imports,HD+"\n\n".join(saved)+END,
                   f"`{NS}.row{3*group}` and its two charged derivatives",source)
        for order in range(3):
            i=3*group+order
            st=f"NZeroC1Row{i}Accept"
            out=seed_mods if order==0 else mods
            deps=["QS.Data."+mod]
            if order==0:
                deps.extend(["QS.Defs.CertTableAtOne","QS.Defs.TStarSystem"])
                test=(f"(den{i} : ℚ) * (TStar.rowTable {group}).scale = 1 ∧\n  "
                      f"checkTableAtOne x91Alph bias 1 (TStar.rowTable {group}) 7 row{i} = true")
            else:
                test=(f"noCarry (orAll log{group}) (orAll row{i-1}) = true ∧\n  "
                      f"checkDeriv bias {order} components (shiftP den{i} 0 row{i-1})\n    "
                      f"(addP (shiftP (den{i-1} * fieldDen) 0 row{i})\n"
                      f"      (negP (mulP (shiftP den{i} 0 log{group}) row{i-1}))) = true")
            label=f"M160 C1 row {i}, {source} at derivative order {order} and dl=1"
            reading="The frozen X91 seed gives this row and its scale." if order==0 else "The stored row passes the frozen checker."
            out.write("Statements",st,deps,"@[expose] public section\n\nnamespace QS\n"
                       f"open Cert Cert.Data.NZeroC1\n\n/-- {label}. {reading} -/\n"
                       f"def {st} : Prop :=\n  {test}\n\nend QS", f"`QS.{st}`",label)
            if i in REPLAYED:
                proof,imports=replay_proof(i)
            else:
                proof=(f"namespace QS\n\npublic theorem {st}.proof : {st} := by\n"
                       f"  unfold {st}\n  decide +kernel\n\nend QS")
                imports=[]
            out.write("Proofs",st,["QS.Statements."+st],proof,"","",proof_imports=imports)
        print(group,source,charge,flush=True)
    mods.register()
    seed_mods.register()


if __name__=="__main__":
    main()
