module

public import QS.Proofs.CurveNoPoleIIIDescent
public import QS.Proofs.CurveNoPoleIIIRowSound
import QS.Proofs.CurveNoPoleIIIFinite
import QS.Proofs.CurveNoPoleIIIImages
import QS.Lib.CertTwistedSubstitution
import Mathlib.Tactic

namespace QS.CurveNoPoleIIIProof
open Cert Cert.Place Cert.Data TStar HahnSeries

private theorem usable (r : Row) {t : ℤ × ℕ} (ht : t ∈ r.clearing.result.num) :
    t.2 < 256^38 ∧ ∀ j, 4 ≤ j → j < 10 → digit t.2 j = 0 := by
  have h := clearing_accepted r
  simp only [checkClearing, Id.run] at h
  split at h
  · contradiction
  next hvalid =>
    split at h
    · contradiction
    next hslots =>
      simp only [Bool.not_eq_true',Bool.not_eq_false,Bool.and_eq_true] at hvalid hslots
      have hsize : r.clearing.arity = 38 := by cases r <;> rfl
      have ht' := (termsFit_spec ((Bool.and_eq_true_iff.mp hvalid.1.1.2).2) t ht).2.1
      refine ⟨hsize ▸ ht',?_⟩
      intro j hj hk
      have hj' : j ∈ [4,5,6,7,8,9] := by interval_cases j <;> decide
      exact eq_of_beq (List.all_eq_true.mp (List.all_eq_true.mp hslots t ht) j hj')

public theorem integral_false {k : Constants ℂ} (hk : k.dl*k.hF ≠ 0) (g : IntegralChart k)
    (checks : ∀ r : Row, r.compare = true) : False := by
  let : CharZero L := charZero_of_injective_ringHom (C : ℂ →+* L).injective
  let a := inputsAt k g.φ
  let x := point k a
  have hz (r : Row) : curveValue x a g.V r.series.residual = 0 := by
    set_option maxRecDepth 20000 in
    have he : r.series.residual = chartPolynomial M155Alt3FiniteSeries.images r.clearing.result := by
      cases r <;> rfl
    rw [he,chartPolynomial_value x a g.V M155Alt3FiniteSeries.images (g.φ ∘ clearingLetters k true) r.clearing.result
      (fun t ht => (usable r ht).1)]
    · exact twisted_zero k g.φ g.germ.1 r (checks r)
    · intro t ht i e hi hd
      exact image_value k g.φ g.V g.germ g.ht i e hi (by
        by_contra! h; exact hd ((usable r ht).2 i h.1 h.2))
  apply finite_contradiction x a g.V (windows k a g.integral)
    (speed_value k a g.V (speed_eq k g.φ g.V g.germ g.ht))
  · intro c hc
    simp only [finiteRows,List.mem_cons,List.not_mem_nil,or_false] at hc
    rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hz .r0xi
    · exact hz .r1w12
    · exact hz .r2w21
    · exact hz .r3h04
    · exact hz .r4h13
    · exact hz .r5h22
    · exact hz .r6h31
    · exact hz .r7h40
    · exact hz .c3
    · exact hz .cv
    · exact hz .w11
    · exact hz .da
  · exact left_ne_zero_of_mul hk
  · exact g.unitX

end QS.CurveNoPoleIIIProof
