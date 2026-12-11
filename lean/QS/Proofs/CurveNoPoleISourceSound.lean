module

public import QS.Proofs.CurveNoPoleISourceRows
import QS.Lib.CertChart
public import QS.Lib.CertTwistedLetters
import QS.Lib.CertPlaceResidue
import QS.Proofs.Places
import QS.Proofs.ChartRowSpecialization
import QS.Proofs.EightRowsAreFour
import Mathlib.Tactic

public section
namespace QS.CurveNoPoleIProof.SourceRow
open Cert Cert.Place Cert.ChartJet TStar ChartCalc ChartRows
noncomputable section

variable {F : Type} [Field F] [CharZero F] [Algebra ℂ F] (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F)

private theorem mapEval (v : ℕ → ChartRing) (p : CPoly) :
    φ (eval v p) = eval (fun i => φ (v i)) p := by
  simp [eval,mono,map_list_sum,map_prod,List.map_map,Function.comp_def]

private theorem packed_rep {p : CPoly} {d n : ℕ} {z : ChartRing}
    (hd : 0 < d) (h : Packed k p d n z) :
    (⟨p,d,n⟩ : Frac).Represents (fun i => φ (chartVal k i)) B (φ z) := by
  refine ⟨hd,?_⟩
  rw [← mapEval]
  change eval (chartVal k) p = _ at h
  rw [h,map_mul,map_mul,map_pow,map_natCast]
  simp [mono,map_prod,mul_comm,mul_left_comm,mul_assoc]

private theorem ringJet_eq (b : Bool) (j : ℕ) :
    ringJet k b j = if b then jetS k j else jetR k j := by
  cases b <;> induction j with
  | zero => rfl
  | succ j ih =>
    cases j
    · first | exact (jetS_one k).symm | exact (jetR_one k).symm
    · simp only [Bool.false_eq_true,ite_true,ite_false] at ih ⊢
      change D k _ + _ * _ = D k _ + _ * _
      rw [ih]
      rfl

private theorem monoB (x : ℕ → F) : mono x B = x 0^4*x 1^4*x 2^4 := by
  rw [mono_eq_prod_of_lt x (N := 3) (by decide)]
  norm_num [Finset.prod_range_succ,digit,B]

private theorem bias_ne : mono (fun i => φ (chartVal k i)) B ≠ 0 := by
  rw [monoB]
  exact mul_ne_zero (mul_ne_zero (pow_ne_zero _ (isUnit_coord_t.map φ).ne_zero)
    (pow_ne_zero _ (isUnit_coord_c.map φ).ne_zero)) (pow_ne_zero _ (isUnit_coord_d.map φ).ne_zero)

private theorem phi_inv (j : Fin 3) :
    φ (proj (xi j)) = (φ (coord (position j)))⁻¹ := by
  apply eq_inv_of_mul_eq_one_right
  rw [← map_mul,coord_mul_inv,map_one]

private theorem tableCheck : ∀ i : Fin 8, checkTable x91Alph 1052688 1 (rowTable8 i) (rowNum i) = true := by
  intro i
  fin_cases i
  · exact ChartRowCert.table 0
  · exact ChartRowCert.table 1
  · exact ChartRowCert.table 2
  · exact ChartRowCert.table 3
  · decide +kernel
  · exact Upper.bridge5
  · exact Upper.bridge6
  · exact Upper.bridge7

private theorem target_rep (i : Fin 8) : (target i).Represents (fun i => φ (chartVal k i)) B
    (φ (row8 k i)) := by
  have he := chart_table k (tableCheck i)
  have hden : (rowTable8 i).scale*(rowDen i : ℚ) = 1 := by fin_cases i <;> decide +kernel
  have bias (x : ℕ → F) : mono x 1052688 = mono x B ^ 4 := by
    rw [monoB,mono_eq_prod_of_lt _ (N := 3) (by decide)]
    norm_num [Finset.prod_range_succ,digit]
    ring
  refine ⟨by fin_cases i <;> decide, ?_⟩
  change eval _ (rowNum i) = _
  rw [← mapEval,he,numerator_eq k _ _ hden]
  simp only [Int.cast_one,one_mul,map_mul,map_natCast]
  change φ (mono (chartVal k) 1052688) * _ = _
  rw [show φ (mono (chartVal k) 1052688) = mono (fun j => φ (chartVal k j)) 1052688 by simp [mono],bias]
  change _ = φ (proj (specialize k (rowTable8 i))) * (rowDen i : F) * mono (fun j => φ (chartVal k j)) B ^ 4
  ring

