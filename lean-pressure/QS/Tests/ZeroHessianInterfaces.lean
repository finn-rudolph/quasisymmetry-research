module

import QS.Statements.PrimitiveRanks
import QS.Statements.ClosedFrenetCircle
import QS.Statements.ZeroHessianMoments
import QS.Statements.PeriodicMomentRigidity
import QS.Statements.ZeroHessianCircle
import QS.Statements.ZeroHessianMoments_witness
import QS.Statements.ZeroHessianCircle_witness
import Mathlib.Tactic.Ring

/-! Interface checks for the rank-zero branch. Every paper result and
witness used here is an explicit argument. -/

namespace QS

-- Use 06 in unit strength. On its zero branch the very same magnetic
-- orbit and initial shear work for 09 and the full specialization of 10.
example (ranks : PrimitiveRanks) (moments : ZeroHessianMoments)
    (rigid : PeriodicMomentRigidity) (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ)
    (I : Set ℝ) (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ)
    (A a : ℝ → ℝ) (A₀ Ψ₀ h : ℝ) (fill : IsAngularFilling U Γ B p s I)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a 1 A₀ Ψ₀) :
    ∃ (d : ℕ) (σ : ℝ), HasPrimitiveSignature Γ K Ψ d σ ∧
      (d = 0 → HasZeroRankData U Γ B p K Ψ ∧
        ∃ (η : ℝ → E3) (P lam : ℝ) (m : ℝ → ℝ),
          IsClosedCurve η P ∧ Set.range η = Γ ∧ m 0 = h ∧ Function.Periodic m P ∧
          ∀ l, parallelCurrentCoeff B (η l) = lam ∧
            deriv (Frenet.curvature η) l / Frenet.curvature η l = 0 ∧
            Frenet.torsion η l - lam / 2 = 0) := by
  obtain ⟨_, _, d, σ, sig, zero, _⟩ := ranks U Γ B p s I fill _ _ _ _ _ _ _ _ core
  refine ⟨d, σ, sig, ?_⟩
  rintro rfl
  obtain ⟨η, P, orbit, image, velocity⟩ := fill.axis.2
  obtain ⟨_, _, E, lam, γ, all⟩ := moments U Γ B p s I fill Φ K Ψ A a A₀ Ψ₀ σ core sig
  obtain ⟨m, α, β, a₄, b₄, c₄, d₄, e₄, mh, data⟩ := all η P orbit image velocity h
  have xy := rigid P E (2 * E ^ 2 - lam ^ 2 * E / 2) lam (lam - γ / 2) α β
    (3 / A₀ * b₄) (3 / A₀ * c₄) (3 / A₀ * d₄) (3 / A₀ * e₄)
    (fun l => Frenet.curvature η l ^ 2)
    (fun l => deriv (Frenet.curvature η) l / Frenet.curvature η l)
    (fun l => Frenet.torsion η l - lam / 2) m data.solution
  exact ⟨zero rfl, η, P, lam, m, orbit, image, mh, data.solution.m_periodic,
    fun l => ⟨data.current l, xy l⟩⟩

-- Unscale the two rows of 10 back to X156 (4), (6), (7). Check the
-- coefficient corrected in S6 and the two current terms by arithmetic.
example (B : E3 → E3) (Ψ : E3 → ℝ) (η : ℝ → E3) (P A₀ E lam γ : ℝ)
    (m : ℝ → ℝ) (α β a₄ b₄ c₄ d₄ e₄ : ℝ) (_hA : 0 < A₀)
    (data : HasPhysicalMoments B Ψ η P A₀ E lam γ m α β a₄ b₄ c₄ d₄ e₄) (l : ℝ) :
    let k := Frenet.curvature η
    let w := fun s => k s ^ 2
    let x := fun s => deriv k s / k s
    let y := fun s => Frenet.torsion η s - lam / 2
    let D := fun a b c : ℝ => w l * (a + 2 * m l * b + m l ^ 2 * c) + c / w l
    let current := fderiv ℝ (Moments.Vlambda B) (η l)
    let V := Moments.V B (η l)
    let Z := Moments.W η l - m l • V;
    -8 * deriv (deriv (Moments.S E x y)) l = current V - 24 / A₀ * D c₄ d₄ e₄ ∧
    -8 * deriv (Moments.T E (2 * E ^ 2 - lam ^ 2 * E / 2) lam
      (lam - γ / 2) w x y m) l = current Z - 24 / A₀ * D b₄ c₄ d₄ := by
  dsimp only
  have hw : 0 < Frenet.curvature η l ^ 2 := data.solution.w_pos l
  have h (z : ℝ) : z / (Frenet.curvature η l ^ 2) =
      z * (Frenet.curvature η l ^ 2 * ((Frenet.curvature η l ^ 2)⁻¹) ^ 2) := by
    rw [div_eq_mul_inv, sq ((Frenet.curvature η l ^ 2)⁻¹), ← mul_assoc (Frenet.curvature η l ^ 2),
      mul_inv_cancel₀ hw.ne', one_mul]
  rw [data.solution.first, data.solution.second, data.first_current, data.second_current]
  simp only [h]
  constructor <;> ring

-- Given the constant curvature step in 11, feed the same data and the
-- torsion conclusion of 10 into 08, with no change of length units.
example (close : ClosedFrenetCircle) (Γ : Set E3) (B : E3 → E3) (Ψ : E3 → ℝ)
    (η : ℝ → E3) (P A₀ E lam γ : ℝ) (m : ℝ → ℝ) (α β a₄ b₄ c₄ d₄ e₄ : ℝ)
    (orbit : IsClosedCurve η P) (image : Set.range η = Γ)
    (data : HasPhysicalMoments B Ψ η P A₀ E lam γ m α β a₄ b₄ c₄ d₄ e₄)
    (hk : ∀ l, Frenet.curvature η l = Frenet.curvature η 0)
    (hy : ∀ l, Frenet.torsion η l - lam / 2 = 0) :
    lam / 2 = 0 ∧ ∃ o e, IsAxisCircle Γ o e (Frenet.curvature η 0)⁻¹ := by
  obtain ⟨ht, ⟨o, e, circle, _⟩, _⟩ := close.1 η P (Frenet.curvature η 0) (lam / 2)
    ⟨orbit.period_pos, orbit.periodic, data.smooth.of_le (by simp),
      data.unit_speed, data.curvature_pos 0, hk, fun l => sub_eq_zero.mp (hy l)⟩
  exact ⟨ht, o, e, image ▸ circle⟩

-- In the original units, 11 consumes precisely the rank-zero branch of 06
-- and gives the circle input for 40 and 41.
example (ranks : PrimitiveRanks) (circle : ZeroHessianCircle) (U Γ : Set E3)
    (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ) (Φ : ℝ → E3 → E3)
    (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ)
    (fill : IsAngularFilling U Γ B p s I)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀) :
    ∃ (d : ℕ) (σ : ℝ), HasPrimitiveSignature Γ K Ψ d σ ∧
      (d = 0 → ∃ o e r, IsAxisCircle Γ o e r) := by
  obtain ⟨_, _, d, σ, sig, _, _⟩ := ranks U Γ B p s I fill _ _ _ _ _ _ _ _ core
  refine ⟨d, σ, sig, ?_⟩
  rintro rfl
  obtain ⟨_, o, e, k, _, _, eq, _⟩ := circle U Γ B p s I fill _ _ _ _ _ _ _ _ _ core sig
  exact ⟨o, e, k⁻¹, eq⟩

