module

public import QS.Statements.AngularRigidity_witness_varying
import QS.Proofs.FillingExampleSolid
import QS.Proofs.FillingExampleVaryingChart

/-! Proof of the varying-pressure witness (lane M192). The shared geometry is in the
`QS.Proofs.FillingExample*` files; the chart on the level `s = t` is `varChart √t`. -/

namespace QS

open FillingExample

private theorem varying_equilibrium (p₀ : ℝ) : IsEquilibrium U varying (pressure p₀) where
  isOpen := isOpen_U
  field_smooth := contDiffOn_varying.of_le le_top
  pressure_smooth := (contDiff_pressure p₀).contDiffOn.of_le le_top
  nonzero := fun _ hx => varying_ne_zero hx
  solenoidal := fun _ hx => divergence_varying hx
  balance := fun _ hx => varying_balance p₀ hx

private theorem varying_label (p₀ : ℝ) : IsRegularLabel (U \ Γ) varying (pressure p₀) s I where
  isOpen := isOpen_UΓ
  interval_open := isOpen_Ioo
  interval_connected := Set.ordConnected_Ioo
  interval_nonempty := ⟨1 / 8, by norm_num, by norm_num⟩
  image_eq := image_s
  smooth := (contDiff_s _).contDiffOn
  regular := fun _ hx => grad_s_ne_zero hx
  tangent := fun x _ => varying_tangent x
  compact := fun _ ht => isCompact_leaf ht
  connected := fun _ ht => isConnected_leaf ht
  pressure := fun _ _ x hx y hy => by
    show p₀ - 10 * s x = p₀ - 10 * s y
    rw [hx.2, hy.2]

public theorem AngularRigidity_witness_varying.proof : AngularRigidity_witness_varying := by
  intro p₀
  refine ⟨?_, fun x hx => curl_varying hx, fun x hx => gradient_pressure_ne_zero p₀ hx⟩
  exact {
    solid := isOpenSolidTorus_U
    equilibrium := varying_equilibrium p₀
    axis := isMagneticAxis_of fun t => by
      rw [varying_frame one_ne_zero]; norm_num
    label := varying_label p₀
    enclosed := fun _ ht => enclosed ht
    shrinking := shrinking
    angular := fun t ht => by
      obtain ⟨h0, h1⟩ := sqrt_bounds ht
      rw [leaf_sqrt ht]
      exact ⟨varChart √t, 1, 0, varStrength √t, isJointChart_var h0 h1,
        hasPrimitivePhase_var h0 h1⟩ }

end QS