private theorem arg_spec (s6ok : Packed k s6 s6Den 5 (ringJet k true 6)) (i : ℕ) (p : Frac)
    (hp : arg i = some p) : p.Represents (fun j => φ (chartVal k j)) B (φ (clearingLetters k false i)) := by
  by_cases hi : i < 38
  · interval_cases i
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 0
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 1
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 2
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 3
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 4
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 5
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 6
    · change (ChartCalc.Expr.invVar 0).compile B = some p at hp
      change p.Represents _ B (φ (proj (xi 0)))
      rw [phi_inv]
      exact ChartCalc.Expr.compile_spec _ (bias_ne k φ) _ hp
    · change (ChartCalc.Expr.invVar 1).compile B = some p at hp
      change p.Represents _ B (φ (proj (xi 1)))
      rw [phi_inv]
      exact ChartCalc.Expr.compile_spec _ (bias_ne k φ) _ hp
    · change (ChartCalc.Expr.invVar 2).compile B = some p at hp
      change p.Represents _ B (φ (proj (xi 2)))
      rw [phi_inv]
      exact ChartCalc.Expr.compile_spec _ (bias_ne k φ) _ hp
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 7
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 8
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 9
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 10
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 11
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 12
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 13
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 14
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 15
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 16
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 17
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 18
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 19
    · cases hp; exact Frac.represents_letter (fun j => φ (chartVal k j)) B 20
    · change none = some p at hp; cases hp
    · change none = some p at hp; cases hp
    · cases hp
      change (⟨r1,r1Den,0⟩ : Frac).Represents _ B (φ (jetR k 1))
      have h := packed_rep k φ (by decide) (packed_r1 k)
      simpa only [ringJet_eq,Bool.false_eq_true,ite_true,ite_false] using h
    · cases hp
      change (⟨s1,s1Den,0⟩ : Frac).Represents _ B (φ (jetS k 1))
      have h := packed_rep k φ (by decide) (packed_s1 k)
      simpa only [ringJet_eq,Bool.false_eq_true,ite_true,ite_false] using h
    · cases hp
      change (⟨r2,r2Den,1⟩ : Frac).Represents _ B (φ (jetR k 2))
      have h := packed_rep k φ (by decide) (packed_r2 k)
      simpa only [ringJet_eq,Bool.false_eq_true,ite_true,ite_false] using h
    · cases hp
      change (⟨s2,s2Den,1⟩ : Frac).Represents _ B (φ (jetS k 2))
      have h := packed_rep k φ (by decide) (packed_s2 k)
      simpa only [ringJet_eq,Bool.false_eq_true,ite_true,ite_false] using h
    · cases hp
      change (⟨r3,r3Den,2⟩ : Frac).Represents _ B (φ (jetR k 3))
      have h := packed_rep k φ (by decide) (packed_r3 k)
      simpa only [ringJet_eq,Bool.false_eq_true,ite_true,ite_false] using h
    · cases hp
      change (⟨s3,s3Den,2⟩ : Frac).Represents _ B (φ (jetS k 3))
      have h := packed_rep k φ (by decide) (packed_s3 k)
      simpa only [ringJet_eq,Bool.false_eq_true,ite_true,ite_false] using h
    · cases hp
      change (⟨r4,r4Den,3⟩ : Frac).Represents _ B (φ (jetR k 4))
      have h := packed_rep k φ (by decide) (packed_r4 k)
      simpa only [ringJet_eq,Bool.false_eq_true,ite_true,ite_false] using h
    · cases hp
      change (⟨s4,s4Den,3⟩ : Frac).Represents _ B (φ (jetS k 4))
      have h := packed_rep k φ (by decide) (packed_s4 k)
      simpa only [ringJet_eq,Bool.false_eq_true,ite_true,ite_false] using h
    · cases hp
      change (⟨r5,r5Den,4⟩ : Frac).Represents _ B (φ (jetR k 5))
      have h := packed_rep k φ (by decide) (packed_r5 k)
      simpa only [ringJet_eq,Bool.false_eq_true,ite_true,ite_false] using h
    · cases hp
      change (⟨s5,s5Den,4⟩ : Frac).Represents _ B (φ (jetS k 5))
      have h := packed_rep k φ (by decide) (packed_s5 k)
      simpa only [ringJet_eq,Bool.false_eq_true,ite_true,ite_false] using h
    · cases hp
      change (⟨r6,r6Den,5⟩ : Frac).Represents _ B (φ (jetR k 6))
      have h := packed_rep k φ (by decide) (packed_r6 k)
      simpa only [ringJet_eq,Bool.false_eq_true,ite_true,ite_false] using h
    · cases hp
      change (⟨s6,s6Den,5⟩ : Frac).Represents _ B (φ (jetS k 6))
      have h := packed_rep k φ (by decide) (s6ok)
      simpa only [ringJet_eq,Bool.false_eq_true,ite_true,ite_false] using h
  · simp [arg,show ¬i<7 by omega,show ¬i<10 by omega,show ¬i<24 by omega,show ¬i<26 by omega,
      show i≠36 by omega,show i≠37 by omega,show ¬i<36 by omega] at hp

private theorem scope_ok (i : Fin 8) : (certificate i).source.num.all (fun t => t.2 < 256^38) = true := by
  fin_cases i <;> decide +kernel

/-- This comparison is valid at every field-valued point of the chart. -/
theorem source_value (s6ok : Packed k s6 s6Den 5 (ringJet k true 6)) (i : Fin 8)
    (hc : compare i = true) : φ ((certificate i).source.qeval (clearingLetters k false)) = φ (row8 k i) := by
  simp only [compare,Id.run] at hc
  split at hc
  · rename_i p hp
    split at hc
    · rename_i q hq
      have h := (ChartCalc.Expr.specialize_spec (bias_ne k φ) (arg_spec k φ s6ok) _ hp).add (target_rep k φ i).neg hq
      have eqn := h.eq_zero (bias_ne k φ) hc
      simp only [sourceExpr,ChartCalc.Expr.raw_value _ _ _ _ _ (scope_ok i),ChartCalc.Expr.value] at eqn
      have H : φ ((certificate i).source.qeval (clearingLetters k false)) =
          (certificate i).source.qeval (fun j => φ (clearingLetters k false j)) := by
        simp only [Place.Poly.qeval,map_mul,mapEval]
        change φ.toRingHom (algebraMap ℚ ChartRing _) * _ = _
        rw [RingHom.map_rat_algebraMap]
      rw [H,qeval_eq_value,Place.Poly.value]
      exact eq_of_sub_eq_zero (by simpa only [sub_eq_add_neg] using eqn)
    · simp at hc
  · simp at hc

end
end QS.CurveNoPoleIProof.SourceRow
