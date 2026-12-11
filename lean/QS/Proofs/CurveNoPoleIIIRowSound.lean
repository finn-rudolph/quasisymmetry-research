module

public import QS.Proofs.CurveNoPoleIIIBarred
public import QS.Proofs.CurveNoPoleIIIChart
public import QS.Lib.CertTwistedLetters
import QS.Proofs.CertTwistClearSound
import QS.Proofs.EightRowsAreFour
import QS.Proofs.Places
import QS.Proofs.CertA1
import QS.Lib.FrenetRows
import QS.Proofs.M155ClearingR0XiAccept
import QS.Proofs.M155ClearingR1W12Accept
import QS.Proofs.M155ClearingR2W21Accept
import QS.Proofs.M155ClearingR3H04Accept
import QS.Proofs.M155ClearingR4H13Accept
import QS.Proofs.M155ClearingR5H22Accept
import QS.Proofs.M155ClearingR6H31Accept
import QS.Proofs.M155ClearingR7H40Accept
import QS.Proofs.M155ClearingC3Accept
import QS.Proofs.M155ClearingCvAccept
import QS.Proofs.M155ClearingW11Accept
import QS.Proofs.M155ClearingDaAccept
import Mathlib.Tactic

/-! Interpretation of the true-jet comparison and M155's twisted clearing at a germ. -/

public section
namespace QS.CurveNoPoleIIIProof
open TStar Cert Cert.ChartJet Cert.Place Cert.Data ChartCalc
noncomputable section
variable {F : Type*} [Field F] [Algebra ℂ F]

omit [Algebra ℂ F] in
private theorem mono_bias (v : ℕ → F) : mono v B = v 0^4*v 1^4*v 2^4 := by
  rw [mono_eq_prod_of_lt v (N := 3) (by decide)]
  norm_num [Finset.prod_range_succ,digit,B]

private theorem mapEval (φ : ChartRing →ₐ[ℂ] F) (v : ℕ → ChartRing) (f : CPoly) :
    φ (Cert.eval v f) = Cert.eval (φ ∘ v) f := by
  simp [Cert.eval,map_list_sum,List.map_map,Function.comp_def,mono]

private theorem packed_source [CharZero F] (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F)
    {P : CPoly} {d n : ℕ} {z : ChartRing} (hd : 0 < d) (hp : Packed k P d n z) :
    (⟨P,d,n⟩ : Frac).Represents (φ ∘ chartVal k) B (φ z) := by
  refine ⟨hd,?_⟩
  rw [← mapEval]
  change Cert.eval (chartVal k) P = _ at hp
  rw [hp,map_mul,map_mul,map_pow,map_natCast]
  have hm : φ (mono (chartVal k) B) = mono (φ ∘ chartVal k) B := by simp [mono]
  rw [hm]; ring

private theorem baseLetters [CharZero F] (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F)
    (i : ℕ) (hi : i < 24) :
    (baseExpr i).value (φ ∘ chartVal k) = φ (clearingLetters k false i) := by
  have inv (a b : ChartRing) (h : a*b=1) : (φ a)⁻¹ = φ b :=
    (eq_inv_of_mul_eq_one_right (by rw [← map_mul,h,map_one])).symm
  interval_cases i <;> first
    | rfl
    | exact inv _ _ (coord_t_mul_inv)
    | exact inv _ _ (coord_c_mul_inv)
    | exact inv _ _ (coord_d_mul_inv)

