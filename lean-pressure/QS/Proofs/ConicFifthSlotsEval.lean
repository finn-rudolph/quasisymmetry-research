module

public import QS.Data.ConicFifthSlotsFull
public import QS.Data.ConicFifthSlotsHalf
public import Mathlib.Basic.Real.Basic

/-! X313's sparse 19π evaluators (evaluation.md) as identities over ℝ. From M279
(`Lreg_eq_contraction`, `Breg_eq_contraction` of `QS/Proofs/Projected{Full,Half}Chain.lean` on branch
M279 at cabacb1, ACCEPTED in `swarm/M279/REVIEW.md` item 8), moved here by M330 so that the
chains of 23F and 23H do not import the evaluators.

At any values with A·A⁻¹ = ω·ω⁻¹ = 1, the regular full-speed test `FullSpeed.Lreg` (172800·L) and the
half-speed test `HalfSpeed.Breg` (1440·B) are the weighted sums of their slot values (`contract`). Each
slot value `slot j` is a checked sum of products of the lower slot coefficients `fac i` (`check j` in
`QS.Data.ConicFifthSlotsFull` and `Half`; `QS.Products.checkProducts_sound` reads them). That these
`fac i` are the coefficients of 19's lower shapes, and the weights 19's adjoint, is 19π. -/

public section

namespace QS.ConicFifthSlots

open QS.Cert QS.Products

/-- **19π for regular L**: `FullSpeed.Lreg` is the weighted sum of the 47 slot values. -/
theorem Full.Lreg_eq_contraction (y : ℕ → ℝ) (h01 : y 0 * y 1 = 1) (h23 : y 2 * y 3 = 1) :
    eval y FullSpeed.Lreg = (Full.contraction.map fun t => (t.map (eval y)).prod).sum :=
  (checkProducts_sound y Full.contraction FullSpeed.Lreg Full.contract h01 h23).symm

/-- **19π for regular B**: `HalfSpeed.Breg` is the weighted sum of the 58 slot values. -/
theorem Half.Breg_eq_contraction (y : ℕ → ℝ) (h01 : y 0 * y 1 = 1) (h23 : y 2 * y 3 = 1) :
    eval y HalfSpeed.Breg = (Half.contraction.map fun t => (t.map (eval y)).prod).sum :=
  (checkProducts_sound y Half.contraction HalfSpeed.Breg Half.contract h01 h23).symm

end QS.ConicFifthSlots
