module

import QS.Statements.ClosedFrenetCircle
import QS.Statements.DefiniteBoozerDisk
import QS.Statements.DefiniteBoozerDisk_witness
import QS.Statements.RadialTransport
import QS.Statements.PressureRows
import QS.Statements.PressureP5Rigidity
import QS.Proofs.PressureP6Pi
import QS.Statements.PrimitiveRanks
import QS.Statements.ZeroHessianCircle
import QS.Statements.RankOneCircle
import QS.Statements.DefiniteCircle
import QS.Statements.DefiniteCircle_witness
import Mathlib.Tactic.Linarith

/-! Interface checks for 30, with the paper results as explicit premises. -/

namespace QS

-- Check the center, plane and radius in the inverse change of length units.
private theorem physicalCircle (c : DiskScale) (Γ : Set E3) (o e : E3) (k : ℝ)
    (hd : 0 < c.d) (hk : 0 < k) (circle : IsAxisCircle (c.dilate '' Γ) o e k⁻¹) :
    IsAxisCircle Γ (c.original o) e (c.d * k)⁻¹ := by
  refine ⟨circle.1, inv_pos.mpr (mul_pos hd hk), ?_⟩
  ext x
  have inj : Function.Injective c.dilate := smul_right_injective E3 hd.ne'
  have mem : x ∈ Γ ↔ c.dilate x ∈ c.dilate '' Γ := by
    refine ⟨fun h => Set.mem_image_of_mem _ h, ?_⟩
    rintro ⟨y, hy, he⟩
    exact inj he ▸ hy
  have shift : c.dilate x - o = c.d • (x - c.original o) := by
    rw [smul_sub, DiskScale.original, smul_inv_smul₀ hd.ne', DiskScale.dilate]
  have radius : c.d * (c.d * k)⁻¹ = k⁻¹ := by
    rw [mul_inv, ← mul_assoc, mul_inv_cancel₀ hd.ne', one_mul]
  rw [mem, circle.2.2, Set.mem_ofPred_eq, Set.mem_ofPred_eq, shift, real_inner_smul_left,
    norm_smul, Real.norm_of_nonneg hd.le, ← radius]
  simp [hd.ne']

-- 18 supplies a gauged disk. Use the one simultaneous choice of pairs
-- returned by 19 for P5 and for the three tests of 29′.
example (disk : DefiniteBoozerDisk) (transport : RadialTransport) (rows : PressureRows)
    (rigid : PressureP5Rigidity) (close : ClosedFrenetCircle)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ ε : ℝ)
    (fill : IsAngularFilling U Γ B p s I)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    (sig : HasPrimitiveSignature Γ K Ψ 2 ε) :
    ∃ (c : DiskScale) (d : BoozerDisk) (o e : E3) (k : ℝ),
      CoversCore U Γ s I Φ K Ψ F₀ A₀ ε c d ∧
      HasConstantFrenetData d.axis d.period k 0 ∧ d.period = 2 * Real.pi / k ∧
      IsAxisCircle Γ (c.original o) e (c.d * k)⁻¹ := by
  obtain ⟨c, d, hd, cover⟩ := disk U Γ B p s I fill Φ K Ψ A a F₀ A₀ Ψ₀ ε core sig
  obtain ⟨f, V, hf, change, gauge⟩ := (transport _ _ _ _ hd).2.1
  obtain ⟨pairs, _, reg, compat, _, _, _, _, _, h6⟩ := rows.1 _ _ _ _ hf gauge
  obtain ⟨k, τ, σ, fixed⟩ :=
    rigid (f.rowData pairs) Set.univ Set.univ_nonempty isPreconnected_univ reg compat ⟨h6.1, h6.pi⟩
  have axis : f.axis = d.axis := by
    funext l
    have mem : (l, 0) ∈ f.domain := by
      refine ⟨Set.mem_univ _, ?_⟩
      simpa [BoozerDisk.disk, BoozerDisk.ψ, BoozerDisk.q] using hf.flux_pos
    simpa [BoozerDisk.axis, BoozerDisk.turn, BoozerDisk.ψ, BoozerDisk.q, change.origin]
      using! (change.change (l, 0) mem).1
  have hk : 0 < k := (fixed 0 trivial).1 ▸ hf.curvature_pos 0
  have data : HasConstantFrenetData d.axis d.period k τ := by
    refine ⟨hd.closed_axis.period_pos, hd.closed_axis.periodic, hd.smooth_axis.of_le (by simp),
      hd.unit_speed, hk, ?_, ?_⟩
    · rw [← axis]
      exact fun l => (fixed l trivial).1
    · rw [← axis]
      exact fun l => (fixed l trivial).2.1
  obtain ⟨hz, ⟨o, e, circle, _⟩, once⟩ := close.1 _ _ _ _ data
  exact ⟨c, d, o, e, k, cover, hz ▸ data, (once hd.closed_axis.injOn).1,
    physicalCircle c Γ o e k cover.length_pos hk (cover.core ▸ circle)⟩

-- Check the axial direction in normalized units before rescaling arclength.
example (U : Set E3) (B : E3 → E3) (p : E3 → ℝ) (d : BoozerDisk)
    (hd : IsBoozerDisk U B p d) (l : ℝ) : B (d.axis l) = d.Xl (l, 0) := by
  have mem : (l, 0) ∈ d.domain := by
    refine ⟨Set.mem_univ _, ?_⟩
    simpa [BoozerDisk.disk, BoozerDisk.ψ, BoozerDisk.q] using hd.flux_pos
  rw [BoozerDisk.axis, hd.contravariant _ mem, hd.jacobian _ mem]
  simp [BoozerDisk.ψ, BoozerDisk.q, hd.longitudinal_unit, hd.angular_zero, hd.axial_strength,
    BoozerDisk.W]

-- The entire output used at 41 agrees in physical units for all three ranks.
example (ranks : PrimitiveRanks) (zero : ZeroHessianCircle)
    (one : RankOneCircle) (two : DefiniteCircle)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ)
    (fill : IsAngularFilling U Γ B p s I)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀) :
    ∃ (o e : E3) (κ : ℝ) (η : ℝ → E3) (P : ℝ),
      IsAxisCircle Γ o e κ⁻¹ ∧ IsClosedCurve η P ∧ Set.range η = Γ ∧
      (∀ l, deriv η l = fieldTangent B (η l)) ∧ HasConstantFrenetData η P κ 0 := by
  obtain ⟨_, _, r, ε, sig, _⟩ := ranks U Γ B p s I fill Φ K Ψ A a F₀ A₀ Ψ₀ core
  rcases sig.cases with rfl | rfl | rfl
  · exact (zero U Γ B p s I fill Φ K Ψ A a F₀ A₀ Ψ₀ ε core sig).2
  · exact one U Γ B p s I fill Φ K Ψ A a F₀ A₀ Ψ₀ ε core sig
  · exact two U Γ B p s I fill Φ K Ψ A a F₀ A₀ Ψ₀ ε core sig