private theorem packed_letters [CharZero F] (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F)
    (hB : mono (φ ∘ chartVal k) B ≠ 0) (i : ℕ) (f : Frac) (hf : packedLetter i = some f) :
    f.Represents (φ ∘ chartVal k) B (φ (clearingLetters k false i)) := by
  unfold packedLetter at hf
  split at hf
  · rw [← baseLetters k φ i (by assumption)]
    exact ChartCalc.Expr.compile_spec _ hB _ hf
  next hi =>
    split at hf
    next =>
      have he := ChartCalc.Expr.compile_spec _ hB _ hf
      change f.Represents _ _ (φ (D k (coord .a)))
      convert he using 1
      rw [D_coord_a,map_sub,map_sub,map_pow,map_mul,map_mul,map_mul,map_ofNat]
      change _ = φ (algebraMap ℂ ChartRing k.hF) + -(_+_)
      simp [ChartCalc.Expr.value,chartVal,sub_eq_add_neg]
      ring
    next =>
      obtain rfl : (⟨r1,r1Den,0⟩ : Frac) = f := Option.some.inj hf
      rw [show clearingLetters k false 26 = jetR k 1 from rfl]
      simpa only [TStar.Frenet.ringJet_eq,Bool.false_eq_true, ite_false] using
        packed_source k φ (by decide) (packed_r1 k)
    next =>
      obtain rfl : (⟨s1,s1Den,0⟩ : Frac) = f := Option.some.inj hf
      rw [show clearingLetters k false 27 = jetS k 1 from rfl]
      simpa only [TStar.Frenet.ringJet_eq,ite_true] using
        packed_source k φ (by decide) (packed_s1 k)
    next =>
      obtain rfl : (⟨r2,r2Den,1⟩ : Frac) = f := Option.some.inj hf
      rw [show clearingLetters k false 28 = jetR k 2 from rfl]
      simpa only [TStar.Frenet.ringJet_eq,Bool.false_eq_true, ite_false] using
        packed_source k φ (by decide) (packed_r2 k)
    next =>
      obtain rfl : (⟨s2,s2Den,1⟩ : Frac) = f := Option.some.inj hf
      rw [show clearingLetters k false 29 = jetS k 2 from rfl]
      simpa only [TStar.Frenet.ringJet_eq,ite_true] using
        packed_source k φ (by decide) (packed_s2 k)
    next =>
      obtain rfl : (⟨r3,r3Den,2⟩ : Frac) = f := Option.some.inj hf
      rw [show clearingLetters k false 30 = jetR k 3 from rfl]
      simpa only [TStar.Frenet.ringJet_eq,Bool.false_eq_true, ite_false] using
        packed_source k φ (by decide) (packed_r3 k)
    next =>
      obtain rfl : (⟨s3,s3Den,2⟩ : Frac) = f := Option.some.inj hf
      rw [show clearingLetters k false 31 = jetS k 3 from rfl]
      simpa only [TStar.Frenet.ringJet_eq,ite_true] using
        packed_source k φ (by decide) (packed_s3 k)
    next =>
      obtain rfl : (⟨r4,r4Den,3⟩ : Frac) = f := Option.some.inj hf
      rw [show clearingLetters k false 32 = jetR k 4 from rfl]
      simpa only [TStar.Frenet.ringJet_eq,Bool.false_eq_true, ite_false] using
        packed_source k φ (by decide) (packed_r4 k)
    next =>
      obtain rfl : (⟨s4,s4Den,3⟩ : Frac) = f := Option.some.inj hf
      rw [show clearingLetters k false 33 = jetS k 4 from rfl]
      simpa only [TStar.Frenet.ringJet_eq,ite_true] using
        packed_source k φ (by decide) (packed_s4 k)
    next =>
      obtain rfl : (⟨r5,r5Den,4⟩ : Frac) = f := Option.some.inj hf
      rw [show clearingLetters k false 34 = jetR k 5 from rfl]
      simpa only [TStar.Frenet.ringJet_eq,Bool.false_eq_true, ite_false] using
        packed_source k φ (by decide) (packed_r5 k)
    next =>
      obtain rfl : (⟨s5,s5Den,4⟩ : Frac) = f := Option.some.inj hf
      rw [show clearingLetters k false 35 = jetS k 5 from rfl]
      simpa only [TStar.Frenet.ringJet_eq,ite_true] using
        packed_source k φ (by decide) (packed_s5 k)
    next =>
      obtain rfl : (⟨r6,r6Den,5⟩ : Frac) = f := Option.some.inj hf
      rw [show clearingLetters k false 36 = jetR k 6 from rfl]
      simpa only [TStar.Frenet.ringJet_eq,Bool.false_eq_true, ite_false] using
        packed_source k φ (by decide) (packed_r6 k)
    next =>
      obtain rfl : (⟨sixthBarred,512*s5Den,5⟩ : Frac) = f := Option.some.inj hf
      rw [show clearingLetters k false 37 = jetS k 6 from rfl]
      simpa only [TStar.Frenet.ringJet_eq,ite_true] using
        packed_source k φ (by decide) (sixth_packed k)
    next => exact False.elim (Option.some_ne_none f hf.symm)

private def rowTableIndex : Row → Option (Fin 8)
  | .r0xi => some 0
  | .r1w12 => some 1
  | .r2w21 => some 2
  | .r3h04 => some 3
  | .r4h13 => some 4
  | .r5h22 => some 5
  | .r6h31 => some 6
  | .r7h40 => some 7
  | _ => none

private theorem packed_table (r : Row) (j : Fin 8) (hj : rowTableIndex r = some j) :
    checkTable x91Alph 1052688 1 (rowTable8 j) r.chartFraction.num = true ∧
      (rowTable8 j).scale * (r.chartFraction.den : ℚ) = 1 ∧ 0 < r.chartFraction.den ∧
      r.chartFraction.depth = 4 := by
  cases r <;> cases hj
  all_goals refine ⟨?_,by decide +kernel,by decide,rfl⟩
  · exact Upper.bridge0
  · exact Upper.bridge1
  · exact Upper.bridge2
  · exact Upper.bridge3
  · decide +kernel
  · exact Upper.bridge5
  · exact Upper.bridge6
  · exact Upper.bridge7

