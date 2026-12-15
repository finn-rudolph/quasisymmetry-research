module

public import QS.Proofs.ZeroJoinEstimates
public import QS.Defs.ActionAverage
import QS.Lib.FrenetCross
import QS.Lib.Vector3
import QS.Proofs.PropagateFlat
import QS.Proofs.AngularDefect
import QS.Proofs.ZeroJoinFacts

/-! Lane M250, companion 34 (`statements/ZeroPairingJoin.md`). The exact strain equations for
the departure `v = K - R`, X155/continuation (3) before replacing `B` by the reference `B_*`:
$$ \operatorname{div} v = 0,\qquad (\mathcal L_v g)(B, \cdot) = -h\,d\Psi,\qquad Bh = 0, $$
with `h = currentDefect B Φ`. They follow from 03 (`AngularDefect.proof`: `𝓛_K B♭ = -h dΨ`,
`Bh = 0`), `[K, B] = 0` and `div K = 0`, since `R` is Killing and divergence free. Contracting
with `∇Ψ` gives `|h| |∇Ψ| ≤ 2 |B| |Dv|` ("The strain equation contracted against `∇Ψ` gives (1)
for `h`, using `𝓛_R g = 0`"), so `h = 0` on the joining leaf and `h → 0` near it. For any
reference `(B_*, ψ)` the identity holds up to `(2|Dv||B - B_*| + |h||∇Ψ - ∇ψ|)|w|`, a product of
small quantities (`strain_reference_error`), and `|K|² B = K × ∇Ψ + A K` (`field_reconstruction`).
Inputs of the open `zeroJoin_fixed_mode`; not used by the proof of 34. -/

public section

namespace QS

open Set

/-- `R = e × (x - o)` has derivative `w ↦ e × w`. -/
theorem hasFDerivAt_rotationField (o e x : E3) :
    HasFDerivAt (rotationField o e) (crossLeftCLM e) x := by
  have h : rotationField o e = fun y => crossLeftCLM e (y - o) :=
    funext (rotationField_eq_crossLeftCLM o e)
  rw [h]
  have := (crossLeftCLM e).hasFDerivAt.comp x ((hasFDerivAt_id x).sub_const o)
  rw [ContinuousLinearMap.comp_id] at this
  exact this

/-- `w ↦ e × w` is antisymmetric (`R` is Killing). -/
theorem inner_cross_add_inner_cross (e u w : E3) :
    inner ℝ (cross e u) w + inner ℝ u (cross e w) = 0 := by
  simp only [inner_eq_coords, cross_coord0, cross_coord1, cross_coord2]
  ring

/-- `R` is divergence free. -/
theorem divergence_rotationField (o e x : E3) : divergence (rotationField o e) x = 0 := by
  simp only [divergence, partialDeriv, (hasFDerivAt_rotationField o e x).fderiv,
    crossLeftCLM_apply, Fin.sum_univ_three, cross_coord0, cross_coord1, cross_coord2]
  simp

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

theorem ZeroJoinSetting.fderiv_departure (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀)
    {x : E3} (hx : x ∈ V) :
    fderiv ℝ (K - rotationField o e) x = fderiv ℝ K x - crossLeftCLM e := by
  have hKd : DifferentiableAt ℝ K x :=
    (h.action.action.generator_smooth.contDiffAt
      (h.band.label.isOpen.mem_nhds hx)).differentiableAt (by simp)
  rw [fderiv_sub hKd (hasFDerivAt_rotationField o e x).differentiableAt,
    (hasFDerivAt_rotationField o e x).fderiv]

/-- **Exact strain identity.** `(𝓛_v g)(B, w) = -h dΨ(w)` on `V`. -/
theorem ZeroJoinSetting.strain_eq (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∀ x ∈ V, ∀ w : E3,
      inner ℝ (fderiv ℝ (K - rotationField o e) x (B x)) w +
          inner ℝ (B x) (fderiv ℝ (K - rotationField o e) x w) =
        -currentDefect B Φ x * fderiv ℝ Ψ x w := by
  intro x hx w
  have hlie := (AngularDefect.proof.1 V B p s I h.band h.leaves Φ K Ψ A a
    h.action).identities.lie_eq x hx w
  have hcomm := h.action.commute x hx
  rw [VectorField.lieBracket, sub_eq_zero] at hcomm
  simp only [lieMagneticForm] at hlie
  rw [hcomm] at hlie
  rw [h.fderiv_departure hx]
  simp only [sub_apply, crossLeftCLM_apply, inner_sub_left, inner_sub_right]
  linarith [inner_cross_add_inner_cross e (B x) w]

/-- **The departure is divergence free.** -/
theorem ZeroJoinSetting.divergence_departure (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∀ x ∈ V, divergence (K - rotationField o e) x = 0 := by
  intro x hx
  have hK := h.action.solenoidal x hx
  have hR := divergence_rotationField o e x
  simp only [divergence, partialDeriv] at hK hR ⊢
  rw [h.fderiv_departure hx]
  have hR' : ∑ i : Fin 3, (crossLeftCLM e) (EuclideanSpace.single i 1) i = 0 := by
    rw [← hR]
    simp only [(hasFDerivAt_rotationField o e x).fderiv]
  simp only [sub_apply, PiLp.sub_apply, Finset.sum_sub_distrib, hK, hR',
    sub_zero]

/-- **The defect is transported by `B`** (03). -/
theorem ZeroJoinSetting.defect_transport (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∀ x ∈ V, fderiv ℝ (currentDefect B Φ) x (B x) = 0 :=
  (AngularDefect.proof.1 V B p s I h.band h.leaves Φ K Ψ A a
    h.action).identities.defect_transport

/-- **The defect is controlled by `Dv`**: `|h| |∇Ψ|² ≤ 2 |B| |Dv| |∇Ψ|`. -/
theorem ZeroJoinSetting.abs_defect_mul_le (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∀ x ∈ V, |currentDefect B Φ x| * ‖gradient Ψ x‖ ^ 2 ≤
      2 * ‖B x‖ * ‖fderiv ℝ (K - rotationField o e) x‖ * ‖gradient Ψ x‖ := by
  intro x hx
  set g := gradient Ψ x
  set L := fderiv ℝ (K - rotationField o e) x
  have hs := h.strain_eq x hx g
  rw [fderiv_eq_inner_gradient, real_inner_self_eq_norm_sq] at hs
  have h1 : |inner ℝ (L (B x)) g| ≤ ‖L‖ * ‖B x‖ * ‖g‖ :=
    (abs_real_inner_le_norm _ _).trans
      (mul_le_mul_of_nonneg_right (L.le_opNorm _) (norm_nonneg _))
  have h2 : |inner ℝ (B x) (L g)| ≤ ‖B x‖ * (‖L‖ * ‖g‖) :=
    (abs_real_inner_le_norm _ _).trans
      (mul_le_mul_of_nonneg_left (L.le_opNorm _) (norm_nonneg _))
  have h3 : |currentDefect B Φ x| * ‖g‖ ^ 2 = |inner ℝ (L (B x)) g + inner ℝ (B x) (L g)| := by
    rw [hs, abs_mul, abs_neg, abs_of_nonneg (sq_nonneg ‖g‖)]
  rw [h3]
  calc |inner ℝ (L (B x)) g + inner ℝ (B x) (L g)|
      ≤ |inner ℝ (L (B x)) g| + |inner ℝ (B x) (L g)| := abs_add_le _ _
    _ ≤ ‖L‖ * ‖B x‖ * ‖g‖ + ‖B x‖ * (‖L‖ * ‖g‖) := add_le_add h1 h2
    _ = 2 * ‖B x‖ * ‖L‖ * ‖g‖ := by ring

/-- **The defect vanishes on the joining leaf** (where `Dv = 0` and `∇Ψ = a ∇s ≠ 0`). -/
theorem ZeroJoinSetting.defect_eq_zero_on_leaf
    (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∀ x ∈ leaf V s t₀, currentDefect B Φ x = 0 := by
  intro x hx
  have hb := h.abs_defect_mul_le x hx.1
  rw [h.fderiv_departure_eq_zero x hx, norm_zero, mul_zero, zero_mul] at hb
  have hg : gradient Ψ x ≠ 0 := by
    rw [h.action.speed x hx.1, hx.2]
    exact smul_ne_zero h.speed_ne_zero (h.band.label.regular x hx.1)
  have hpos : 0 < ‖gradient Ψ x‖ ^ 2 := by positivity
  have := nonpos_of_mul_nonpos_left hb hpos
  exact abs_eq_zero.1 (le_antisymm (by linarith [this]) (abs_nonneg _))

/-- **Replacing the coefficients by a reference costs quadratic errors** (X155 §1: "Replacing
coefficients in the strain equations for `v` by a rotational reference determined by the
solution itself costs quadratic errors"). For any field `B_*` and scalar `ψ`,
`|(𝓛_v g)(B_*, w) + h dψ(w)| ≤ (2 |Dv| |B - B_*| + |h| |∇Ψ - ∇ψ|) |w|`. -/
theorem ZeroJoinSetting.strain_reference_error
    (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) {Bs : E3 → E3} {ψ : E3 → ℝ} :
    ∀ x ∈ V, ∀ w : E3,
      |inner ℝ (fderiv ℝ (K - rotationField o e) x (Bs x)) w +
          inner ℝ (Bs x) (fderiv ℝ (K - rotationField o e) x w) +
          currentDefect B Φ x * fderiv ℝ ψ x w| ≤
        (2 * ‖fderiv ℝ (K - rotationField o e) x‖ * ‖B x - Bs x‖ +
          |currentDefect B Φ x| * ‖gradient Ψ x - gradient ψ x‖) * ‖w‖ := by
  intro x hx w
  set L := fderiv ℝ (K - rotationField o e) x
  set c := currentDefect B Φ x
  have hs : inner ℝ (L (B x)) w + inner ℝ (B x) (L w) = -c * fderiv ℝ Ψ x w :=
    h.strain_eq x hx w
  have key : inner ℝ (L (Bs x)) w + inner ℝ (Bs x) (L w) + c * fderiv ℝ ψ x w =
      -(inner ℝ (L (B x - Bs x)) w + inner ℝ (B x - Bs x) (L w)) -
        c * inner ℝ (gradient Ψ x - gradient ψ x) w := by
    rw [fderiv_eq_inner_gradient] at hs ⊢
    rw [map_sub, inner_sub_left, inner_sub_left, inner_sub_left]
    linear_combination hs
  rw [key]
  have h1 : |inner ℝ (L (B x - Bs x)) w| ≤ ‖L‖ * ‖B x - Bs x‖ * ‖w‖ :=
    (abs_real_inner_le_norm _ _).trans
      (mul_le_mul_of_nonneg_right (L.le_opNorm _) (norm_nonneg _))
  have h2 : |inner ℝ (B x - Bs x) (L w)| ≤ ‖B x - Bs x‖ * (‖L‖ * ‖w‖) :=
    (abs_real_inner_le_norm _ _).trans
      (mul_le_mul_of_nonneg_left (L.le_opNorm _) (norm_nonneg _))
  have h3 : |c * inner ℝ (gradient Ψ x - gradient ψ x) w| ≤
      |c| * (‖gradient Ψ x - gradient ψ x‖ * ‖w‖) := by
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (abs_real_inner_le_norm _ _) (abs_nonneg _)
  calc |-(inner ℝ (L (B x - Bs x)) w + inner ℝ (B x - Bs x) (L w)) -
          c * inner ℝ (gradient Ψ x - gradient ψ x) w|
      ≤ |inner ℝ (L (B x - Bs x)) w| + |inner ℝ (B x - Bs x) (L w)| +
          |c * inner ℝ (gradient Ψ x - gradient ψ x) w| := by
        have a1 := abs_le.1 (le_refl |inner ℝ (L (B x - Bs x)) w|)
        have a2 := abs_le.1 (le_refl |inner ℝ (B x - Bs x) (L w)|)
        have a3 := abs_le.1 (le_refl |c * inner ℝ (gradient Ψ x - gradient ψ x) w|)
        rw [abs_le]
        constructor <;> linarith [a1.1, a1.2, a2.1, a2.2, a3.1, a3.2]
    _ ≤ ‖L‖ * ‖B x - Bs x‖ * ‖w‖ + ‖B x - Bs x‖ * (‖L‖ * ‖w‖) +
          |c| * (‖gradient Ψ x - gradient ψ x‖ * ‖w‖) := add_le_add (add_le_add h1 h2) h3
    _ = (2 * ‖L‖ * ‖B x - Bs x‖ + |c| * ‖gradient Ψ x - gradient ψ x‖) * ‖w‖ := by ring

/-- **Reconstruction of the field** (X155 §1: "`B = (K × ∇Ψ + A(Ψ) K)/|K|²`"):
`|K|² B = K × ∇Ψ + A K` on `V`. -/
theorem ZeroJoinSetting.field_reconstruction
    (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∀ x ∈ V, ‖K x‖ ^ 2 • B x = cross (K x) (gradient Ψ x) + A (s x) • K x := by
  intro x hx
  rw [h.action.primitive.gradient_eq x hx, cross_cross_eq, ← h.action.pairing x hx,
    angularPairing, real_inner_self_eq_norm_sq, real_inner_comm]
  abel

end QS
