module

public import QS.Defs.CertElim

@[expose] public section

namespace QS.Cert

/-- In packed (u,v,z,r) coordinates, require q to involve only v,r with v-degree at
most d. At r=5 its ascending dense coefficients must have nonzero last entry and equal
the specified positive multiple of the univariate gcd operand. -/
noncomputable def lineAtFive (q : CPoly) (d content : ℕ) (operand : Elim) : Bool :=
  (do
    let cs ← q.foldlM (fun (cs : List ℤ) (t : ℤ × ℕ) => do
      let v := digit t.2 1
      let r := digit t.2 3
      if t.2 != v * 256 + r * 256^3 || v > d then none else
        return cs.modify v (fun c => c + t.1 * (5 : ℤ)^r)) (List.replicate (d+1) (0 : ℤ))
    let operandCoeffs ← densifyE operand
    return content > 0 && lastZ cs != 0 && cs == operandCoeffs.map (fun z => (content : ℤ) * z)
    ).getD false

end QS.Cert
