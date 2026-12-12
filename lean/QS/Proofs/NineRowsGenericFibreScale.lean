module

public import QS.Proofs.NineRowsGenericFibreDilation
import QS.Lib.BoundaryChartPoints
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Tactic.FinCases

/-! Normalize δ by an actual endomorphism of the covered generic fibre.
It scales the three independent position variables in their rational function
field, the four affine cover coordinates in the polynomial ring, and fixes h. -/

public section
namespace QS.NineRowsGenericFibreProof

open TStar TStar.Grading MvPolynomial Finsupp

noncomputable section

private abbrev P := MvPolynomial (Fin 3) ℂ

private def posWeight (j : Fin 3) : ℤ := ![-2,1,1] j
private def q (j : Fin 3) := algebraMap P PositionK (X j)
private def scalar : ℂ →+* Covered := C.comp (algebraMap ℂ PositionK)
private def scaleP (s : ℂˣ) : P →ₐ[ℂ] P :=
  aeval fun j => C ((s : ℂ)^posWeight j) * X j

private theorem scaleP_injective (s : ℂˣ) : Function.Injective (scaleP s) := by
  have H : (scaleP s⁻¹).comp (scaleP s) = AlgHom.id ℂ P := by
    apply algHom_ext
    intro j
    simp only [scaleP, AlgHom.comp_apply, aeval_X, map_mul, aeval_C, algebraMap_eq,
      AlgHom.id_apply, Units.val_inv_eq_inv_val, inv_zpow, ← mul_assoc, ← C_mul,
      mul_inv_cancel₀ (zpow_ne_zero _ s.ne_zero), map_one, one_mul]
  have hinv : Function.LeftInverse (scaleP s⁻¹) (scaleP s) := fun p => DFunLike.congr_fun H p
  exact hinv.injective

private def scaleK (s : ℂˣ) : PositionK →ₐ[ℂ] PositionK :=
  let f := IsScalarTower.toAlgHom ℂ P PositionK
  IsFractionRing.liftAlgHom (g := f.comp (scaleP s))
    ((IsFractionRing.injective P PositionK).comp (scaleP_injective s))

private theorem scaleK_q (s : ℂˣ) (j : Fin 3) :
    scaleK s (q j) = algebraMap ℂ PositionK ((s : ℂ)^posWeight j) * q j := by
  let f := (IsScalarTower.toAlgHom ℂ P PositionK).comp (scaleP s)
  have h := IsFractionRing.lift_algebraMap (K := PositionK) (g := f.toRingHom)
    ((IsFractionRing.injective P PositionK).comp (scaleP_injective s)) (X j)
  calc
    _ = f (X j) := h
    _ = _ := by
      change algebraMap P PositionK (scaleP s (X j)) = _
      rw [scaleP, aeval_X, map_mul]
      exact congrArg (· * q j) (IsScalarTower.algebraMap_apply ℂ P PositionK _).symm

/-- Spatial dilation on the fourteen profile constants, in the frozen symbol order. -/
@[expose] def scaleProfile (s : ℂˣ) (k : Constants ℂ) : Constants ℂ :=
  let scale (n : ℤ) (v : ℂ) := (s : ℂ)^n * v
  ⟨scale 3 k.dl, scale 2 k.hF, scale 2 k.hFF, scale 2 k.hFFF, scale 2 k.hFFFF,
    scale 0 k.omF, scale (-1) k.omG, scale 0 k.lFF, scale (-1) k.lFG, scale (-2) k.lGG,
    scale 0 k.mFFF, scale (-1) k.mFFG, scale (-2) k.mFGG, scale (-3) k.mGGG⟩

private def coveredLetter (k : Constants ℂ) : Fin 24 → Covered :=
  chartLetters scalar k (fun j => C (q j)) (fun j => C (q j)⁻¹)
    (X 0) (X 1) (X 2) (2*X 3^2)

private def scaleCover (s : ℂˣ) : Covered →+* Covered :=
  eval₂Hom (C.comp (scaleK s).toRingHom) fun j =>
    if j = (4 : Fin 5) then X j else scalar (s : ℂ)*X j

private theorem scaleCover_C (s : ℂˣ) (b : PositionK) :
    scaleCover s (C b) = C (scaleK s b) := eval₂Hom_C _ _ _

private theorem scaleCover_h (s : ℂˣ) : scaleCover s (X 4) = X 4 := by
  simp [scaleCover]

private theorem scaleCover_letter (s : ℂˣ) (k : Constants ℂ) (j : Fin 24) :
    scaleCover s (coveredLetter (scaleProfile s k) j) =
      scalar ((s : ℂ)^dilationWeight j) * coveredLetter k j := by
  have hp (l : Fin 3) : scaleCover s (C (q l)) =
      scalar ((s : ℂ)^posWeight l) * C (q l) := by
    rw [scaleCover_C, scaleK_q, map_mul]; rfl
  have hi (l : Fin 3) : scaleCover s (C (q l)⁻¹) =
      scalar ((s : ℂ)^(-posWeight l)) * C (q l)⁻¹ := by
    rw [scaleCover_C, map_inv₀, scaleK_q, mul_inv, map_mul, ← map_inv₀]
    simp [scalar, zpow_neg]
  have hx (l : Fin 5) (hl : l ≠ 4) : scaleCover s (X l) = scalar ((s : ℂ)^(1 : ℤ))*X l := by
    simp [scaleCover, hl]
  have he : scaleCover s (2*X 3^2) = scalar ((s : ℂ)^(2 : ℤ)) * (2*X 3^2) := by
    rw [map_mul, map_ofNat, map_pow, hx 3 (by decide)]
    simp only [zpow_one, zpow_ofNat, map_pow, mul_pow]
    ring
  have hc (r : ℤ) (x : ℂ) : scaleCover s (scalar ((s : ℂ)^r*x)) =
      scalar ((s : ℂ)^r) * scalar x := by
    change scaleCover s (C _) = _
    rw [scaleCover_C, AlgHom.commutes, map_mul, map_mul]; rfl
  fin_cases j
  · exact hp 0
  · exact hp 1
  · exact hp 2
  · exact hx 0 (by decide)
  · exact hx 1 (by decide)
  · exact hx 2 (by decide)
  · exact he
  · exact hi 0
  · exact hi 1
  · exact hi 2
  all_goals exact hc _ _

