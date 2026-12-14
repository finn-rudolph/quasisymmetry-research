module

import QS.Proofs.RotationExampleCore
import QS.Statements.CoreActionExtension_witness
import QS.Statements.PrimitiveRanks_witness
import QS.Statements.SingularDefectBounds_witness
import QS.Statements.ZeroHessianCircle_witness

/-! Lane M206. The rotation lemmas of `RotationExample*` against the conjuncts of later witnesses
(`CoreActionExtension_witness`, `PrimitiveRanks_witness`, `SingularDefectBounds_witness`,
`ZeroHessianCircle_witness`). These
examples only typecheck the fit; they prove none of those witnesses. -/

open QS QS.FillingExample QS.RotationExample

/-- 06 and 07: the extended resonant action. -/
example : IsExtendedAngularAction U Γ resonant s I (rotatePoint 0 north) (cross north)
    (fun _ => 0) (fun _ => 1) (fun _ => 0) := extended_resonant

/-- 06: the core data of both fillings. -/
example (p₀ : ℝ) : HasCoreData U Γ resonant (fun _ => p₀) s I (rotatePoint 0 north) (cross north)
    (fun _ => 0) (fun _ => 1) (fun _ => 0) 1 1 0 := hasCoreData_resonant p₀

example (p₀ : ℝ) : HasCoreData U Γ varying (pressure p₀) s I (rotatePoint 0 north) (cross north)
    (-s) (fun _ => 1) (fun _ => -1) 1 1 0 := hasCoreData_varying p₀

/-- 05: the products conjunct, for every constant. -/
example (C : ℝ) :
    HasCoreProducts U Γ varying (rotatePoint 0 north) (cross north) (fun x => -s x - C) :=
  hasCoreProducts_varying_sub C

/-- 05: the core data conjunct follows from an extended action in the squared label. -/
example (p₀ C : ℝ) (a : ℝ → ℝ)
    (hext : IsExtendedAngularAction U Γ varying (fun x => s x ^ 2) (Set.Ioo 0 (1 / 16))
      (rotatePoint 0 north) (cross north) (fun x => -s x - C) (fun _ => 1) a) :
    HasCoreData U Γ varying (pressure p₀) (fun x => s x ^ 2) (Set.Ioo 0 (1 / 16))
      (rotatePoint 0 north) (cross north) (fun x => -s x - C) (fun _ => 1) a 1 1 (-C) :=
  hasCoreData_rot hext (isEquilibrium_varying p₀) (fun x _ v => varying_rot v x)
    (fun _ hx => varying_on_Γ hx) p₀ (fun x hx => by simp [pressure, (s_eq_zero_iff x).2 hx])
    (fun _ hx => fderiv_eq_zero_of_gradient (gradient_pressure_on_Γ p₀ hx))
    (fun x hx => by simp [(s_eq_zero_iff x).2 hx])
    (fun x hx => by rw [fderiv_sub_const]; exact fderiv_neg_s_on_Γ hx)

/-- 41: the core data conjunct at `F₀ = b²`, `A₀ = b`, from an equilibrium and an extended action
of `b • resonant`. -/
example (b p₀ c : ℝ) (hb : 0 < b) (heq : IsEquilibrium U (b • resonant) (fun _ => p₀))
    (hext : IsExtendedAngularAction U Γ (b • resonant) s I (rotatePoint 0 north) (cross north)
      (fun _ => c) (fun _ => b) (fun _ => 0)) :
    HasCoreData U Γ (b • resonant) (fun _ => p₀) s I (rotatePoint 0 north) (cross north)
      (fun _ => c) (fun _ => b) (fun _ => 0) (b ^ 2) b c :=
  hasCoreData_rot_smul hb hext heq
    (fun x _ v => by
      rw [Pi.smul_apply, Pi.smul_apply, resonant_rot, rotateVector_eq_rotatePoint,
        rotateVector_eq_rotatePoint, rot_eq_rotCLM, map_smul])
    (fun x hx => by rw [Pi.smul_apply, resonant_on_Γ hx]) p₀ (fun _ _ => rfl)
    (fun _ _ => fderiv_const_apply _) (fun _ _ => rfl) (fun _ _ => fderiv_const_apply _)
