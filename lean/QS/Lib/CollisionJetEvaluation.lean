module

public import QS.Lib.CollisionPivotBaseChange
public import QS.Lib.CollisionJetChecks
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

public section
namespace QS.TStar.Grading
open Cert Cert.Place

@[expose] noncomputable def jetLetters {R : Type} [CommRing R] (c : ℂ →+* R) (k : Constants ℂ) (q : Fin 3 → ℂ)
    (z : R) : ℕ → R
  | 0 => z
  | 1 => c (q 0)
  | 2 => c (q 1)
  | 3 => c (q 2)
  | 4 => c (q 0)⁻¹
  | 5 => c (q 1)⁻¹
  | 6 => c (q 2)⁻¹
  | 7 => c (profileG k)
  | 8 => c (profileK k)
  | 9 => c k.hF
  | 10 => c k.omG
  | 11 => c k.lGG
  | _ => 0

theorem jetLetters_units {R : Type} [CommRing R] (c : ℂ →+* R) (k : Constants ℂ) (q : Fin 3 → ℂ)
    (hq : ∀ j, q j ≠ 0) (z : R) :
    ∀ ab ∈ collisionPairs, jetLetters c k q z ab.1 * jetLetters c k q z ab.2 = 1 := by
  rintro ab hab
  simp only [collisionPairs,List.mem_cons,List.not_mem_nil,or_false] at hab
  rcases hab with rfl | rfl | rfl <;> simp [jetLetters,← map_mul,hq]

/-- All seven coefficients are independent of the correction being tested. -/
@[expose] def AffineAt {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R) (k : Constants ℂ)
    (q : Fin 3 → ℂ) (z : R) : Prop :=
  ∀ (p : FirstCorrection R) (i : Fin 24) (im : Bool),
    let x := jetLetters c k q z
    layerPart c k q z p i im = (JetExpr.affineEntry i im 6).value x +
      ∑ j : Fin 6, (JetExpr.affineEntry i im j.castSucc).value x * correctionVector p j

@[expose] noncomputable def jetCandidate {R : Type} [CommRing R] [Algebra ℚ R]
    (c : ℂ →+* R) (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) : FirstCorrection R :=
  vectorCorrection (fun j => (collisionSeriesCandidate j).qeval (jetLetters c k q z))

theorem layer_of_candidate {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R) (k : Constants ℂ)
    (q : Fin 3 → ℂ) (z : R) (h : AffineAt c k q z) (i : Fin 24) (im : Bool) :
    layerPart c k q z (jetCandidate c k q z) i im = (JetExpr.candidateLayer i im).value (jetLetters c k q z) := by
  rw [h]
  simp [JetExpr.candidateLayer,JetExpr.value,JetExpr.value_sum,List.map_ofFn,Function.comp_def,
    Fin.sum_univ_succ,Fin.sum_ofFn,jetCandidate,correctionVector_vectorCorrection]

theorem candidate_pivot {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R) (hv : QS.VelocityBoundary)
    (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0) (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (z : R)
    (h : AffineAt c k q z) (hn : z^10*c (profileG k) = 0) :
    IsPivotCorrection c k q z (jetCandidate c k q z) := by
  apply (isPivot_iff_firstLayer c hv k hk q hq z _).mpr
  intro j im
  rw [layer_of_candidate c k q z h]
  exact JetExpr.vanishes_sound _ (jetLetters_units c k q hq z) _ _ (pivotCandidate_checked j im) hn

theorem centered_candidate_shape {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R)
    (k : Constants ℂ) (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (z : R)
    (h : AffineAt c k q z) (hn : z^10*c (profileG k) = 0) (i : Fin 24) :
    let p := jetCandidate c k q z
    layerPart c k q z p i false + c (1/2)*splitRoot c k q z * layerPart c k q z p i true =
      (JetExpr.centeredShape i).value (jetLetters c k q z) := by
  let x := jetLetters c k q z
  have hs := JetExpr.vanishes_sound x (jetLetters_units c k q hq z) _ _ (centered_checked i) hn
  rw [JetExpr.value_sub,sub_eq_zero] at hs
  have ht : (JetExpr.Uhalf.value x) = c (1/2)*splitRoot c k q z := by
    have hu : (1/24 : ℂ)*profileG k*(q 0)⁻¹*(q 1)⁻¹*(q 2)⁻¹ =
        (1/2)*(profileG k/(12*q 0*q 1*q 2)) := by field_simp [hq 0,hq 1,hq 2]; ring
    have hu' := congrArg c hu
    simp only [map_mul] at hu'
    have hrat : algebraMap ℚ R = c.comp (algebraMap ℚ ℂ) := Subsingleton.elim _ _
    change ((algebraMap ℚ R (1/24) * c (profileG k)) *
      (c (q 0)⁻¹ * c (q 1)⁻¹ * c (q 2)⁻¹)) * (JetExpr.pow (.var 0) 3).value x = _
    rw [JetExpr.value_pow,hrat]
    simp only [RingHom.comp_apply,map_div₀,map_one,map_ofNat]
    change (c (1/24) * c (profileG k) * (c (q 0)⁻¹ * c (q 1)⁻¹ * c (q 2)⁻¹)) * z^3 =
      c (1/2) * (c _ * z^3)
    linear_combination z^3*hu'
  dsimp only
  rw [layer_of_candidate c k q z h,layer_of_candidate c k q z h,← ht]
  exact hs

end QS.TStar.Grading
