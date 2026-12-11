module

public import QS.Lib.HomogeneousVelocityFamily
public import QS.Lib.TangentVelocityPlane
import Mathlib.Tactic.FinCases

/-! Specialization of the nine actual charged rows in a rescaled affine chart. -/

public section
namespace QS.TStar.Grading

open MvPolynomial

private theorem chartLetters_map {R S : Type*} [CommRing R] [CommRing S] (φ : R →+* S)
    (C : ℂ →+* R) (k : Constants ℂ) (q qi : Fin 3 → R) (a u v e : R) :
    (fun j => φ (chartLetters C k q qi a u v e j)) =
      chartLetters (φ.comp C) k (φ ∘ q) (φ ∘ qi) (φ a) (φ u) (φ v) (φ e) := by
  funext j
  fin_cases j <;> rfl

-- Comparing the actual chart alphabet uses all 24 slots, including the inverse letters.
set_option maxHeartbeats 900000 in
/-- Evaluate a lifted row in an injective overring. Its weighted rescaling is zero
there because the prime contains the corresponding charged row. Reduction then gives
the normalized boundary equation in the residue field. -/
theorem boundary_of_rescaled_rows (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime]
    (hr : nineRowIdeal k ≤ I)
    {F R L : Type} [Field F] [CommRing R] [Field L] [CharZero L]
    (π : FunctionField I →+* F) (ι : R →+* F) (hi : Function.Injective ι) (ρ : R →+* L)
    (b : positionField I →+* R) (hb : ∀ x : positionField I, ι (b x) = π x)
    (h : R) (hh : ρ h = 0) (v : Fin 3 → R) (e : R)
    (hv : ∀ j, ι (v j) = ι h * π (planeVelocity I j))
    (he : ι e = (ι h)^2 * π (toFF I (coord .eta))) (i : Fin 9) (hcheck : torusCompare i = true) :
    let q := positionParam I
    let G := algebraMap ℂ (positionField I) (profileG k) / (16*q 0*q 1*q 2)
    aeval ![ρ (v 0),ρ (v 1),ρ (v 2),ρ e,ρ (b G)] (boundaryForm i) = 0 := by
  let B := positionField I
  let q := positionParam I
  let β := b.comp (algebraMap ℂ B)
  let Q := algebraMap ℚ ℂ
  let θ := π.comp (toFF I)
  let vals := chartLetters β k (b ∘ q) (fun j => b ((q j)⁻¹)) (v 0) (v 1) (v 2) e
  let x := θ ∘ Cert.chartSymbols k
  have hv' : (fun j => ι (vals j)) = fun j => (ι h)^velocityWeight j * x j := by
    funext j
    fin_cases j
    all_goals
      simp [vals,chartLetters,β,x,θ,Cert.chartSymbols,symbols,velocityWeight,
        Function.comp_apply,hb,toFF_xi,toFF_complex,q,positionParam,positionImage]
      <;> first | rfl | exact hv 0 | exact hv 1 | exact hv 2 | exact he
  have hn : homogenizedAt (β.comp Q) (nineIndex i) vals 1 h = 0 := by
    apply hi
    rw [map_zero,map_homogenizedAt,map_one,hv',homogenizedAt_scale]
    apply mul_eq_zero_of_right
    have hcomp : ι.comp (β.comp Q) = θ.comp (algebraMap ℚ ChartRing) := Subsingleton.elim _ _
    rw [hcomp]
    change eval₂ _ (fun j => θ (Cert.chartSymbols k j)) _ = 0
    rw [← hom_eval₂]
    change π (toFF I (chartSpecialization k (universalRow (nineIndex i)))) = 0
    rw [chartSpecialization_nineRow, (toFF_eq_zero_iff_mem I _).mpr
      (hr (Ideal.subset_span ⟨i,rfl⟩)),map_zero]
  let f := ρ.comp b
  let q' := f ∘ q
  have hq (j : Fin 3) : q' j ≠ 0 :=
    (map_ne_zero f).mpr (fun hz => positionImage_ne_zero I j (congrArg Subtype.val hz))
  have hn' := congrArg ρ hn
  rw [map_zero,map_homogenizedAt,map_one,hh] at hn'
  have hcomp : ρ.comp (β.comp Q) = algebraMap ℚ L := Subsingleton.elim _ _
  have hinv : (ρ ∘ fun j => b ((q j)⁻¹)) = fun j => (q' j)⁻¹ :=
    funext fun j => map_inv₀ f (q j)
  rw [hcomp,show (fun j => ρ (vals j)) = _ from chartLetters_map ρ β k _ _ _ _ _ _,hinv,show (ρ ∘ (b ∘ q)) = q' from rfl,
    velocity_torus_over_field (ρ.comp β) k q' hq i hcheck] at hn'
  have ht := (mul_eq_zero.mp hn').resolve_left
    (mul_ne_zero (mul_ne_zero (zpow_ne_zero _ (hq 0)) (hq 1)) (hq 2))
  let G : B := algebraMap ℂ B (profileG k) / (16*q 0*q 1*q 2)
  have hG : ρ (b G) = (ρ.comp β) (profileG k) / (16*q' 0*q' 1*q' 2) := by
    change f (_ / _) = _
    rw [map_div₀,map_mul,map_mul,map_mul,map_ofNat]
    rfl
  change aeval ![ρ (v 0),ρ (v 1),ρ (v 2),ρ e,ρ (b G)] _ = 0
  rw [hG]
  exact ht

end QS.TStar.Grading
