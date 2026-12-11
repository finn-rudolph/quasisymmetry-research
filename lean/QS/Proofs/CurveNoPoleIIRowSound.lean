module

public import QS.Proofs.CurveNoPoleIIRowCheck
public import QS.Proofs.CurveNoPoleIIJets
public import QS.Proofs.ChartRowAlphabet
import QS.Proofs.EightRowsAreFour
import Mathlib.Tactic

@[expose] public section
namespace QS.CurveNoPoleIIProof
open ChartCalc Cert Cert.ChartJet TStar ChartRows

noncomputable section
variable {k : Constants ℂ} (c : Canonical k) [CharZero (LaurentSeries ℂ)]

def packedPoint (i : ℕ) := c.φ (chartVal k i)

theorem bias_ne_zero : mono (packedPoint c) B ≠ 0 := by
  rw [mono_eq_prod_of_lt _ (N := 3) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit,B,packedPoint,chartVal]
  exact ⟨⟨(isUnit_coord_t.map c.φ).ne_zero,(isUnit_coord_c.map c.φ).ne_zero⟩,
    (isUnit_coord_d.map c.φ).ne_zero⟩

private theorem packedRep {p : CPoly} {d n : ℕ} {z : ChartRing}
    (hd : 0 < d) (h : Packed k p d n z) :
    (⟨p,d,n⟩ : Frac).Represents (packedPoint c) B (c.φ z) := by
  refine ⟨hd,?_⟩
  calc
    _ = (d : LaurentSeries ℂ) * mono (packedPoint c) B ^ n * c.φ z :=
      ChartRowCert.packed_point k c.φ h
    _ = _ := (mul_comm _ _).trans (mul_assoc _ _ _).symm

private theorem jetArg_spec (i : ℕ) (p : Frac) (h : jetArg i = some p) :
    p.Represents (packedPoint c) B (c.φ (ringJet k (i%2 == 1) (i/2+1))) := by
  unfold jetArg at h
  split at h <;> cases h
  · exact packedRep c (by decide) (packed_r1 k)
  · exact packedRep c (by decide) (packed_s1 k)
  · exact packedRep c (by decide) (packed_r2 k)
  · exact packedRep c (by decide) (packed_s2 k)
  · exact packedRep c (by decide) (packed_r3 k)
  · exact packedRep c (by decide) (packed_s3 k)
  · exact packedRep c (by decide) (packed_r4 k)
  · exact packedRep c (by decide) (packed_s4 k)
  · exact packedRep c (by decide) (packed_r5 k)
  · exact packedRep c (by decide) (packed_s5 k)
  · exact packedRep c (by decide) (packed_r6 k)
  · exact packedRep c (by decide) (sixthBarred_packed k)

private theorem base_value (i : Fin 24) :
    (baseExpr i).value (packedPoint c) = StationaryRows.inputs k c.φ i := by
  fin_cases i <;> first | rfl | exact inv_coord c 0 | exact inv_coord c 1 | exact inv_coord c 2

private def extended (i : ℕ) := if i = 38 then 0 else rawValue c i

private theorem rowArg_spec {r : Frac} (hr : r.Represents (packedPoint c) B 0)
    (i : ℕ) (p : Frac) (h : rowArg r i = some p) :
    p.Represents (packedPoint c) B (extended c i) := by
  unfold rowArg at h
  split at h <;> rename_i hi
  · rw [extended,if_neg (by omega),rawValue,dif_pos hi,← base_value c ⟨i,hi⟩]
    exact Expr.compile_spec _ (bias_ne_zero c) _ h
  split at h <;> rename_i hj
  · cases h
    rw [extended,if_neg (by omega),rawValue,dif_neg hi,if_pos hj]
    exact_mod_cast Frac.represents_constant (packedPoint c) B 0
  split at h <;> rename_i he
  · cases h; rw [extended,if_pos he]; exact hr
  rw [extended,if_neg he,rawValue,dif_neg hi,if_neg hj]
  have hm : (i-26)%2 = i%2 := by omega
  simpa only [hm] using jetArg_spec c _ p h