private theorem chart_zero [CharZero F] (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F)
    (hg : ∀ f ∈ J k, φ f = 0) (r : Row) : r.chartFraction.Represents (φ ∘ chartVal k) B 0 := by
  cases hj : rowTableIndex r with
  | none =>
    cases r <;> first | contradiction | exact ⟨by decide,by simp [Row.chartFraction,eval_nil]⟩
  | some j =>
    obtain ⟨h,hscale,hd,_⟩ := packed_table r j hj
    have he := chart_table k h
    rw [numerator_eq k _ _ hscale] at he
    have hz : φ (proj (specialize k (rowTable8 j))) = 0 := hg _ ((EightRowsAreFour.proof k).2 j)
    refine ⟨hd,?_⟩
    change φ (proj (specialize k (rowTable8 j))) = 0 at hz
    rw [← mapEval,he,map_mul,map_mul,map_mul,hz]; simp

theorem clearing_accepted (r : Row) : checkClearing r.clearing = true := by
  cases r
  · exact M155ClearingR0XiAccept.proof
  · exact M155ClearingR1W12Accept.proof
  · exact M155ClearingR2W21Accept.proof
  · exact M155ClearingR3H04Accept.proof
  · exact M155ClearingR4H13Accept.proof
  · exact M155ClearingR5H22Accept.proof
  · exact M155ClearingR6H31Accept.proof
  · exact M155ClearingR7H40Accept.proof
  · exact M155ClearingC3Accept.proof
  · exact M155ClearingCvAccept.proof
  · exact M155ClearingW11Accept.proof
  · exact M155ClearingDaAccept.proof

/-- The checked specialization gives the vanishing of the true-jet source. -/
theorem source_zero [CharZero F] (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F)
    (hg : ∀ f ∈ J k, φ f = 0) (r : Row) (h : r.compare = true) :
    r.clearing.source.value (φ ∘ clearingLetters k false) = 0 := by
  let v := φ ∘ chartVal k
  have hb : mono v B ≠ 0 := by
    rw [mono_bias]
    exact mul_ne_zero (mul_ne_zero (pow_ne_zero _ (isUnit_coord_t.map φ).ne_zero)
      (pow_ne_zero _ (isUnit_coord_c.map φ).ne_zero)) (pow_ne_zero _ (isUnit_coord_d.map φ).ne_zero)
  let u := φ ∘ clearingLetters k false
  unfold Row.compare at h
  dsimp only at h
  split at h
  next hnone => exact False.elim (Bool.false_ne_true h)
  next a ha =>
    cases he : a.add B r.chartFraction.neg with
    | none => simp [he] at h
    | some b =>
      simp only [he,Option.map_some,Option.getD_some] at h
      have hs := ChartCalc.Expr.specialize_spec (y := u) hb (packed_letters k φ hb) _ ha
      have ha0 := (hs.add (chart_zero k φ hg r).neg he).eq_zero hb h
      have hh : r.clearing.source.num.all (fun t => t.2 < 256^38) = true := by
        cases r <;> decide +kernel
      change Cert.eval u r.clearing.source.num / r.clearing.source.den = 0
      simpa only [ChartCalc.Expr.raw_value u _ _ _ _ hh,ChartCalc.Expr.value,neg_zero,add_zero]
        using ha0

theorem twisted_zero [CharZero F] (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F)
    (hg : ∀ f ∈ J k, φ f = 0) (r : Row) (h : r.compare = true) :
    r.clearing.result.value (φ ∘ clearingLetters k true) = 0 := by
  have ha := CertTwistClearSound.proof r.clearing (clearing_accepted r) k
  change algebraMap ℚ ChartRing _ * Cert.eval (clearingLetters k true) _ =
    _ * (algebraMap ℚ ChartRing _ * Cert.eval (clearingLetters k false) _) at ha
  have he := congrArg φ ha
  have rats (q : ℚ) : φ (algebraMap ℚ ChartRing q) = (q : F) := RingHom.map_rat_algebraMap φ.toRingHom q
  simp only [map_mul,mapEval,rats] at he
  have hz := source_zero k φ hg r h
  simp only [Place.Poly.value, div_eq_inv_mul] at hz ⊢
  push_cast at he
  simpa only [one_div, hz,mul_zero] using he

end
end QS.CurveNoPoleIIIProof
