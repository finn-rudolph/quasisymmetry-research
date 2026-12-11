module

public import QS.Lib.ThreefoldFibreTiltedPoint
import QS.Lib.CertChart
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Integral coordinates at the weighted pole. Row zero prevents η from
having a pole of order strictly greater than three times the pole of a. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

theorem map_tiltedValue {A B : Type*} [CommRing A] [CommRing B] [Algebra ℚ A] [Algebra ℚ B]
    (f : A →+* B) (x : ℕ → A) (i : TiltedRow) : f (i.value x) = i.value (f ∘ x) := by
  have cq (q : ℚ) : f (algebraMap ℚ A q) = algebraMap ℚ B q := congrArg (fun g : ℚ →+* B => g q)
    (Subsingleton.elim (f.comp (algebraMap ℚ A)) (algebraMap ℚ B))
  have env : f ∘ tiltedLetters (ringOps A) x = tiltedLetters (ringOps B) (f ∘ x) := by
    funext j
    simp only [tiltedLetters,ringOps,Function.comp_apply]
    split_ifs <;> simp only [map_mul,map_add,cq]
  have H (T : TermTable) : f (T.eval (tiltedLetters (ringOps A) x)) = T.eval (tiltedLetters (ringOps B) (f ∘ x)) := by
    rw [TermTable.eval,map_mul,cq,Cert.numerator_map,env]; rfl
  cases i <;> simp only [TiltedRow.value,map_add,map_sub,H]

private theorem weight_spec (j : ℕ) : tiltedWeights[j]?.getD 0 =
    if j=3 then 1 else if j=4 then 1 else if j=5 then 2 else if j=6 then 3 else 0 := by
  by_cases hj : j < 7
  · interval_cases j <;> rfl
  · rw [List.getElem?_eq_none (by change 7 ≤ j; omega)]
    split_ifs <;> simp_all

theorem tilted_scale_letters {R F : Type*} [CommRing R] [CommRing F] (ι : R →+* F)
    (b : ℕ → R) (a s m e : F) (h A S M E : R)
    (ha : ι A = ι h*a) (hs : ι S = ι h*s) (hm : ι M = ι h^2*m) (he : ι E = ι h^3*e) (j : ℕ) :
    ι (tiltedPoint b A S M E j) = ι h^tiltedWeights[j]?.getD 0*tiltedPoint (ι ∘ b) a s m e j := by
  rw [weight_spec]
  unfold tiltedPoint
  split_ifs <;> simp only [ha,hs,hm,he,pow_zero,pow_one,one_mul,Function.comp_apply]

namespace InfinityPlace

abbrev tiltBase (P : InfinityPlace I) (k : Constants ℂ) := P.baseMap ∘ baseAlphabet k I

abbrev tiltedResidue (P : InfinityPlace I) (k : Constants ℂ) (a s m e : P.ring) :=
  let q := P.residueBase ∘ positionParam I
  let f := P.residueBase.comp (algebraMap ℂ (positionField I))
  tiltedFaceValue (q 0) (q 1) (q 2) (P.residue a) (P.residue s) (P.residue m)
    (P.residue e) (f k.dl) (f k.omF)

theorem scaled_table (P : InfinityPlace I) (k : Constants ℂ) (h : P.ring) (hh : P.residue h = 0)
    (A S M E : P.ring) (ha : (A : Closure I) = (h : Closure I)*velocity I 0)
    (hs : (S : Closure I) = (h : Closure I)*(velocity I 1+velocity I 2))
    (hm : (M : Closure I) = (h : Closure I)^2*(velocity I 1-velocity I 2))
    (he : (E : Closure I) = (h : Closure I)^3*incl I (toFF I (coord .eta))) (i : TiltedRow) :
    ∃ z : P.ring, (z : Closure I) = (h : Closure I)^i.bound*incl I (i.value (rawPoint k I)) ∧
      (i = .zeroRow → 4*P.residue z = P.tiltedResidue k A S M E) := by
  let B := positionField I
  letI : Algebra ℚ P.ring := (P.baseMap.comp (algebraMap ℚ B)).toAlgebra
  letI : Algebra ℚ (IsLocalRing.ResidueField P.ring) := (P.residueBase.comp (algebraMap ℚ B)).toAlgebra
  let x := tiltedPoint (P.tiltBase k) A S M E
  let y := incl I ∘ rawPoint k I
  have hu (j) : P.ring.subtype (x j) = (h : Closure I)^tiltedWeights[j]?.getD 0*y j := by
    change _ = _*incl I (tiltedPoint _ _ _ _ _ j)
    rw [map_tiltedPoint (incl I)]
    simp only [map_add,map_sub]
    have base : P.ring.subtype ∘ P.tiltBase k = incl I ∘ (positionField I).val ∘ baseAlphabet k I := rfl
    rw [← base]
    exact tilted_scale_letters P.ring.subtype (P.tiltBase k) _ _ _ _
      h A S M E ha hs hm he j
  obtain ⟨z,hz,hf⟩ := tilted_specialize P.ring.subtype P.residue h hh y x hu i
  refine ⟨z,hz.trans (congrArg (_*·) (map_tiltedValue (incl I) _ i).symm),?_⟩
  rintro rfl
  have H := hf rfl
  rw [fourFace_eval] at H
  exact H

