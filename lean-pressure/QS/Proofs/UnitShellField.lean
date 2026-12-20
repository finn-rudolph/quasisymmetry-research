module

public import QS.Proofs.UnitShell
public import QS.Proofs.RotationExampleAction
public import QS.Defs.FlatCollar
import Mathlib.Analysis.SpecialFunctions.Sqrt

/-! Lane M314. The axisymmetric field of a `UnitShell` in `E3` (axis `north`, centre `0`):
the flux `Ψ = ψ ∘ merid`, the field `B = (K × ∇Ψ + A(Ψ) K)/|K|²` with `K = north × x`, the
pressure `p ∘ Ψ`, and the reference chart `χ (r, m, φ) = lift (Y (r, m)) φ`. -/

@[expose] public section

namespace QS.UnitShell

open FillingExample RotationExample
open scoped ContDiff

noncomputable section

/-- Meridian coordinates `(ρ, z)` of a point. -/
def merid (x : E3) : ℝ × ℝ := (Real.sqrt (q x), x 2)

/-- The point at meridian coordinates `y` and azimuth `φ`. -/
def lift (y : ℝ × ℝ) (φ : ℝ) : E3 := !₂[y.1 * Real.cos φ, y.1 * Real.sin φ, y.2]

variable (S : UnitShell)

/-- The collar in space. -/
def V : Set E3 := merid ⁻¹' S.D

/-- The poloidal flux in space. -/
def Ψ (x : E3) : ℝ := S.ψ (merid x)

/-- The axisymmetric field. -/
def B (x : E3) : E3 :=
  (q x)⁻¹ • (cross (cross north x) (gradient S.Ψ x) + S.A (S.Ψ x) • cross north x)

/-- The pressure. -/
def pres (x : E3) : ℝ := S.p (S.Ψ x)

/-- The reference chart: flux, meridian parameter, azimuth. -/
def χ (u : ℝ × ℝ × ℝ) : E3 := lift (S.Y (u.1, u.2.1)) u.2.2

end

variable {S : UnitShell}

theorem rotationField_north (x : E3) : rotationField 0 north x = cross north x := by
  simp [rotationField]

theorem continuous_merid : Continuous merid :=
  (Real.continuous_sqrt.comp continuous_q).prodMk continuous_coord2

theorem merid_rot (v : ℝ) (x : E3) : merid (rotatePoint 0 north v x) = merid x := by
  simp [merid, q_rot, rotatePoint_apply2]

theorem Ψ_rot (v : ℝ) (x : E3) : S.Ψ (rotatePoint 0 north v x) = S.Ψ x := by
  simp [Ψ, merid_rot]

theorem rot_mem_V {x : E3} (hx : x ∈ S.V) (v : ℝ) : rotatePoint 0 north v x ∈ S.V := by
  simpa [V, Set.mem_preimage, merid_rot] using hx

theorem Valid.q_pos (hS : S.Valid) {x : E3} (hx : x ∈ S.V) : 0 < q x :=
  Real.sqrt_pos.mp (hS.radius _ hx)

theorem Valid.isOpen_V (hS : S.Valid) : IsOpen S.V :=
  hS.open_D.preimage continuous_merid

theorem Valid.mem_J (hS : S.Valid) {y : ℝ × ℝ} (hy : y ∈ S.D) : S.ψ y ∈ S.J := by
  obtain ⟨⟨r, m⟩, hr, rfl⟩ := hy
  rw [hS.level r hr.1 m]
  exact hr.1

/-- The flux has the gradient of the meridian flux, turned into the azimuthal plane. -/
theorem Valid.hasFDerivAt_Ψ (hS : S.Valid) {x : E3} (hx : x ∈ S.V) :
    HasFDerivAt S.Ψ (lin3 (dρ S.ψ (merid x) * x 0 / Real.sqrt (q x))
      (dρ S.ψ (merid x) * x 1 / Real.sqrt (q x)) (dz S.ψ (merid x))) x := sorry

theorem Valid.gradient_Ψ (hS : S.Valid) {x : E3} (hx : x ∈ S.V) :
    gradient S.Ψ x = !₂[dρ S.ψ (merid x) * x 0 / Real.sqrt (q x),
      dρ S.ψ (merid x) * x 1 / Real.sqrt (q x), dz S.ψ (merid x)] :=
  gradient_of_lin3 (hS.hasFDerivAt_Ψ hx)

theorem Valid.contDiffOn_Ψ (hS : S.Valid) : ContDiffOn ℝ ∞ S.Ψ S.V := sorry

theorem Valid.contDiffOn_B (hS : S.Valid) : ContDiffOn ℝ ∞ S.B S.V := sorry

theorem Valid.contDiffOn_pres (hS : S.Valid) : ContDiffOn ℝ ∞ S.pres S.V := sorry

/-- `|∇Ψ|² = ψ_ρ² + ψ_z²` and `∇Ψ ⊥ K`. -/
theorem Valid.gradient_props (hS : S.Valid) {x : E3} (hx : x ∈ S.V) :
    ‖gradient S.Ψ x‖ ^ 2 = S.gradSq (merid x) ∧
      inner ℝ (gradient S.Ψ x) (cross north x) = 0 := sorry

theorem Valid.pairing_B (hS : S.Valid) {x : E3} (hx : x ∈ S.V) :
    angularPairing S.B (rotationField 0 north) x = S.A (S.Ψ x) := sorry

theorem Valid.strength_B (hS : S.Valid) {x : E3} (hx : x ∈ S.V) : strengthSq S.B x = 1 := sorry

theorem Valid.B_ne_zero (hS : S.Valid) {x : E3} (hx : x ∈ S.V) : S.B x ≠ 0 := by
  intro h
  have := hS.pairing_B hx
  simp only [angularPairing, h, inner_zero_left] at this
  exact hS.pairing _ (hS.mem_J hx) this.symm

theorem Valid.tangent_B (hS : S.Valid) {x : E3} (hx : x ∈ S.V) :
    inner ℝ (S.B x) (gradient S.Ψ x) = 0 := sorry

theorem Valid.primitive (hS : S.Valid) :
    IsActionPrimitive S.V S.B (rotationField 0 north) S.Ψ := sorry

theorem Valid.B_rot (hS : S.Valid) {x : E3} (hx : x ∈ S.V) (v : ℝ) :
    S.B (rotatePoint 0 north v x) = rotateVector north v (S.B x) := sorry

theorem Valid.lieForm_B (hS : S.Valid) {x : E3} (hx : x ∈ S.V) (ξ : E3) :
    lieMagneticForm S.B (rotationField 0 north) x ξ = 0 := sorry

/-- Grad–Shafranov, divergence part. -/
theorem Valid.divergence_B (hS : S.Valid) {x : E3} (hx : x ∈ S.V) : divergence S.B x = 0 := sorry

/-- Grad–Shafranov, force balance. -/
theorem Valid.balance_B (hS : S.Valid) {x : E3} (hx : x ∈ S.V) :
    cross (curl S.B x) (S.B x) = gradient S.pres x := sorry

theorem Valid.equilibrium (hS : S.Valid) : IsEquilibrium S.V S.B S.pres where
  isOpen := hS.isOpen_V
  field_smooth := hS.contDiffOn_B
  pressure_smooth := hS.contDiffOn_pres
  nonzero _ hx := hS.B_ne_zero hx
  solenoidal _ hx := hS.divergence_B hx
  balance _ hx := hS.balance_B hx

end QS.UnitShell
