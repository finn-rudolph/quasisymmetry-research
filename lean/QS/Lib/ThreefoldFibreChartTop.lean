module

public import QS.Lib.ThreefoldFibreChartAlgebra
import QS.Lib.VelocityFieldComputation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Homogeneous coordinate values of the induced field before passage to the
residue field. The lower part of each field component is divisible by h. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

@[expose] def leadingField {R : Type*} [CommRing R] (q v : Fin 3 → R) (e G b f g : R) : Coord → R
  | .t => -2*v 0*q 0
  | .c => q 1*v 1
  | .d => q 2*v 2
  | .a => -(v 0)^2
  | .u => G*(v 0)^2-b*v 0*(v 1+v 2)+e-v 1*(v 1+v 2)
  | .v => G*(v 0)^2-b*v 0*(v 1+v 2)-e-v 2*(v 1+v 2)
  | .eta => f*(v 0)^2*(v 2-v 1)+g*v 0*e-e*(v 1+v 2)

theorem map_leadingField {R F : Type*} [CommRing R] [CommRing F] (φ : R →+* F)
    (q v : Fin 3 → R) (e G b f g : R) (j : Coord) :
    φ (leadingField q v e G b f g j) = leadingField (φ ∘ q) (φ ∘ v) (φ e) (φ G) (φ b) (φ f) (φ g) j := by
  cases j <;> simp only [leadingField,map_mul,map_neg,map_pow,map_sub,map_add,map_ofNat,Function.comp_apply]

private theorem leadingField_scale {R : Type*} [CommRing R] (q v : Fin 3 → R)
    (e G b f g h : R) (j : Coord) :
    leadingField q (fun i => h*v i) (h^2*e) G b f g j =
      h^(coordVelocityWeight j+1)*leadingField q v e G b f g j := by
  cases j <;> simp only [leadingField,coordVelocityWeight] <;> ring

abbrev scaledV (I : Ideal ChartRing) [I.IsPrime] (h : Closure I) (j : Fin 3) : chartAlgebra I h :=
  ⟨h*velocity I j,chart_velocity_mem h j⟩
abbrev scaledE (I : Ideal ChartRing) [I.IsPrime] (h : Closure I) : chartAlgebra I h :=
  ⟨h^2*chartCoord I .eta,chart_scaled_mem h .eta⟩
abbrev chartP (I : Ideal ChartRing) [I.IsPrime] (h : Closure I) (j : Fin 3) : chartAlgebra I h :=
  algebraMap (positionField I) _ (positionParam I j)
abbrev chartH (I : Ideal ChartRing) [I.IsPrime] (h : Closure I) : chartAlgebra I h := ⟨h,chart_h_mem h⟩

abbrev chartG (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime] : positionField I :=
  algebraMap ℂ (positionField I) (profileG k/16) * (positionParam I 0)⁻¹ * (positionParam I 1)⁻¹ * (positionParam I 2)⁻¹

abbrev chartTop (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime] (h : Closure I) :=
  let S := chartAlgebra I h
  let c := (algebraMap (positionField I) S).comp (algebraMap ℂ (positionField I))
  leadingField (chartP I h) (scaledV I h) (scaledE I h) (algebraMap (positionField I) S (chartG k I))
    (c (1/4)) (c (5/4)) (c (5/2))

abbrev scaledD (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime] (h : Closure I) (j : Coord) :
    chartAlgebra I h := ⟨_,(coord_parts k h j).1⟩

-- The constants enter via the fraction field, the position subfield and its algebraic closure.
set_option maxHeartbeats 600000 in
theorem chartTop_coe (k : Constants ℂ) (h : Closure I) (j : Coord) :
    (chartTop k I h j : Closure I) = h^(coordVelocityWeight j+1)*chartValue I (velocityField k j) := by
  let θ := chartValue I
  let G := algebraMap ℂ ChartRing (profileG k/16)*proj (xi 0)*proj (xi 1)*proj (xi 2)
  have hc (r : ℂ) : θ (algebraMap ℂ ChartRing r) = algebraMap ℂ (Closure I) r := by
    change incl I (toFF I _) = _
    rw [toFF_complex,← IsScalarTower.algebraMap_apply]
  have hG : θ G = algebraMap (positionField I) (Closure I) (chartG k I) := by
    change incl I (toFF I _) = _
    simp only [G,chartG,map_mul,toFF_complex,toFF_xi,map_inv₀,← IsScalarTower.algebraMap_apply]
    rfl
  have hrat (r : ℚ) : θ (algebraMap ℚ ChartRing r) = algebraMap ℂ (Closure I) (r : ℂ) :=
    congrArg (fun m : ℚ →+* Closure I => m r)
      (Subsingleton.elim (θ.comp (algebraMap ℚ ChartRing)) ((algebraMap ℂ (Closure I)).comp (algebraMap ℚ ℂ)))
  let q (i : Fin 3) := coord (position i)
  let v (i : Fin 3) := coord (![Coord.a,.u,.v] i)
  let rat := algebraMap ℚ ChartRing
  have raw : velocityField k j = leadingField q v (coord .eta) G (rat (1/4)) (rat (5/4)) (rat (5/2)) j := by
    rw [velocityField_eq]
    cases j <;> rfl
  let S := chartAlgebra I h
  let φ := S.val.toRingHom
  let c := (algebraMap (positionField I) S).comp (algebraMap ℂ (positionField I))
  change φ (leadingField _ _ _ _ (c (1/4)) (c (5/4)) (c (5/2)) j) = _ * θ _
  rw [raw,map_leadingField,map_leadingField]
  have hconst (r : ℚ) : φ (c (algebraMap ℚ ℂ r)) = θ (rat r) :=
    congrArg (fun m : ℚ →+* Closure I => m r)
      (Subsingleton.elim ((φ.comp c).comp (algebraMap ℚ ℂ)) (θ.comp rat))
  have hconst' (r : ℚ) : φ (c (r : ℂ)) = θ (rat r) := hconst r
  have hc1 : φ (c (1/4)) = θ (rat (1/4)) := by simpa only [Rat.cast_div,Rat.cast_one,Rat.cast_ofNat] using hconst' (1/4)
  have hc2 : φ (c (5/4)) = θ (rat (5/4)) := by simpa only [Rat.cast_div,Rat.cast_ofNat] using hconst' (5/4)
  have hc3 : φ (c (5/2)) = θ (rat (5/2)) := by simpa only [Rat.cast_div,Rat.cast_ofNat] using hconst' (5/2)
  rw [hc1,hc2,hc3]
  change leadingField (θ ∘ q) (fun i => h*(θ ∘ v) i) (h^2*θ (coord .eta))
    (algebraMap (positionField I) (Closure I) (chartG k I)) _ _ _ j = _
  rw [← hG,leadingField_scale]


theorem scaledD_mod (k : Constants ℂ) (h : Closure I) (j : Coord) :
    chartH I h ∣ scaledD k I h j-chartTop k I h j := by
  let r : chartAlgebra I h := ⟨_,(coord_parts k h j).2⟩
  refine ⟨r,Subtype.ext ?_⟩
  change h^(coordVelocityWeight j+1)*chartValue I (D k (coord j))-(chartTop k I h j : Closure I) =
    h*(h^coordVelocityWeight j*(_-_))
  rw [chartTop_coe,pow_succ]
  ring

end
end QS.ThreefoldFibreProof