theorem cubic_eta (P : InfinityPlace I) (k : Constants ℂ) (hrow : toFF I (row k 0) = 0)
    (h0 : TiltedRow.zeroRow.value (rawPoint k I) = toFF I (row k 0))
    (h : P.ring) (hh : P.residue h = 0) (A S M : P.ring)
    (ha : (A : Closure I) = (h : Closure I)*velocity I 0)
    (hs : (S : Closure I) = (h : Closure I)*(velocity I 1+velocity I 2))
    (hm : (M : Closure I) = (h : Closure I)^2*(velocity I 1-velocity I 2)) :
    ∃ E : P.ring, (E : Closure I) = (h : Closure I)^3*incl I (toFF I (coord .eta)) := by
  let η := incl I (toFF I (coord .eta))
  obtain ⟨w,hw⟩ := IsAlgClosed.exists_pow_nat_eq η (show 0 < 3 by decide)
  by_cases hW : (h : Closure I)*w ∈ P.ring
  · refine ⟨(⟨_,hW⟩ : P.ring)^3,?_⟩
    change ((h:Closure I)*w)^3 = (h:Closure I)^3*η
    rw [mul_pow,hw]
  · have hn := P.ring.inv_mem_nonunits_iff.mpr (Or.inr hW)
    let b : P.ring := ⟨_,P.ring.nonunits_subset hn⟩
    have hb : P.residue b = 0 := (IsLocalRing.residue_eq_zero_iff _).mpr (P.ring.coe_mem_nonunits_iff.mp hn)
    have hne : (h : Closure I)*w ≠ 0 := fun e => hW (e ▸ P.ring.zero_mem)
    have he : ((1 : P.ring) : Closure I) = ((b*h : P.ring) : Closure I)^3*η := by
      change 1 = (((h:Closure I)*w)⁻¹*(h:Closure I))^3*η
      rw [← hw,← mul_pow,mul_assoc,inv_mul_cancel₀ hne,one_pow]
    obtain ⟨z,hz,ht⟩ := P.scaled_table k (b*h) (by rw [map_mul,hb,zero_mul]) (b*A) (b*S) (b^2*M) 1
      (by change (b:Closure I)*(A:Closure I)=_; rw [ha]; exact (mul_assoc ..).symm)
      (by change (b:Closure I)*(S:Closure I)=_; rw [hs]; exact (mul_assoc ..).symm)
      (by change (b:Closure I)^2*(M:Closure I)=_; rw [hm]; change _ = ((b:Closure I)*h)^2*_; ring) he .zeroRow
    have ez : z = 0 := Subtype.ext (by change (z : Closure I) = 0; simpa only [h0,hrow,map_zero,mul_zero] using hz)
    have H := ht rfl
    rw [ez,map_zero,mul_zero] at H
    letI : CharZero (positionField I) := Algebra.charZero_of_charZero ℂ _
    letI : CharZero (IsLocalRing.ResidueField P.ring) := charZero_of_injective_ringHom P.residueBase.injective
    have hp (i : Fin 3) : P.residueBase (positionParam I i) ≠ 0 := (map_ne_zero _).mpr (position_nonzero i)
    simp only [tiltedResidue,tiltedFaceValue,map_mul,map_pow,map_one,hb,zero_mul,zero_pow (by decide : 2 ≠ 0),
      mul_zero,zero_add,add_zero,zero_sub,sub_zero,mul_one,Function.comp_apply] at H
    exfalso
    exact (mul_ne_zero (mul_ne_zero (by norm_num) (mul_ne_zero (mul_ne_zero (mul_ne_zero (hp 0) (hp 0)) (hp 1)) (hp 2))) (by norm_num : (-16:IsLocalRing.ResidueField P.ring) ≠ 0)) H.symm

end InfinityPlace
end
end QS.ThreefoldFibreProof