-- Both the constant-pressure and the varying-pressure witnesses feed 30.
example (circle : DefiniteCircle) (test : DefiniteCircle_witness)
    (vary : DefiniteBoozerDisk_witness) (p₀ ε : ℝ) (sign : ε = 1 ∨ ε = -1) :
    (∃ o e r, IsAxisCircle DefiniteExample.Γ o e r) ∧
    (∃ o e r, IsAxisCircle FillingExample.Γ o e r) := by
  obtain ⟨fill, core, sig⟩ := test p₀ ε sign
  obtain ⟨o, e, κ, _, _, h, _⟩ := circle _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ ε core sig
  obtain ⟨fill', core', sig'⟩ := vary p₀ ε sign
  obtain ⟨o', e', κ', _, _, h', _⟩ := circle _ _ _ _ _ _ fill' _ _ _ _ _ _ _ _ ε core' sig'
  exact ⟨⟨o, e, κ⁻¹, h⟩, ⟨o', e', κ'⁻¹, h'⟩⟩

-- The witness never evaluates the cylindrical inverse or pairing at a singular value.
example (x : E3) (hx : x ∈ DefiniteExample.U) :
    0 < FillingExample.q x ∧ 0 < 64 - 96 * DefiniteExample.s x := by
  obtain ⟨bound, small⟩ := hx
  refine ⟨?_, by linarith⟩
  have pos : 0 < 24 - 4 * FillingExample.q x := by linarith
  have h := mul_nonneg pos.le (sq_nonneg (x 2))
  unfold DefiniteExample.s at small
  nlinarith

end QS
