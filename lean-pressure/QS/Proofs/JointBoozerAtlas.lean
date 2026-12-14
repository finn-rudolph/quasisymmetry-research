module

public import QS.Statements.JointBoozerAtlas
import QS.Proofs.JointBoozerFamily
import QS.Proofs.JointBoozerPhase
import QS.Proofs.JointBoozerLocal

/-! Lane M196. Companion 01, `statements/JointBoozerAtlas.md`.

* Part 2 (`leaf_change`, `family_change`) and part 3 (`fixedPhaseLine`) are proved in the
  `JointBoozer*` modules.
* Part 1, the local smooth family, is `JointBoozer.local_family`, proved in
  `QS.Proofs.JointBoozerLocal` from the single named open lemma `JointBoozer.flow_smooth`
  (`QS.Proofs.JointBoozerFlow`): smooth dependence of a flow on its initial point, which Mathlib
  does not provide (only smoothness in time, `Mathlib.Analysis.ODE.PicardLindelof`). -/

namespace QS.JointBoozer

/-- Part 1 of companion 01: every label lies in an open subinterval carrying a smooth family of
joint charts (X162/geometry §1, "local choices of origins and transported cycles give smooth
families"; formalization plan, implementation.md line 58). Depends on `flow_smooth`. -/
public theorem local_family : ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I → HasJointCharts V B s I →
      ∀ t ∈ I, ∃ D : Set ℝ, IsBandInterval I D ∧ t ∈ D ∧
        ∃ X : ℝ → ℝ × ℝ → E3, IsJointFamily V B s D X :=
  fun _ _ _ _ _ hband hcharts _ ht => local_family_of_flow hband hcharts ht

end QS.JointBoozer

public theorem QS.JointBoozerAtlas.proof : QS.JointBoozerAtlas := by
  intro V B p s I hband hcharts
  refine ⟨⟨QS.JointBoozer.local_family V B p s I hband hcharts, ?_, ?_⟩,
    fun hang => QS.JointBoozer.fixedPhaseLine hband hang⟩
  · intro t ht X Y hX hY
    exact QS.JointBoozer.leaf_change (QS.JointBoozer.frameHyp_of_band hband)
      (hband.label.compact t ht) hX hY
  · intro D hD X Y hX hY
    exact QS.JointBoozer.family_change hband hD hX hY
