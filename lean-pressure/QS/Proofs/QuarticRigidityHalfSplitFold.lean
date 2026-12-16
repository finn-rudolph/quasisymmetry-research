module

public import QS.Proofs.QuarticRigidityHalfSplit

/-! Split a product over consecutive ranges of its left table. Process
each range with the original right fold and the already normalized
suffix as accumulator, including all intermediate keys. -/

@[expose] public section

namespace QS.Quartic.Ellipse.Half.Split

open QS.Cert PressureInput

noncomputable section

def rest (n i : ℕ) (a b : OTab) : OTab :=
  product n (a.map fun t => (t.1, t.2.drop i)) b

def block (n i len : ℕ) : OTab → OTab → OTab → OTab
  | some (_,T), some (_,U), some (N,R) =>
    some (N, (thT n (mulAll ((T.drop i).take len) U)).foldr insT R)
  | _, _, _ => none

theorem block_eq {n i len : ℕ} {x y r : OTab}
    (h : rest n (i + len) x y = r) : rest n i x y = block n i len x y r := by
  subst r
  rcases x with _ | ⟨N,T⟩ <;> rcases y with _ | ⟨M,U⟩ <;> try rfl
  simp only [rest, product, Option.map_some, block, normT, thT, mulAll, ← List.foldr_append,
    ← List.filter_append, ← List.flatMap_append, ← List.drop_drop, List.take_append_drop]

theorem rest_zero {n : ℕ} {x y r : OTab} (h : rest n 0 x y = r) : product n x y = r := by
  rcases x with _ | ⟨N,T⟩ <;> simpa only [rest, Option.map_none, Option.map_some, List.drop_zero]
    using h

end

end QS.Quartic.Ellipse.Half.Split
