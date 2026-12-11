"""Emit the C2-to-C3 ties as part of stored_sums.py --family C2.

The C2 sums have one common denominator per syzygy. C3 stores primitive
integer rows. Account for both scalings before clearing this new identity.
"""
import math

from stored_c3 import SOURCES, corrected
from stored_elim import primitive
from stored_io import Modules
from stored_series import packed


def emit(pos, boundary, state, syzygies, identities, refs):
    where = "".join(map(str,pos))
    mod = "NZeroC2Corrections"+where
    ns = "QS.Cert.Data."+mod
    inputs = [p for p in SOURCES if "minors" not in p and "gen_sha256" not in p]
    inputs.extend(["lean/QS/Data/NZeroC2Lifts.lean", f"lean/QS/Data/NZeroC3Full{where}.lean"])
    mods = Modules("stored_sums.py", inputs)
    names = state[0].context().names()
    state_scale = [primitive(f,names)[0] for f in state[:9]]
    docs, conditions, proofs = [], [], []
    for i,(rel,(_,products)) in enumerate(zip(syzygies,identities,strict=True)):
        rows = sorted({t[0] for t in rel})
        common = math.lcm(*(packed(l)[0]*packed(b)[0] for l,b in products))
        weights, factors = [], []
        for j,(lift,b) in zip(rows,products,strict=True):
            dl,ts = packed(lift)
            db = packed(b)[0]
            stored = tuple((n*(common//(dl*db)),m) for n,m in ts)
            factors.append(refs[stored])
            weights.append(state_scale[j]*db/common)
        correction = corrected(rel,boundary,state)
        assert correction
        correction_scale = primitive(correction,names)[0]
        denom = math.lcm(*(x.denominator for x in [correction_scale,*weights]))
        # Put the possibly unsorted C3 list in mulP's first argument. Each of its
        # monomials then shifts a sorted C2 coefficient, or the one-term h.
        c = int(denom*correction_scale)
        assert c > 0
        pairs = [f"(full{where}P{9+i}, [({c}, 256^4)])"]
        for j,weight,factor in zip(rows,weights,factors,strict=True):
            z = int(denom*weight)
            assert z > 0
            pairs.append(f"(full{where}P{j}, shiftP (-{z}) 0 (atGZero {factor}))")
        docs.append(f"-- Lift {i}, state rows {rows}.\ndef sum{i} : List (CPoly × CPoly) :=\n  ["+
                    ",\n   ".join(pairs)+"]")
        cond = f"Cert.checkSum Cert.Data.{mod}.sum{i} = true"
        conditions.append(cond)
        proofs.append(f"private theorem lift{i} : {cond} := by decide +kernel")
    hd = (f"@[expose] public section\n\nnamespace {ns}\n\nopen QS.Cert.Data.C3\n\nnoncomputable section\n\n"
          "/-- At g=0 only the terms with zero fifth digit survive in (a,u,v,e,g). -/\n"
          "def atGZero (p : CPoly) : CPoly := p.filter fun t => t.2 < 256^4\n\n")
    label = (f"M160 n0/lifts9.json and state_ranks9.py at {pos}, five C2 lifts at g=0 give "
             "h times the corrected C3 generators after the primitive row scalings")
    mods.write("Data",mod,["QS.Data.NZeroC2Lifts",f"QS.Data.NZeroC3Full{where}"],
               hd+"\n\n".join(docs)+"\n\nend\n\nend "+ns,f"`{ns}.sum0` through `sum4`",label)
    st = mod+"Accept"
    mods.write("Statements",st,["QS.Data."+mod],"@[expose] public section\n\nnamespace QS\n\n"
               f"/-- {label}. -/\ndef {st} : Prop :=\n  "+" ∧\n  ".join(conditions)+"\n\nend QS",
               f"`QS.{st}`",label)
    mods.write("Proofs",st,["QS.Statements."+st],"namespace QS\n\n"+"\n\n".join(proofs)+
               f"\n\npublic theorem {st}.proof : {st} := ⟨"+
               ", ".join(f"lift{i}" for i in range(len(proofs)))+"⟩\n\nend QS","","")
    mods.register()
    print(mod, len(proofs), flush=True)
