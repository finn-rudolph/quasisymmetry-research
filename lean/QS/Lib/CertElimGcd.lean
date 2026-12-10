module

public import QS.Lib.CertElimDense
public import Mathlib.RingTheory.Polynomial.Resultant.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic.Ring

public section
namespace QS.Cert
open ModArith Polynomial

private theorem gcdLoop_sound {p : ℕ} [Fact p.Prime] (fuel : ℕ) (f g : List ℕ)
    (hf : ∀ v ∈ f, v < p) (hg : ∀ v ∈ g, v < p) (hb : (headN g : ZMod p) ≠ 0)
    (h : gcdLoop p fuel f.length g.length f g = true) : IsCoprime (descending p f) (descending p g) := by
  induction fuel generalizing f g with
  | zero => contradiction
  | succ k ih =>
    cases g with
    | nil => simp [headN] at hb
    | cons b ys =>
      change (b : ZMod p) ≠ 0 at hb
      cases f with
      | nil =>
        change Nat.beq (ys.length+1) 1 = true at h
        have hy : ys = [] := by simpa [Nat.beq_eq] using h
        subst ys
        exact ⟨0, C (b : ZMod p)⁻¹, by
          simp only [zero_mul, zero_add, descending, List.length_nil, pow_zero, mul_one, add_zero, ← map_mul, inv_mul_cancel₀ hb, map_one]⟩
      | cons a xs =>
        have ha := hf a (by simp)
        have hxs : ∀ v ∈ xs, v < p := fun v hv => hf v (by simp [hv])
        change (bif Nat.beq (xs.length+1) 0 then Nat.beq (ys.length+1) 1 else bif Nat.beq a 0 then
          gcdLoop p k xs.length (ys.length+1) xs (b::ys) else bif Nat.blt (xs.length+1) (ys.length+1) then
          gcdLoop p k (ys.length+1) (xs.length+1) (b::ys) (a::xs) else
          gcdLoop p k xs.length (ys.length+1) (combPad p b (p-a) xs ys) (b::ys)) = true at h
        simp only [raw_beq_false (Nat.succ_ne_zero _), Bool.cond_false] at h
        by_cases haz : a = 0
        · subst a; simp only [Nat.beq_refl, Bool.cond_true] at h
          simpa [descending] using ih xs (b::ys) hxs hg hb h
        · have haz' : (a : ZMod p) ≠ 0 := fun e => haz (by
            simpa [ZMod.val_natCast_of_lt ha] using congrArg ZMod.val e)
          simp only [raw_beq_false haz, Bool.cond_false] at h
          by_cases hlt : xs.length+1 < ys.length+1
          · rw [Nat.blt_eq.mpr hlt] at h
            exact (ih (b::ys) (a::xs) hg hf haz' h).symm
          · have hle : ys.length ≤ xs.length := by omega
            have hfalse : Nat.blt (xs.length+1) (ys.length+1) = false :=
              Bool.eq_false_iff.mpr (fun e => hlt (Nat.blt_eq.mp e))
            rw [hfalse] at h
            obtain ⟨u, v, huv⟩ := ih (combPad p b (p-a) xs ys) (b::ys)
              (combPad_bounded (Fact.out (p := p.Prime)).pos _ _ _ _) hg hb (by simpa [combPad_length] using h)
            rw [descending_reduce _ _ _ _ _ ha.le hle] at huv
            refine ⟨u * C (b : ZMod p), u * (-C (a : ZMod p) * X ^ (xs.length - ys.length)) + v, ?_⟩
            linear_combination huv

theorem upoly_coeff_getD (l : List ℤ) (k : ℕ) : (upoly l).coeff k = l.getD k 0 := by
  induction l generalizing k with
  | nil => simp [upoly, List.getD]
  | cons a t ih =>
    change (C a + X * upoly t).coeff k = _
    cases k with
    | zero => simp [List.getD]
    | succ k => rw [coeff_add, coeff_C_of_ne_zero (Nat.succ_ne_zero _), coeff_X_mul, zero_add, ih]; rfl

theorem upoly_natDegree_le (l : List ℤ) : (upoly l).natDegree ≤ l.length - 1 := by
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro k hk
  rw [upoly_coeff_getD]
  simp [List.getD, List.getElem?_eq_none (by omega : l.length ≤ k)]

private theorem lastZ_get (l : List ℤ) : lastZ l = l.getD (l.length - 1) 0 := by
  induction l with
  | nil => rfl
  | cons a l ih => cases l with
    | nil => rfl
    | cons b t => exact ih

private theorem head_reverse_mod (p : ℕ) (l : List ℤ) :
    headN (l.map (modZ p)).reverse = modZ p (lastZ l) := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    cases l with
    | nil => rfl
    | cons b t =>
      change _ = modZ p (lastZ (b :: t))
      rw [← ih]
      simp only [List.map_cons, List.reverse_cons]
      cases (List.map (modZ p) t).reverse <;> rfl

private theorem coprime_lift (p : ℕ) [Fact p.Prime] (f g : Polynomial ℤ)
    (hguard : (f.leadingCoeff : ZMod p) ≠ 0)
    (h : IsCoprime (f.map (Int.castRingHom (ZMod p))) (g.map (Int.castRingHom (ZMod p)))) :
    IsCoprime (f.map (Int.castRingHom ℚ)) (g.map (Int.castRingHom ℚ)) := by
  let φ := Int.castRingHom (ZMod p)
  let ψ := Int.castRingHom ℚ
  have hd : (f.map φ).natDegree = f.natDegree := natDegree_map_of_leadingCoeff_ne_zero φ hguard
  have hl : (f.map φ).coeff f.natDegree ≠ 0 := by simpa [coeff_map, coeff_natDegree, φ] using hguard
  have hn : (f.map φ).resultant (g.map φ) f.natDegree g.natDegree ≠ 0 := by
    have hg := natDegree_map_le (f := φ) (p := g)
    nth_rw 1 [← Nat.add_sub_of_le hg]
    rw [resultant_add_right_deg _ _ _ _ _ le_rfl]
    apply mul_ne_zero (pow_ne_zero _ hl)
    rw [← hd]
    exact resultant_ne_zero _ _ h
  have hz : f.resultant g ≠ 0 := by
    rw [resultant_map_map] at hn
    exact fun e => hn (by rw [e, map_zero])
  have hq : (f.map ψ).resultant (g.map ψ) ≠ 0 := by
    rw [natDegree_map_eq_of_injective (Int.cast_injective (α := ℚ)),
      natDegree_map_eq_of_injective (Int.cast_injective (α := ℚ)), resultant_map_map]
    change (↑(f.resultant g) : ℚ) ≠ 0
    exact_mod_cast hz
  by_contra hc
  apply hq
  refine resultant_eq_zero_iff.mpr ⟨Or.inl ?_, hc⟩
  intro e
  have hf := (Polynomial.map_injective ψ (Int.cast_injective (α := ℚ))) (e.trans (Polynomial.map_zero ψ).symm)
  simp [hf] at hguard

theorem coprime_cofactors {p : ℕ} (hp : isPrimeTD p = true) (s t : List ℤ)
    (hs : modZ p (lastZ s) ≠ 0) (fuel : ℕ)
    (h : gcdLoop p fuel t.length s.length (revAcc [] (modL p t)) (revAcc [] (modL p s)) = true) :
    IsCoprime ((upoly s).map (Int.castRingHom ℚ)) ((upoly t).map (Int.castRingHom ℚ)) := by
  let _ : Fact p.Prime := ⟨prime_of_isPrimeTD hp⟩
  have hp' := (prime_of_isPrimeTD hp).pos
  have hz : (modZ p (lastZ s) : ZMod p) ≠ 0 := fun e => hs (by
    simpa [ZMod.val_natCast_of_lt (modZ_lt hp' _)] using congrArg ZMod.val e)
  have ht : ((upoly s).coeff (s.length - 1) : ZMod p) ≠ 0 := by
    rwa [upoly_coeff_getD, ← lastZ_get, ← cast_modZ hp']
  have hd := natDegree_eq_of_le_of_coeff_ne_zero (upoly_natDegree_le s)
    (fun e => ht (by rw [e, Int.cast_zero]))
  apply coprime_lift p
  · rwa [leadingCoeff, hd]
  · have bounded (l : List ℤ) : ∀ v ∈ (l.map (modZ p)).reverse, v < p := by
      simpa using fun a (_ : a ∈ l) => modZ_lt hp' a
    have hh := gcdLoop_sound fuel _ _ (bounded t) (bounded s) (by rwa [head_reverse_mod])
      (by simpa using h)
    simpa [descending_mod_reverse p hp'] using hh.symm

end QS.Cert
