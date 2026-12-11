module

public import QS.Lib.NineRowsGenericFibreValuation
public import QS.Proofs.NineRowsGenericFibrePackedState
public import Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure
import Mathlib.RingTheory.MvPowerSeries.Inverse
import Mathlib.Tactic.FinCases

/-! Specialize a hypothetical affine generic-fibre point to the chosen
direction, retaining the nonzero projective homogenizer in the valuation
field. The two independent position variations have contact order 100. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar TStar.Grading
noncomputable section

def profileAt (k : Constants ℂ) (j : ℕ) : ℂ :=
  if hj : 7 ≤ j ∧ j < 21 then
    ![k.dl,k.hF,k.hFF,k.hFFF,k.hFFFF,k.omF,k.omG,k.lFF,k.lFG,k.lGG,k.mFFF,k.mFFG,k.mFGG,k.mGGG]
      ⟨j-7,by omega⟩ else 0

def rawInput {R : Type} [CommRing R] (σ : ℂ →+* R) (k : Constants ℂ) (p : Fin 3 → R) (y : Fin 5 → R) (j : ℕ) :=
  if h : j < 7 then ![p 0,p 1,p 2,y 0,y 1,y 2,y 3^2] ⟨j,h⟩ else σ (profileAt k j)

def movingPosition (d : Direction) : Fin 3 → RadialBase :=
  ![1,(dirNat d 1 : RadialBase)+MvPowerSeries.X 1*MvPowerSeries.X 0^100,
      (dirNat d 2 : RadialBase)+MvPowerSeries.X 2*MvPowerSeries.X 0^100]

structure RadialModel (k : Constants ℂ) (d : Direction) where
  E : Type
  [field : Field E]
  [closed : IsAlgClosed E]
  V : ValuationSubring E
  base : RadialBase →+* V
  [localBase : IsLocalHom base]
  base_injective : Function.Injective base
  y : Fin 5 → V
  unit_coord : ∃ j, y j = 1
  h_nonzero : y 4 ≠ 0
  rows : ∀ i, familyRow i (rawInput (base.comp MvPowerSeries.C) k (base ∘ movingPosition d) y)
    (base (MvPowerSeries.X 0)) (y 4) = 0

attribute [instance] RadialModel.field RadialModel.closed RadialModel.localBase

theorem map_evalRaw {A B : Type} [CommRing A] [CommRing B] (f : A →+* B) (x : ℕ → A) (p : CPoly) :
    f (Cert.eval x p) = Cert.eval (f ∘ x) p := by simp [Cert.eval,mono,map_list_sum,List.map_map,Function.comp_def]

private theorem affine_profile {F : Type} [Field F] (k : Constants ℂ) (κ : PositionK →+* F)
    (a u v e : F) (j : ℕ) (hj : 7 ≤ j) :
    affineChart κ a u v e (chartVal k j) = κ (algebraMap ℂ PositionK (profileAt k j)) := by
  simp only [chartVal,profileAt,show ¬j<7 by omega,dite_false,hj,true_and]
  split
  · exact affineChart_scalar .. 
  · simp

private theorem movingPosition_map {E : Type} [Field E] (d : Direction) (γ : RadialK →+* E) (j : Fin 3) :
    let z := γ (radialParameter 0)
    let κ := γ.comp (radialEmbedding (dirNat d 1) (dirNat d 2) 100)
    z * κ (positionX j) = γ (algebraMap RadialBase RadialK (movingPosition d j)) := by
  dsimp only
  rw [RingHom.comp_apply,radialEmbedding_X,← map_mul]
  apply congrArg γ
  have h0 := radial_parameter_ne 0
  fin_cases j <;> simp [radialPosition,movingPosition,radialParameter,Matrix.cons_val,
    show algebraMap RadialBase RadialK (MvPowerSeries.X 0) ≠ 0 from h0,
    mul_div_cancel₀, mul_comm (algebraMap RadialBase RadialK (MvPowerSeries.X 0))]

