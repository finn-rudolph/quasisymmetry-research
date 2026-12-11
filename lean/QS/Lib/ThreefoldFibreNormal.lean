module

public import QS.Lib.ThreefoldFibrePlaces
import QS.Lib.VelocityFaceIdeals
import QS.Lib.HomogeneousVelocityFamily
import QS.Lib.CertChart
import QS.Proofs.VelocityBoundary
import Mathlib.RingTheory.Ideal.Quotient.Basic
import Mathlib.Tactic.FinCases

/-! The scheme-theoretic face equation lifts modulo the radial parameter itself
(M148, Prop. 4). Its residue modulo the maximal ideal alone would give a
weaker order bound when the velocity pole is ramified. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading MvPolynomial
noncomputable section

variable {I : Ideal ChartRing} [I.IsPrime]

abbrev faceG (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime] : positionField I :=
  algebraMap ℂ (positionField I) (profileG k) /
    (16 * positionParam I 0 * positionParam I 1 * positionParam I 2)

namespace InfinityPlace
variable (P : InfinityPlace I)

-- Transporting the 24 chart letters through two scalar maps expands the frozen table.
set_option maxHeartbeats 900000 in
/-- A unit-normalized face row is divisible by h in the valuation ring, even
when h generates a proper subideal of the maximal ideal. -/
theorem face_dvd (k : Constants ℂ) (hr : nineRowIdeal k ≤ I) (h : P.ring)
    (x : Fin 3 → P.ring) (e : P.ring)
    (hx : ∀ j, (x j : Closure I) = (h : Closure I)*velocity I j)
    (he : (e : Closure I) = (h : Closure I)^2 * incl I (toFF I (coord .eta)))
    (i : Fin 9) : h ∣ eval₂ (P.baseMap.comp (algebraMap ℚ (positionField I)))
      ![x 0,x 1,x 2,e,P.baseMap (faceG k I)] (boundaryForm i) := by
  let V := P.ring
  let B := positionField I
  let b := P.baseMap
  let π := incl I
  let ι := V.subtype
  let f := ι.comp b
  let q := positionParam I
  let q' := f ∘ q
  let β := b.comp (algebraMap ℂ B)
  let φ := β.comp (algebraMap ℚ ℂ)
  let vals := chartLetters β k (b ∘ q) (fun j => b ((q j)⁻¹)) (x 0) (x 1) (x 2) e
  let θ := π.comp (toFF I)
  let y := θ ∘ Cert.chartSymbols k
  have hb (z : B) : ι (b z) = π z := rfl
  have hscaled : (fun j => ι (vals j)) = fun j => (ι h)^velocityWeight j * y j := by
    funext j
    fin_cases j
    all_goals
      simp [vals,chartLetters,β,y,θ,Cert.chartSymbols,symbols,velocityWeight,
        Function.comp_apply,hb,toFF_xi,toFF_complex,q,positionParam,positionImage]
      <;> first | rfl | exact hx 0 | exact hx 1 | exact hx 2 | exact he
  have hn : homogenizedAt φ (nineIndex i) vals 1 h = 0 := by
    apply Subtype.val_injective (p := fun z => z ∈ V)
    change ι _ = ι 0
    rw [map_zero,map_homogenizedAt,map_one,hscaled,homogenizedAt_scale]
    apply mul_eq_zero_of_right
    rw [show ι.comp φ = θ.comp (algebraMap ℚ ChartRing) from Subsingleton.elim _ _]
    change eval₂ _ (fun j => θ (Cert.chartSymbols k j)) _ = 0
    rw [← hom_eval₂]
    change π (toFF I (chartSpecialization k (universalRow (nineIndex i)))) = 0
    rw [chartSpecialization_nineRow,(toFF_eq_zero_iff_mem I _).mpr
      (hr (Ideal.subset_span ⟨i,rfl⟩)),map_zero]
  let J : Ideal V := Ideal.span {h}
  let ρ := Ideal.Quotient.mk J
  have hh : ρ h = 0 := Ideal.Quotient.eq_zero_iff_mem.mpr (Ideal.subset_span rfl)
  have hJ : homogenizedAt φ (nineIndex i) vals 1 0 ∈ J := by
    apply Ideal.Quotient.eq_zero_iff_mem.mp
    have hzero := congrArg ρ hn
    simpa only [map_homogenizedAt,map_one,map_zero,hh] using hzero
  let m := (q 0)^unitExponent (nineIndex i) * q 1 * q 2
  have hq (j) : q j ≠ 0 := fun hz => positionImage_ne_zero I j (congrArg Subtype.val hz)
  have hm : IsUnit (b m) := (isUnit_iff_ne_zero.mpr
    (mul_ne_zero (mul_ne_zero (zpow_ne_zero _ (hq 0)) (hq 1)) (hq 2))).map b
  let ψ := b.comp (algebraMap ℚ B)
  let X := ![x 0,x 1,x 2,e,b (faceG k I)]
  have htop : homogenizedAt φ (nineIndex i) vals 1 0 = b m * eval₂ ψ X (boundaryForm i) := by
    apply Subtype.val_injective (p := fun z => z ∈ V)
    change ι (homogenizedAt φ (nineIndex i) vals 1 0) = ι (b m * eval₂ ψ X (boundaryForm i))
    rw [map_homogenizedAt,map_one,map_zero,map_mul,hom_eval₂]
    letI : CharZero (Closure I) := Algebra.charZero_of_charZero ℂ _
    have hf : (fun j => ι (vals j)) =
        chartLetters (ι.comp β) k q' (fun j => (q' j)⁻¹) (ι (x 0)) (ι (x 1)) (ι (x 2)) (ι e) := by
      funext j
      fin_cases j <;> first | rfl | exact map_inv₀ f _
    have hφ : ι.comp φ = algebraMap ℚ (Closure I) := Subsingleton.elim _ _
    rw [hf,hφ,velocity_torus_over_field (ι.comp β) k q' (fun j => (map_ne_zero f).mpr (hq j)) i
      (torusCompare_matches i) (ι (x 0)) (ι (x 1)) (ι (x 2)) (ι e)]
    have hg : f (faceG k I) = (ι.comp β) (profileG k)/(16*q' 0*q' 1*q' 2) := by
      unfold faceG
      rw [map_div₀,map_mul,map_mul,map_mul,map_ofNat]
      rfl
    have hw : (fun j => ι (X j)) = ![ι (x 0),ι (x 1),ι (x 2),ι e,f (faceG k I)] := by
      funext j
      fin_cases j <;> rfl
    have hunit : ι (b m) = (q' 0)^unitExponent (nineIndex i) * q' 1 * q' 2 := by
      change f (_^_*_*_) = _
      rw [map_mul,map_mul,map_zpow₀]
      rfl
    rw [hunit,hw,hg,show ι.comp ψ = algebraMap ℚ (Closure I) from Subsingleton.elim _ _]
    rfl
  rw [htop] at hJ
  exact Ideal.mem_span_singleton.mp ((Ideal.unit_mul_mem_iff_mem J hm).mp hJ)

/-- An infinity place lies in the projective chart a ≠ 0 precisely when
the velocities have an integral normalization with first coordinate one. -/
@[expose] def InAChart : Prop :=
  ∃ (h : P.ring) (x : Fin 3 → P.ring), P.residue h = 0 ∧
    (∀ j, (x j : Closure I) = (h : Closure I)*velocity I j) ∧ x 0 = 1

theorem inAChart_of_unit (h : P.ring) (x : Fin 3 → P.ring) (hh : P.residue h = 0)
    (hx : ∀ j, (x j : Closure I) = (h : Closure I)*velocity I j)
    (hu : IsUnit (x 0)) : P.InAChart := by
  obtain ⟨u,hu⟩ := hu
  let r : P.ring := ↑u⁻¹
  refine ⟨r*h,fun j => r*x j,by rw [map_mul,hh,mul_zero],fun j => ?_,?_⟩
  · change (r : Closure I)*(x j : Closure I) = (r : Closure I)*(h : Closure I)*_
    rw [hx,mul_assoc]
  · change r * x 0 = 1
    rw [← hu]
    exact u.inv_mul

/-- The coefficient, in the function field, of the isolated-direction slope. -/
noncomputable abbrev slope (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime] : positionField I :=
  4 * faceG k I / 3

theorem sum_regular (k : Constants ℂ) (hr : nineRowIdeal k ≤ I) (hA : P.InAChart) :
    velocity I 1 + velocity I 2 - incl I (slope k I : FunctionField I) * velocity I 0 ∈ P.ring := by
  obtain ⟨h,x,hh,hx,hx0⟩ := hA
  obtain ⟨e,he,_⟩ := P.boundary_rows VelocityBoundary.proof k hr h hh x hx
  let V := P.ring
  let b := P.baseMap
  let ψ := b.comp (algebraMap ℚ (positionField I))
  letI : Algebra ℚ V := ψ.toAlgebra
  let g := b (faceG k I)
  let z : ℕ → V := fun j => [x 1,x 2,e,g][j]?.getD 0
  have hle : Ideal.span (Set.range fun i : Fin 9 => aeval ![1,z 0,z 1,z 2,z 3] (boundaryForm i)) ≤
      Ideal.span {h} := by
    apply Ideal.span_le.mpr
    rintro _ ⟨i,rfl⟩
    have hd := P.face_dvd k hr h x e hx he i
    rw [hx0] at hd
    exact Ideal.mem_span_singleton.mpr hd
  rw [faceOne_span z] at hle
  have hrel := Ideal.mem_span_singleton.mp (hle (Ideal.subset_span
    (Set.mem_insert (3*(z 0+z 1)-4*z 3) _)))
  obtain ⟨c,hc⟩ := hrel
  change 3*(x 1+x 2)-4*g = h*c at hc
  have h3 : (3 : Closure I) ≠ 0 := by
    letI : CharZero (Closure I) := Algebra.charZero_of_charZero ℂ _
    norm_num
  have H : (h : Closure I) * velocity I 0 = 1 := by rw [← hx,hx0]; rfl
  have hh' : (h : Closure I) ≠ 0 := left_ne_zero_of_mul_eq_one H
  let r : positionField I := (3 : positionField I)⁻¹
  have Hc := congrArg V.subtype hc
  simp only [map_sub,map_mul,map_add,map_ofNat] at Hc
  have hG : (g : Closure I) = incl I (faceG k I : FunctionField I) := rfl
  have hy : incl I (slope k I : FunctionField I) = 4*(g : Closure I)/3 := by
    change ((incl I).comp (positionField I).val.toRingHom) (4 * faceG k I / 3) = _
    rw [map_div₀,map_mul,map_ofNat,map_ofNat]
    rfl
  have hr' : ((b r : V) : Closure I) = (3 : Closure I)⁻¹ := by
    change ((incl I).comp (positionField I).val.toRingHom) ((3 : positionField I)⁻¹) = _
    rw [map_inv₀,map_ofNat]
  have hval : velocity I 1 + velocity I 2 - incl I (slope k I : FunctionField I)*velocity I 0 =
      (b r : Closure I)*(c : Closure I) := by
    rw [hy,hr']
    change 3*((x 1 : Closure I)+(x 2 : Closure I))-4*(g : Closure I) = (h : Closure I)*(c : Closure I) at Hc
    rw [hx,hx] at Hc
    field_simp [h3]
    apply mul_left_cancel₀ hh'
    linear_combination Hc - 4*(g : Closure I)*H
  rw [hval]
  exact V.toSubring.mul_mem (b r).property c.property

end InfinityPlace

open InfinityPlace in
/-- M148 Prop. 4, pole removal. If every velocity pole is on the a-chart,
then u+v-Ya belongs to the relative algebraic closure of the positions. -/
theorem algebraic_sum_of_all_inAChart (k : Constants ℂ) (hr : nineRowIdeal k ≤ I)
    (hA : ∀ P : InfinityPlace I, P.InAChart) :
    IsAlgebraic (positionField I) (planeVelocity I 1 + planeVelocity I 2 -
      (slope k I : FunctionField I)*planeVelocity I 0) := by
  by_contra ht
  obtain ⟨V,hV,hp⟩ := exists_pole (incl I) _ ht
  rw [map_sub,map_add,map_mul] at hp
  have hs : ∃ j, velocity I j ∉ V := by
    by_contra! h
    exact hp (V.toSubring.sub_mem (V.toSubring.add_mem (h 1) (h 2)) (V.toSubring.mul_mem (hV (slope k I)) (h 0)))
  let P : InfinityPlace I := ⟨V,hV,hs⟩
  exact hp (P.sum_regular k hr (hA P))
end
end QS.ThreefoldFibreProof