private theorem prod_dilate {A : Type*} [CommRing A] (f : ℂ →+* A)
    (s : ℂˣ) (x : Fin 24 → A) (m : Mon) :
    m.prod (fun i n => (f ((s : ℂ)^dilationWeight i) * x i)^n) =
      f ((s : ℂ)^m.weight dilationWeight) * m.prod (fun i n => x i^n) := by
  have H (t : Finset (Fin 24)) :
      (∏ i ∈ t, f ((s : ℂ)^dilationWeight i) ^ m i) =
        f ((s : ℂ)^(∑ i ∈ t, m i • dilationWeight i)) := by
    classical
    induction t using Finset.induction_on with
    | empty => simp
    | insert j t hj ih =>
      rw [Finset.prod_insert hj, Finset.sum_insert hj, ih, zpow_add₀ s.ne_zero, map_mul,
        nsmul_eq_mul, mul_comm (m j : ℤ), zpow_mul, zpow_natCast, map_pow]
  simp only [Finsupp.prod, mul_pow, Finset.prod_mul_distrib, H, Finsupp.weight_apply, Finsupp.sum]

private theorem homogeneous_dilation (f g : ℚ →+* Covered) (s : ℂˣ) (k : Constants ℂ) (i : Fin 9) :
    homogenizedAt f (nineIndex i) (fun j => scalar ((s : ℂ)^dilationWeight j) * coveredLetter k j) 1 (X 4) =
      scalar ((s : ℂ)^((![2,5,7] : Fin 3 → ℤ) ⟨i.val/3, by omega⟩ + (i.val%3 : ℕ))) *
        homogenizedAt g (nineIndex i) (coveredLetter k) 1 (X 4) := by
  obtain rfl : f = g := Subsingleton.elim _ _
  simp only [homogenizedAt, one_pow, mul_one, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro m hm
  rw [prod_dilate, nine_dilation_weight i m hm]
  ac_rfl

private theorem scaleCover_row (s : ℂˣ) (k : Constants ℂ) (i : Fin 9) :
    scaleCover s (coveredRow (scaleProfile s k) i) =
      scalar ((s : ℂ)^((![2,5,7] : Fin 3 → ℤ) ⟨i.val/3, by omega⟩ + (i.val%3 : ℕ))) *
        coveredRow k i := by
  change scaleCover s (homogenizedAt _ (nineIndex i) (coveredLetter _ ) 1 (X 4)) = _ *
    homogenizedAt _ (nineIndex i) (coveredLetter k) 1 (X 4)
  rw [map_homogenizedAt, scaleCover_h, map_one, funext (scaleCover_letter s k)]
  exact homogeneous_dilation _ _ s k i

/-- Normalization needs only δ≠0. The extra hF guard of the input is
preserved under dilation because its weight is two. -/
theorem radical_of_normalized
    (H : ∀ k : Constants ℂ, k.dl = 1 → k.hF ≠ 0 →
      (X 4 : Covered) ∈ (Ideal.span (Set.range (coveredRow k))).radical)
    (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0) :
    (X 4 : Covered) ∈ (Ideal.span (Set.range (coveredRow k))).radical := by
  have hdl := left_ne_zero_of_mul hk
  obtain ⟨s, hs⟩ := IsAlgClosed.exists_pow_nat_eq k.dl⁻¹ (n := 3) (by decide)
  have hs0 : s ≠ 0 := fun hz => by simp [hz] at hs; exact hdl hs.symm
  let u := Units.mk0 s hs0
  have hd : (scaleProfile u k).dl = 1 := by
    change s^(3 : ℕ)*k.dl = 1
    rw [hs, inv_mul_cancel₀ hdl]
  have hf : (scaleProfile u k).hF ≠ 0 := mul_ne_zero (pow_ne_zero 2 hs0) (right_ne_zero_of_mul hk)
  obtain ⟨n, hn⟩ := H _ hd hf
  let I := Ideal.span (Set.range (coveredRow k))
  have hmap : Ideal.span (Set.range (coveredRow (scaleProfile u k))) ≤ I.comap (scaleCover u) := by
    apply Ideal.span_le.mpr
    rintro _ ⟨i, rfl⟩
    change scaleCover u (coveredRow _ i) ∈ I
    rw [scaleCover_row]
    exact I.mul_mem_left _ (Ideal.subset_span ⟨i, rfl⟩)
  have h := hmap hn
  change scaleCover u ((X 4)^n) ∈ I at h
  rw [map_pow, scaleCover_h] at h
  exact ⟨n, h⟩

end
end QS.NineRowsGenericFibreProof
