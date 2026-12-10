module

public import QS.Proofs.VacuumArcCalculus
import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.Calculus.ContDiff.WithLp
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Tactic.FinCases

public section

namespace QS

open scoped ContDiff

theorem IsVacuumArc.contDiffOn_W {N : Set E3} {B : E3 → E3} {σ : ℝ → E3} {I : Set ℝ}
    (hv : IsVacuumArc N B σ I) : ContDiffOn ℝ ∞ (fieldW B) N := by
  have grad {u : E3 → ℝ} (hu : ContDiffOn ℝ ∞ u N) : ContDiffOn ℝ ∞ (gradient u) N :=
    (InnerProductSpace.toDual ℝ E3).symm.toContinuousLinearMap.contDiff.comp_contDiffOn
      (hu.fderiv_of_isOpen hv.isOpen (by simp))
  have cprod {u v : E3 → E3} (hu : ContDiffOn ℝ ∞ u N) (hw : ContDiffOn ℝ ∞ v N) :
      ContDiffOn ℝ ∞ (fun p => cross (u p) (v p)) N := by
    apply (contDiffOn_piLp 2).mpr
    intro i
    simp only [NWitness.cross_eq]
    have l := (contDiffOn_piLp 2).mp hu
    have r := (contDiffOn_piLp 2).mp hw
    fin_cases i
    · exact ((l 1).mul (r 2)).sub ((l 2).mul (r 1))
    · exact ((l 2).mul (r 0)).sub ((l 0).mul (r 2))
    · exact ((l 0).mul (r 1)).sub ((l 1).mul (r 0))
  exact (cprod (grad hv.contDiffOn_F) (grad hv.contDiffOn_G)).inner ℝ hv.contDiffOn

end QS
