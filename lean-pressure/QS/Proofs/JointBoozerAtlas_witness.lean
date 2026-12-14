module

public import QS.Statements.JointBoozerAtlas_witness
import QS.Proofs.JointBoozerWitness

/-! Lane M196. The resonant witness of companion 01. The only open input is the named lemma
`QS.JointBoozer.contDiffOn_reparam_res` (smoothness of the meridian reparametrization in the
radius). -/

open QS QS.FillingExample QS.JointBoozer

public theorem QS.JointBoozerAtlas_witness.proof : QS.JointBoozerAtlas_witness := by
  intro p₀
  have hfill := isAngularFilling_resonant p₀
  refine ⟨isRegularBand_res p₀, fun t ht => ?_, hfill.angular, fun t => resChart (√t),
    isJointFamily_res, fun t ht => ⟨resStrength (√t), fun m => ?_⟩⟩
  · obtain ⟨X, M, N, b, h⟩ := hfill.angular t ht
    exact ⟨X, h.1⟩
  · obtain ⟨h0, h1⟩ := sqrt_bounds ht
    have hX := isJointFamily_res.chart t ht
    have hph := hasPrimitivePhase_res h0 h1
    have e : (fun u : ℝ × ℝ => resChart (√t) (u.1 - (m : ℝ) * u.2, u.2)) =
        fun u => resChart (√t) (changeAngles (shear m) 0 u) := by
      funext u; rw [changeAngles_shear]
    rw [e]
    refine ⟨isJointChart_changeAngles hX (shear_det m) 0, ?_, hph.2.1, hph.2.2.1, fun u => ?_⟩
    · simp
    · beta_reduce
      rw [changeAngles_shear, hph.2.2.2]
      congr 1
      push_cast
      ring
