module

public import QS.Statements.JointBoozerAtlas
import QS.Proofs.JointBoozerFamily
import QS.Proofs.JointBoozerPhase

/-! Lane M196. Companion 01, `statements/JointBoozerAtlas.md`.

* Part 2 (`leaf_change`, `family_change`) and part 3 (`fixedPhaseLine`) are proved in the
  `JointBoozer*` modules.
* Part 1, the local smooth family, is the named lemma `JointBoozer.local_family`. It needs the
  flows of the two frame fields `B/|B|²` and `(∇s × B)/|B|²` with smooth dependence on the
  starting point, which Mathlib does not provide (only smoothness in time,
  `Mathlib.Analysis.ODE.PicardLindelof`). See `swarm/M196/result.md` for the planned route. -/

namespace QS.JointBoozer

/-- Part 1 of companion 01: every label lies in an open subinterval carrying a smooth family of
joint charts (X162/geometry §1, "local choices of origins and transported cycles give smooth
families"; formalization plan, implementation.md line 58). Open: needs smooth flows. -/
public theorem local_family : ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I → HasJointCharts V B s I →
      ∀ t ∈ I, ∃ D : Set ℝ, IsBandInterval I D ∧ t ∈ D ∧
        ∃ X : ℝ → ℝ × ℝ → E3, IsJointFamily V B s D X := sorry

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
