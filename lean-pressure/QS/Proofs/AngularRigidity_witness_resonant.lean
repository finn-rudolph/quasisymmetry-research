module

public import QS.Statements.AngularRigidity_witness_resonant
import QS.Proofs.FillingExampleSolid
import QS.Proofs.FillingExampleResonantChart
import Mathlib.Analysis.Calculus.Gradient.Basic

/-! Proof of the resonant witness (lane M192). The shared geometry is in the
`QS.Proofs.FillingExample*` files; the chart on the level `s = t` is `resChart √t`. -/

namespace QS

open FillingExample

private theorem resonant_leaf {t : ℝ} (ht : t ∈ I) :
    ∃ (X : ℝ × ℝ → E3) (b : ℝ → ℝ),
      IsPrimitiveRepresentation (leaf (U \ Γ) s t) resonant s X 1 0 b ∧
      IsPreferredMarking resonant 0 north 1 X ∧
      ∀ u : ℝ × ℝ, fderiv ℝ X u (0, 1) = q (X u) • resonant (X u) := by
  obtain ⟨h0, h1⟩ := sqrt_bounds ht
  rw [leaf_sqrt ht]
  exact ⟨resChart √t, resStrength √t, ⟨isJointChart_res h0 h1, hasPrimitivePhase_res h0 h1⟩,
    isPreferredMarking_res h0 h1, fderiv_res_snd h0 h1⟩

private theorem resonant_equilibrium (p₀ : ℝ) : IsEquilibrium U resonant (fun _ => p₀) where
  isOpen := isOpen_U
  field_smooth := contDiffOn_resonant.of_le le_top
  pressure_smooth := contDiffOn_const
  nonzero := fun _ hx => resonant_ne_zero hx
  solenoidal := fun _ hx => divergence_resonant hx
  balance := fun x hx => by
    rw [curl_resonant hx, cross_zero_left]
    exact (gradient_const x p₀).symm

private theorem resonant_label (p₀ : ℝ) : IsRegularLabel (U \ Γ) resonant (fun _ => p₀) s I where
  isOpen := isOpen_UΓ
  interval_open := isOpen_Ioo
  interval_connected := Set.ordConnected_Ioo
  interval_nonempty := ⟨1 / 8, by norm_num, by norm_num⟩
  image_eq := image_s
  smooth := (contDiff_s _).contDiffOn
  regular := fun _ hx => grad_s_ne_zero hx
  tangent := fun x _ => resonant_tangent x
  compact := fun _ ht => isCompact_leaf ht
  connected := fun _ ht => isConnected_leaf ht
  pressure := fun _ _ _ _ _ _ => rfl

public theorem AngularRigidity_witness_resonant.proof : AngularRigidity_witness_resonant := by
  intro p₀
  refine ⟨?_, fun x hx => curl_resonant hx, isAxisCircle_Γ, isRotationSymmetry_resonant,
    fun t ht => resonant_leaf ht⟩
  exact {
    solid := isOpenSolidTorus_U
    equilibrium := resonant_equilibrium p₀
    axis := isMagneticAxis_of fun t => by rw [resonant_frame one_ne_zero, inv_one]
    label := resonant_label p₀
    enclosed := fun _ ht => enclosed ht
    shrinking := shrinking
    angular := fun t ht => by
      obtain ⟨X, b, h, -, -⟩ := resonant_leaf ht
      exact ⟨X, 1, 0, b, h⟩ }

end QS