theorem packed_row_zero (j : Fin 8) {p : CPoly} {d : ℕ} (hd : 0 < d)
    (h : eval (chartVal k) p = (d : ChartRing) * Upper.bias k * row8 k j) :
    (⟨p,d,4⟩ : Frac).Represents (packedPoint c) B 0 := by
  refine ⟨hd,?_⟩
  have hz := c.germ.1 _ ((EightRowsAreFour.proof k).2 j)
  change eval (fun i => c.φ (chartVal k i)) p = _
  calc
    _ = c.φ (eval (chartVal k) p) := (ChartRowCert.map_eval c.φ.toRingHom (chartVal k) p).symm
    _ = _ := by rw [h,map_mul,hz,mul_zero,zero_mul,zero_mul]

theorem row_zero {r : Frac} (hr : r.Represents (packedPoint c) B 0) (p : Cert.Place.Poly)
    (hp : p.num.all (fun t => t.2 < 256^38) = true) (hc : rowCheck r p = true) :
    p.value (rawValue c) = 0 := by
  unfold rowCheck at hc
  dsimp only at hc
  split at hc
  · rename_i q hq
    have h := (Expr.specialize_spec (bias_ne_zero c) (rowArg_spec c hr) _ hq).eq_zero
      (bias_ne_zero c) hc
    change (Expr.raw .var 38 p.num p.den).value (extended c) + -(extended c 38) = 0 at h
    rw [Expr.raw_value _ _ _ _ _ hp,show extended c 38 = 0 by rfl,neg_zero,add_zero] at h
    change eval (extended c) p.num / p.den = 0 at h
    rw [ChartRowCert.eval_eq_of_bound (extended c) (rawValue c) 38 p.num
      (fun i hi => show extended c i = rawValue c i from if_neg (by omega)) hp] at h
    exact h
  · contradiction

omit [CharZero (LaurentSeries ℂ)] in
theorem numerator_value {F : Type} [Field F] [CharZero F] (x : ℕ → F)
    (e : Expr) (p : CPoly) (hc : numeratorCheck e p = true) :
    e.value x = eval x p := by
  unfold numeratorCheck at hc
  split at hc
  · rename_i q hq
    simp only [Bool.and_eq_true,beq_iff_eq] at hc
    obtain ⟨⟨hd,ht⟩,hz⟩ := hc
    have he := (Expr.compile_spec x (B := 0) (by simp [mono_zero]) e hq).2
    rw [hd,ht,Nat.cast_one,mul_one,pow_zero,mul_one] at he
    have hv := congrArg (eval x) (isNil_eq_true hz)
    rw [eval_addP,eval_negP,eval_nil,add_neg_eq_zero] at hv
    exact he.symm.trans hv
  · contradiction

theorem factored_zero {r : Frac} (hr : r.Represents (packedPoint c) B 0) (p : Cert.Place.Poly)
    (e : Expr) (hp : p.num.all (fun t => t.2 < 256^38) = true)
    (hn : numeratorCheck e p.num = true) (hc : factoredCheck r e p.den = true) :
    p.value (rawValue c) = 0 := by
  unfold factoredCheck at hc
  dsimp only at hc
  split at hc
  · rename_i q hq
    have h := (Expr.specialize_spec (bias_ne_zero c) (rowArg_spec c hr) _ hq).eq_zero
      (bias_ne_zero c) hc
    change e.value (extended c) + -(_ * extended c 38) = 0 at h
    rw [show extended c 38 = 0 by rfl,mul_zero,neg_zero,add_zero,numerator_value _ _ _ hn,
      ChartRowCert.eval_eq_of_bound (extended c) (rawValue c) 38 p.num
        (fun i hi => show extended c i = rawValue c i from if_neg (by omega)) hp] at h
    simp [Cert.Place.Poly.value,h]
  · contradiction

end
end QS.CurveNoPoleIIProof
