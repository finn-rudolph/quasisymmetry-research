module

public import QS.Proofs.GermPoleJetCheck
public import QS.Proofs.GermCellOrbit
import Mathlib.Tactic.IntervalCases

/-! Interpretation of the jet specialization at an arbitrary chart point in a field. -/

@[expose] public section
namespace QS.GermPole
open ChartCalc Cert Cert.ChartJet TStar ChartRows

noncomputable section
variable {F : Type*} [Field F] [Algebra ℂ F] [CharZero F] (k : Constants ℂ)
  (ψ : ChartRing →ₐ[ℂ] F)

def sourceArg (i : ℕ) : F :=
  if i < 18 then ψ (chartVal k (baseSlot i))
  else if i < 28 then
    ψ (coord (if jetSide i then .d else .c)) * ψ (ringJet k (jetSide i) (jetLevel i))
  else if i = 28 then ψ (row k 1) else if i = 29 then ψ (row k 2) else 0

private theorem mapMono (v : ℕ → ChartRing) (m : ℕ) :
    ψ (mono v m) = mono (fun i => ψ (v i)) m := by simp [mono]

private theorem mapEval (v : ℕ → ChartRing) (p : CPoly) :
    ψ (eval v p) = eval (fun i => ψ (v i)) p := by
  simp [eval, map_list_sum, List.map_map, Function.comp_def, mapMono]

private theorem packed_represents {p : CPoly} {d n : ℕ} {z : ChartRing}
    (hd : 0 < d) (h : Packed k p d n z) :
    (⟨p,d,n⟩ : Frac).Represents (fun i => ψ (chartVal k i)) B (ψ z) := by
  refine ⟨hd,?_⟩
  rw [← mapEval]
  change eval (chartVal k) p = _ at h
  rw [h,map_mul,map_mul,map_pow,map_natCast,mapMono]
  ring

private theorem packedJet_spec (b : Bool) (j : ℕ) (p : Frac) (h : packedJet b j = some p) :
    p.Represents (fun i => ψ (chartVal k i)) B (ψ (ringJet k b j)) := by
  unfold packedJet at h
  split at h <;> cases h
  · exact packed_represents k ψ (by decide) (packed_r1 k)
  · exact packed_represents k ψ (by decide) (packed_s1 k)
  · exact packed_represents k ψ (by decide) (packed_r2 k)
  · exact packed_represents k ψ (by decide) (packed_s2 k)
  · exact packed_represents k ψ (by decide) (packed_r3 k)
  · exact packed_represents k ψ (by decide) (packed_s3 k)
  · exact packed_represents k ψ (by decide) (packed_r4 k)
  · exact packed_represents k ψ (by decide) (packed_s4 k)
  · exact packed_represents k ψ (by decide) (packed_r5 k)
  · exact packed_represents k ψ (by decide) (packed_s5 k)

private theorem mono_B (x : ℕ → F) : mono x B = x 0^4*x 1^4*x 2^4 := by
  rw [mono_eq_prod_of_lt x (N := 3) (by decide)]
  norm_num [Finset.prod_range_succ, digit, B]

private theorem mono_B_fourth (x : ℕ → F) : mono x 1052688 = mono x B ^ 4 := by
  rw [mono_B, mono_eq_prod_of_lt x (N := 3) (by decide)]
  norm_num [Finset.prod_range_succ, digit]
  ring

private theorem packedRow (j : Fin 4) (P : CPoly)
    (ht : checkTable x91Alph 1052688 1 (rowTable j) P = true)
    (hd : (rowTable j).scale * 1024 = 1) :
    (⟨P,1024,4⟩ : Frac).Represents (fun i => ψ (chartVal k i)) B (ψ (row k j)) := by
  refine ⟨show 0 < 1024 by decide, ?_⟩
  change eval _ P = _
  rw [← mapEval, chart_table k ht, numerator_eq k _ 1024 hd]
  simp only [Int.cast_one, one_mul, map_mul, map_natCast, mapMono, mono_B_fourth]
  change _ = ψ (proj (specialize k (rowTable j))) * _ * _
  ring

theorem packedArg_spec (i : ℕ) (p : Frac) (h : packedArg i = some p) :
    p.Represents (fun i => ψ (chartVal k i)) B (sourceArg k ψ i) := by
  unfold packedArg at h
  unfold sourceArg
  split at h <;> rename_i h₁
  · cases h
    rw [if_pos h₁]
    exact Frac.represents_letter _ _ _
  rw [if_neg h₁]
  split at h <;> rename_i h₂
  · rw [if_pos h₂]
    obtain ⟨q,hq,hp⟩ := Option.bind_eq_some_iff.mp h
    have hh := packedJet_spec k ψ _ _ q hq
    cases e : jetSide i <;> simp only [e, Bool.false_eq_true, ite_true, ite_false] at hp ⊢ <;>
      exact (Frac.represents_letter (fun j => ψ (chartVal k j)) B _).mul (e ▸ hh) hp
  rw [if_neg h₂]
  split at h <;> rename_i h₃
  · cases h
    rw [if_pos h₃]
    exact packedRow k ψ 1 _ ChartRowCert.W12Table (by decide +kernel)
  rw [if_neg h₃]
  split at h <;> cases h
  rw [if_pos (by assumption)]
  exact packedRow k ψ 2 _ ChartRowCert.W21Table (by decide +kernel)

theorem source_error_zero (a : Source) (ha : a.check = true) :
    a.error.value (sourceArg k ψ) = 0 := by
  let x := fun i => ψ (chartVal k i)
  have hB : mono x B ≠ 0 := by
    rw [mono_B]
    exact mul_ne_zero (mul_ne_zero (pow_ne_zero _ (isUnit_coord_t.map ψ).ne_zero)
      (pow_ne_zero _ (isUnit_coord_c.map ψ).ne_zero)) (pow_ne_zero _ (isUnit_coord_d.map ψ).ne_zero)
  unfold Source.check at ha
  split at ha
  · rename_i p hp
    exact (Expr.specialize_spec hB (packedArg_spec k ψ) _ hp).eq_zero hB ha
  · exact Bool.noConfusion ha

end
end QS.GermPole