open FillingExample

-- Expand the binomial coefficients and shear in the signed witness.
example (signed : ZeroHessianMoments_witness) (p₀ ε : ℝ) (sign : ε = 1 ∨ ε = -1) :
    let η : ℝ → E3 := fun l => !₂[Real.cos l, Real.sin l, 0]
    ∃ Ψ : E3 → ℝ, ∀ l a b : ℝ,
      let d := a • Frenet.normal η l + b • Frenet.binormal η l
      let k := Frenet.curvature η l
      iteratedFDeriv ℝ 4 Ψ (η l) (fun _ => d) / 24 =
        ε * ((k * a) ^ 2 + (b / k) ^ 2) ^ 2 := by
  obtain ⟨_, _, v, _, _, _, _, _, _, _, _, _, data⟩ := signed p₀ ε sign
  refine ⟨fun x => ε * v x ^ 2, ?_⟩
  intro l a b
  dsimp only
  rw [data.quartic l a b]
  ring

-- Both signed examples have the physical subtractions in the indicated
-- order. Their hypotheses include the exact orbit needed in 09.
example (signed : ZeroHessianMoments_witness) (moments : ZeroHessianMoments)
    (circle : ZeroHessianCircle) (p₀ ε : ℝ) (sign : ε = 1 ∨ ε = -1) :
    let η : ℝ → E3 := fun l => !₂[Real.cos l, Real.sin l, 0]
    ∃ (B : E3 → E3) (m : ℝ → ℝ),
      HasIdentityTransverseReturn Γ B ∧ m 0 = 1 ∧ Function.Periodic m (2 * Real.pi) ∧
      (∀ x ∈ Γ, parallelCurrentCoeff B x = 0) ∧
      ∀ l, 4 * ε = fderiv ℝ (Moments.Vlambda B) (η l) (Moments.V B (η l)) / 8 ∧
        -4 * ε = fderiv ℝ (Moments.Vlambda B) (η l)
          (Moments.W η l - (1 : ℝ) • Moments.V B (η l)) / 8 := by
  obtain ⟨_, _, _, _, _, _, fill, core, sig, orbit, image, velocity, data⟩ := signed p₀ ε sign
  obtain ⟨_, ret, _, _, _, all⟩ := moments _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ core sig
  obtain ⟨m, _, _, _, _, _, _, _, mh, out⟩ := all _ _ orbit image velocity 1
  exact ⟨_, m, ret, mh, out.solution.m_periodic,
    (circle _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ _ core sig).1,
    fun l => ⟨data.first_current l, data.second_current l⟩⟩

-- The flat witness tests 11 in all field units and 09 at unit strength.
example (flat : ZeroHessianCircle_witness) (moments : ZeroHessianMoments)
    (circle : ZeroHessianCircle) (b p₀ c : ℝ) (hb : 0 < b) :
    (∀ x ∈ Γ, parallelCurrentCoeff (b • resonant) x = 0) ∧
    HasIdentityTransverseReturn Γ resonant := by
  obtain ⟨fill, core, sig⟩ := flat b p₀ c hb
  obtain ⟨unit, normalized, rank⟩ := flat 1 p₀ c one_pos
  rw [one_smul] at unit normalized
  rw [one_pow] at normalized
  exact ⟨(circle _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ _ core sig).1,
    (moments _ _ _ _ _ _ unit _ _ _ _ _ _ _ _ normalized rank).2.1⟩

end QS