/-- Each direction admits this model if the nine stored rows had an affine point. -/
theorem radial_model_of_affine (k : Constants ℂ) (d : Direction) (F : Type) [Field F]
    (κ : PositionK →+* F) (a u v e : F)
    (rows : ∀ i, Cert.eval (affineChart κ a u v e ∘ chartVal k) (storedRow i) = 0) :
    Nonempty (RadialModel k d) := by
  let γ := radialEmbedding (dirNat d 1) (dirNat d 2) 100
  obtain ⟨L,hL,f,g,hfg⟩ := field_amalgam κ γ
  letI := hL
  let E := AlgebraicClosure L
  let ι := algebraMap L E
  let f' := ι.comp f
  let g' := ι.comp g
  have heq (r : PositionK) : f' (κ r) = g' (γ r) := congrArg ι (DFunLike.congr_fun hfg r)
  let β := g'.comp (algebraMap RadialBase RadialK)
  let z := g' (radialParameter 0)
  have hz : z ≠ 0 := (map_ne_zero g').mpr (radial_parameter_ne 0)
  obtain ⟨V,hV,hlocal⟩ := IsLocalRing.exists_factor_valuationRing β
  let θ := β.codRestrict V.toSubring hV
  have hθ : Function.Injective θ := fun _ _ he => (g'.injective.comp (IsFractionRing.injective _ RadialK)) (congrArg Subtype.val he)
  obtain ⟨w,hw⟩ := IsAlgClosed.exists_pow_nat_eq (f' e) (by decide : 0 < 2)
  let q : Fin 5 → E := ![z*f' a,z*f' u,z*f' v,z*w,1]
  obtain ⟨H,y,hH,hy,hone⟩ := valuation_normalize V q rfl
  have hy4 : (y 4 : E) = H := by simpa [q,Matrix.cons_val] using hy 4
  have hh : y 4 ≠ 0 := fun he => hH (hy4.symm.trans (congrArg Subtype.val he))
  refine ⟨{ E := E, field := inferInstance, closed := inferInstance, V := V, base := θ, localBase := hlocal,
            base_injective := hθ, y := y, unit_coord := hone, h_nonzero := hh, rows := ?_ }⟩
  let σ := θ.comp MvPowerSeries.C
  let X := rawInput σ k (θ ∘ movingPosition d) y
  let Y := f' ∘ affineChart κ a u v e ∘ chartVal k
  have hp (j : Fin 3) : z * f' (κ (positionX j)) = β (movingPosition d j) := by
    rw [heq]
    exact movingPosition_map d g' j
  have hc (v : ℂ) : f' (κ (algebraMap ℂ PositionK v)) = (σ v : E) := by
    rw [heq]
    change g' (γ (algebraMap ℂ PositionK v)) = g' (algebraMap RadialBase RadialK (MvPowerSeries.C v))
    rw [radialEmbedding_C]
    rfl
  have hs : V.subtype ∘ X = fun j => (z^rawStateWeight j * H^rawVelocityWeight j)*Y j := by
    funext j
    by_cases hj : j < 7
    · suffices ∀ r : Fin 7, (X r : E) = (z^rawStateWeight r * H^rawVelocityWeight r)*Y r from this ⟨j,hj⟩
      intro r
      fin_cases r
      all_goals simp only [X,Y,rawInput,Function.comp_apply,chartVal,Fin.isValue,Nat.reduceLT,dite_true,
        Matrix.cons_val,affineChart_coord,affineCoord,rawStateWeight,rawVelocityWeight,ite_true,ite_false,pow_one,pow_zero,mul_one]
      · exact (hp 0).symm
      · exact (hp 1).symm
      · exact (hp 2).symm
      · simpa [q,mul_assoc,mul_left_comm,mul_comm,Matrix.cons_val] using hy 0
      · simpa [q,mul_assoc,mul_left_comm,mul_comm,Matrix.cons_val] using hy 1
      · simpa [q,mul_assoc,mul_left_comm,mul_comm,Matrix.cons_val] using hy 2
      · change (y 3 : E)^2 = (z^2*H^2)*f' e
        have h3 : (y 3 : E) = H*(z*w) := hy 3
        rw [h3,mul_pow,mul_pow,hw]
        ring
    · have hv : rawVelocityWeight j = 0 := by
        obtain ⟨n,rfl⟩ := Nat.exists_eq_add_of_le (show 7 ≤ j by omega)
        change rawVelocityWeight (7+n) = 0
        rw [Nat.add_comm]
        rfl
      simp only [X,Function.comp_apply,rawInput,hj,dite_false,Y,rawStateWeight,show ¬ j<3 by omega,
        ite_false,hv,pow_zero,one_mul,affine_profile _ _ _ _ _ _ _ (by omega : 7 ≤ j)]
      exact (hc _).symm
  intro i
  apply Subtype.ext
  change V.subtype (familyRow i X (θ (MvPowerSeries.X 0)) (y 4)) = 0
  rw [familyRow_map,hs,show V.subtype (θ (MvPowerSeries.X 0)) = z from rfl,show V.subtype (y 4) = H from hy4,familyRow_at_scaled]
  have hr := congrArg f' (rows i)
  rw [map_evalRaw,map_zero] at hr
  exact mul_eq_zero_of_right _ hr

end
end QS.NineRowsGenericFibreProof
