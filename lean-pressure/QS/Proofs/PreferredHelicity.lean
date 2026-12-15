module

public import QS.Statements.PreferredHelicity
import Mathlib.Analysis.Complex.CoveringMap
import Mathlib.Topology.Homotopy.Lifting
import Mathlib.Analysis.Convex.Contractible
import Mathlib.AlgebraicTopology.FundamentalGroupoid.SimplyConnected
import Mathlib.Topology.Covering.Quotient
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import QS.Lib.FrenetCross
import QS.Proofs.PlaneMeridian

/-! Proof of companion 42, `statements/PreferredHelicity.md`.

For one leaf `S` and one primitive representation `(X, M, N, b)`:

* `W_e ∘ X` and `Z_{e,d} ∘ X` are nonvanishing doubly periodic maps of the plane. They have
  continuous arguments whose periods are the windings of the coordinate cycles.
* The rotation orbit through `X 0` lifts through `X` to a path from `0` to `2π(p, q)`.
  Invariance of `|B|` with a nonconstant waveform gives `M p = N q`, invariance of `W_e` gives
  `p k₁ + q k₂ = 0`, and the turning of `Z_{e,d}` gives `p n₁ + q n₂ = 1`.
* With coprime core windings `(k₁, k₂)` (a meridian exists) this forces `(k₁, k₂) = ±(M, -N)`
  and a unimodular winding matrix, so an integral change of basis gives the preferred marking.

The two topological inputs on the leaf are `PreferredLeaf_offAxis` (proved by a half-turn) and
`PreferredLeaf_meridian` (proved from the label on the meridian half-plane). The latter rests
on the lemma of planar topology `PreferredPlane_meridian`, proved in
`QS/Proofs/PlaneMeridian.lean` (`PlaneMeridian_plane`). -/

namespace QS

open Real

/-! ### Topological input -/

/-- Planar topology: a connected regular level curve of `σ` that bounds a compact
sublevel region around the origin carries a closed loop winding once about the origin. Here `Ω`
is the open domain of `σ`, not containing the origin. Proved in `QS.Proofs.PlaneMeridian`
(lifting to the log plane; `PlaneMeridian_no_log` and `PlaneMeridian_two_loops`). -/
theorem PreferredPlane_meridian {Ω : Set (ℝ × ℝ)} {σ : ℝ × ℝ → ℝ} {t : ℝ} (hΩ : IsOpen Ω)
    (h0 : (0 : ℝ × ℝ) ∉ Ω) (hσ : ContDiffOn ℝ 1 σ Ω)
    (hreg : ∀ w ∈ Ω, σ w = t → fderiv ℝ σ w ≠ 0)
    (hconn : IsConnected {w | w ∈ Ω ∧ σ w = t})
    (hcpt : IsCompact (insert 0 {w | w ∈ Ω ∧ σ w ≤ t}))
    (hnhds : insert 0 {w | w ∈ Ω ∧ σ w ≤ t} ∈ nhds (0 : ℝ × ℝ)) :
    ∃ h : ℝ → ℝ × ℝ, Continuous h ∧ h (2 * π) = h 0 ∧ (∀ v, h v ∈ Ω ∧ σ (h v) = t) ∧
      (HasWinding h 1 ∨ HasWinding h (-1)) :=
  PlaneMeridian_plane hΩ h0 hσ hreg hconn hcpt hnhds

/-- The half-turn about the line through `o` in direction `e`. -/
theorem PreferredHalfTurn_vec (e y : E3) : rotateVector e π y = (2 * inner ℝ y e) • e - y := by
  simp only [rotateVector, cos_pi, sin_pi, zero_smul, add_zero, neg_smul, one_smul]
  rw [show (1 - (-1 : ℝ)) = 2 by norm_num]
  abel

/-- A leaf avoids the rotation line. At a point of the line the half-turn fixes the point, so
`B` and `∇s` are both parallel to the line, contradicting `B · ∇s = 0` with both nonzero. -/
theorem PreferredLeaf_offAxis : ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsAngularFilling U Γ B p s I →
      ∀ (o e : E3) (r : ℝ), IsAxisCircle Γ o e r → IsRotationSymmetry U Γ B s I o e →
        ∀ t ∈ I, ∀ d : E3, ‖d‖ = 1 → inner ℝ d e = 0 →
          ∀ x ∈ leaf (U \ Γ) s t, azimuthProjection o e d x ≠ 0 := by
  intro U Γ B p s I hF o e r hΓ hR t ht d hd hde x hx hZ
  have he : ‖e‖ = 1 := hΓ.1
  have hee : inner ℝ e e = (1 : ℝ) := by rw [real_inner_self_eq_norm_sq, he, one_pow]
  simp only [azimuthProjection, Prod.mk_eq_zero] at hZ
  obtain ⟨hZ1, hZ2⟩ := hZ
  have hed : inner ℝ e d = 0 := by rw [real_inner_comm]; exact hde
  have hframe := eq_frame_sum he hd hed (x - o)
  rw [hZ1, hZ2, zero_smul, zero_smul, add_zero, add_zero] at hframe
  have hxU : x ∈ U \ Γ := hx.1
  have hV : IsOpen (U \ Γ) := hF.label.isOpen
  -- the label is invariant under the half-turn
  have hsinv : ∀ z ∈ U \ Γ, s (rotatePoint o e π z) = s z := by
    intro z hz
    have hzI : s z ∈ I := by rw [← hF.label.image_eq]; exact ⟨z, hz, rfl⟩
    have h := (hR π).2.2 (s z) hzI
    have hmem : rotatePoint o e π z ∈ leaf (U \ Γ) s (s z) := by
      rw [← h]; exact ⟨z, ⟨hz, rfl⟩, rfl⟩
    exact hmem.2
  -- the half-turn reverses the normal directions through `x`
  have hflip : ∀ w : E3, inner ℝ w e = 0 → ∀ τ : ℝ,
      rotatePoint o e π (x + τ • w) = x + (-τ) • w := by
    intro w hw τ
    have hy : x + τ • w - o = inner ℝ (x - o) e • e + τ • w := by
      rw [← hframe]; abel
    have hin : inner ℝ (x + τ • w - o) e = inner ℝ (x - o) e := by
      rw [hy, inner_add_left, real_inner_smul_left, real_inner_smul_left, hee, hw]; ring
    rw [rotatePoint, PreferredHalfTurn_vec, hin, hy]
    have hx' : x = o + inner ℝ (x - o) e • e := by
      rw [← hframe]; abel
    conv_rhs => rw [hx']
    rw [two_mul, add_smul, neg_smul]
    abel
  have hfix : rotatePoint o e π x = x := by simpa using hflip 0 (by simp) 0
  -- the derivative of `s` vanishes in normal directions
  have hsd : DifferentiableAt ℝ s x :=
    (hF.label.smooth.contDiffAt (hV.mem_nhds hxU)).differentiableAt (by simp)
  have hnorm : ∀ w : E3, inner ℝ w e = 0 → fderiv ℝ s x w = 0 := by
    intro w hw
    have hline : HasDerivAt (fun τ : ℝ => x + τ • w) w 0 := by
      simpa using ((hasDerivAt_id (0 : ℝ)).smul_const w).const_add x
    have hline' : HasDerivAt (fun τ : ℝ => x + (-τ) • w) (-w) 0 := by
      simpa using ((hasDerivAt_neg (0 : ℝ)).smul_const w).const_add x
    have hg : HasDerivAt (fun τ : ℝ => s (x + τ • w)) (fderiv ℝ s x w) 0 :=
      hsd.hasFDerivAt.comp_hasDerivAt_of_eq 0 hline (by simp)
    have hg' : HasDerivAt (fun τ : ℝ => s (x + (-τ) • w)) (fderiv ℝ s x (-w)) 0 :=
      hsd.hasFDerivAt.comp_hasDerivAt_of_eq 0 hline' (by simp)
    have hev : ∀ᶠ τ in nhds (0 : ℝ), x + τ • w ∈ U \ Γ := by
      have hc : Continuous fun τ : ℝ => x + τ • w := by fun_prop
      exact hc.continuousAt.preimage_mem_nhds (by simpa using hV.mem_nhds hxU)
    have heq : (fun τ : ℝ => s (x + (-τ) • w)) =ᶠ[nhds 0] fun τ => s (x + τ • w) := by
      filter_upwards [hev] with τ hτ
      rw [← hflip w hw τ, hsinv _ hτ]
    have := hg'.unique (hg.congr_of_eventuallyEq heq)
    rw [map_neg] at this
    linarith
  have hgrad : ∀ w : E3, inner ℝ w e = 0 → inner ℝ (gradient s x) w = 0 := by
    intro w hw
    rw [gradient, InnerProductSpace.toDual_symm_apply]
    exact hnorm w hw
  -- the field is parallel to the line
  have hBflip : ∀ w : E3, inner ℝ w e = 0 → inner ℝ (B x) w = 0 := by
    intro w hw
    have h := (hR π).2.1 x hxU.1
    rw [hfix, PreferredHalfTurn_vec] at h
    have h2 := congrArg (fun z => inner ℝ z w) h
    simp only [inner_sub_left, real_inner_smul_left, real_inner_comm w e, hw, mul_zero,
      zero_sub] at h2
    linarith
  have hce : inner ℝ (cross e d) e = 0 := inner_cross_self_left e d
  have hB := eq_frame_sum he hd hed (B x)
  rw [hBflip d hde, hBflip _ hce, zero_smul, zero_smul, add_zero, add_zero] at hB
  have hG := eq_frame_sum he hd hed (gradient s x)
  rw [hgrad d hde, hgrad _ hce, zero_smul, zero_smul, add_zero, add_zero] at hG
  have htan := hF.label.tangent x hxU
  rw [hB, hG, real_inner_smul_left, real_inner_smul_right, hee, mul_one] at htan
  rcases mul_eq_zero.1 htan with h0 | h0
  · exact hF.equilibrium.nonzero x hxU.1 (by rw [hB, h0, zero_smul])
  · exact hF.label.regular x hxU (by rw [hG, h0, zero_smul])

/-! ### Windings and arguments -/

/-- No multiple of `2π` lies strictly between two consecutive ones. -/
theorem PreferredAngle_half {k k₀ : ℤ} (h : (k : ℝ) * (2 * π) = ((k₀ : ℝ) + 1 / 2) * (2 * π)) :
    False := by
  have hπ : (2 * π) ≠ 0 := by positivity
  have h1 : (k : ℝ) = k₀ + 1 / 2 := mul_right_cancel₀ hπ h
  have h2 : ((2 * k : ℤ) : ℝ) = ((2 * k₀ + 1 : ℤ) : ℝ) := by push_cast; linarith
  have h3 : 2 * k = 2 * k₀ + 1 := by exact_mod_cast h2
  omega

/-- A continuous function on `[0, L]` with values in `2πℤ` is constant. -/
theorem PreferredAngle_const {f : ℝ → ℝ} {L : ℝ} (hL : 0 ≤ L) (hf : ContinuousOn f (Set.Icc 0 L))
    (hint : ∀ v ∈ Set.Icc 0 L, ∃ k : ℤ, f v = k * (2 * π)) : f L = f 0 := by
  obtain ⟨k₀, hk₀⟩ := hint 0 ⟨le_rfl, hL⟩
  obtain ⟨kL, hkL⟩ := hint L ⟨hL, le_rfl⟩
  by_contra hne
  have hk : k₀ ≠ kL := by rintro rfl; exact hne (by rw [hkL, hk₀])
  rcases lt_or_gt_of_ne hk with hlt | hgt
  · have hlt' : (k₀ : ℝ) + 1 ≤ kL := by exact_mod_cast hlt
    have hmem : ((k₀ : ℝ) + 1 / 2) * (2 * π) ∈ Set.Icc (f 0) (f L) := by
      rw [hk₀, hkL]
      constructor <;> nlinarith [pi_pos]
    obtain ⟨v, hv, hfv⟩ := intermediate_value_Icc hL hf hmem
    obtain ⟨k, hk'⟩ := hint v hv
    rw [hk'] at hfv
    exact PreferredAngle_half hfv
  · have hgt' : (kL : ℝ) + 1 ≤ k₀ := by exact_mod_cast hgt
    have hmem : ((kL : ℝ) + 1 / 2) * (2 * π) ∈ Set.Icc (f L) (f 0) := by
      rw [hk₀, hkL]
      constructor <;> nlinarith [pi_pos]
    obtain ⟨v, hv, hfv⟩ := intermediate_value_Icc' hL hf hmem
    obtain ⟨k, hk'⟩ := hint v hv
    rw [hk'] at hfv
    exact PreferredAngle_half hfv

/-- Two polar representations of one point have angles differing by a multiple of `2π`. -/
theorem PreferredAngle_eq {ρ ρ' a a' : ℝ} (hρ : 0 < ρ) (hρ' : 0 < ρ')
    (h : ((ρ * cos a, ρ * sin a) : ℝ × ℝ) = (ρ' * cos a', ρ' * sin a')) :
    ∃ k : ℤ, a - a' = k * (2 * π) := by
  have h1 : ρ * cos a = ρ' * cos a' := congrArg Prod.fst h
  have h2 : ρ * sin a = ρ' * sin a' := congrArg Prod.snd h
  have e1 := sin_sq_add_cos_sq a
  have e2 := sin_sq_add_cos_sq a'
  have hsq : ρ ^ 2 = ρ' ^ 2 := by
    linear_combination (ρ * cos a + ρ' * cos a') * h1 + (ρ * sin a + ρ' * sin a') * h2 -
      ρ ^ 2 * e1 + ρ' ^ 2 * e2
  have hρρ : ρ = ρ' := (pow_left_inj₀ hρ.le hρ'.le two_ne_zero).1 hsq
  subst hρρ
  have hc : cos a = cos a' := mul_left_cancel₀ hρ.ne' h1
  have hs : sin a = sin a' := mul_left_cancel₀ hρ.ne' h2
  obtain ⟨k, hk⟩ := Real.Angle.angle_eq_iff_two_pi_dvd_sub.1 (Real.Angle.cos_sin_inj hc hs)
  exact ⟨k, by rw [hk]; ring⟩

theorem PreferredWinding_unique {h : ℝ → ℝ × ℝ} {k k' : ℤ} (hk : HasWinding h k)
    (hk' : HasWinding h k') : k = k' := by
  obtain ⟨-, -, a, ha, hinc, hrep⟩ := hk
  obtain ⟨-, -, a', ha', hinc', hrep'⟩ := hk'
  have h2π : (0 : ℝ) ≤ 2 * π := by positivity
  have hconst := PreferredAngle_const (f := fun u => a u - a' u) h2π (ha.sub ha') (fun u hu => by
    obtain ⟨ρ, hρ, h1⟩ := hrep u hu
    obtain ⟨ρ', hρ', h1'⟩ := hrep' u hu
    exact PreferredAngle_eq hρ hρ' (h1.symm.trans h1'))
  have : (k : ℝ) * (2 * π) = (k' : ℝ) * (2 * π) := by linarith
  exact_mod_cast mul_right_cancel₀ (by positivity : (2 * π) ≠ 0) this

/-- A continuous function on the plane with values in `2πℤ` is constant. -/
theorem PreferredLattice_const {D : ℝ × ℝ → ℝ} (hD : Continuous D)
    (hint : ∀ u, ∃ k : ℤ, D u = k * (2 * π)) (u : ℝ × ℝ) : D u = D 0 := by
  have h := PreferredAngle_const (f := fun τ : ℝ => D (τ • u)) zero_le_one
    (hD.comp (continuous_id.smul continuous_const)).continuousOn (fun v _ => hint _)
  simpa using h

/-- A constant increment along `w` gives integral multiples along `ℤ w`. -/
theorem PreferredLattice_step {A : ℝ × ℝ → ℝ} {w : ℝ × ℝ} {k : ℝ}
    (h : ∀ u, A (u + w) = A u + k) (a : ℤ) : ∀ u : ℝ × ℝ, A (u + (a : ℝ) • w) = A u + a * k := by
  refine Int.induction_on a (fun u => by simp) (fun n ih u => ?_) (fun n ih u => ?_)
  · have h1 := h (u + ((n : ℤ) : ℝ) • w)
    have e : u + (((n : ℤ) + 1 : ℤ) : ℝ) • w = (u + ((n : ℤ) : ℝ) • w) + w := by
      rw [Int.cast_add, Int.cast_one, add_smul, one_smul, add_assoc]
    rw [e, h1, ih u]; push_cast; ring
  · have h1 := h (u + ((-(n : ℤ) - 1 : ℤ) : ℝ) • w)
    have e : u + ((-(n : ℤ) - 1 : ℤ) : ℝ) • w + w = u + ((-(n : ℤ) : ℤ) : ℝ) • w := by
      rw [Int.cast_sub, Int.cast_one, sub_smul, one_smul]; abel
    rw [e, ih u] at h1
    push_cast at h1 ⊢
    linarith

/-- A nonvanishing doubly periodic planar map has a continuous argument with integral periods. -/
theorem PreferredArgument_exists {g : ℝ × ℝ → ℝ × ℝ} (hg : Continuous g) (h0 : ∀ u, g u ≠ 0)
    (hper : ∀ (u : ℝ × ℝ) (a b : ℤ), g (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) = g u) :
    ∃ (A : ℝ × ℝ → ℝ) (k₁ k₂ : ℤ), Continuous A ∧
      (∀ u, ∃ ρ : ℝ, 0 < ρ ∧ g u = (ρ * cos (A u), ρ * sin (A u))) ∧
      ∀ (u : ℝ × ℝ) (a b : ℤ), A (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) =
        A u + ((a * k₁ + b * k₂ : ℤ) : ℝ) * (2 * π) := by
  set G : ℝ × ℝ → ℂ := fun u => ((g u).1 : ℂ) + ((g u).2 : ℂ) * Complex.I with hG
  have hGc : Continuous G :=
    (Complex.continuous_ofReal.comp (continuous_fst.comp hg)).add
      ((Complex.continuous_ofReal.comp (continuous_snd.comp hg)).mul continuous_const)
  have hG0 : ∀ u, G u ≠ 0 := by
    intro u h
    apply h0 u
    have h1 := congrArg Complex.re h
    have h2 := congrArg Complex.im h
    simp [hG] at h1 h2
    exact Prod.ext h1 h2
  have hGp : ∀ (u : ℝ × ℝ) (a b : ℤ), G (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) = G u := by
    intro u a b; simp only [hG, hper]
  obtain ⟨F, ⟨-, hF⟩, -⟩ := Complex.isCoveringMapOn_exp.existsUnique_continuousMap_lifts
    ⟨G, hGc⟩ (a₀ := 0) (e₀ := Complex.log (G 0)) (by simp [Complex.exp_log (hG0 0)])
    (fun u => hG0 u)
  have hFu : ∀ u, Complex.exp (F u) = G u := fun u => congrFun hF u
  set A : ℝ × ℝ → ℝ := fun u => (F u).im with hA
  have hAc : Continuous A := Complex.continuous_im.comp F.continuous
  have hrep : ∀ u, ∃ ρ : ℝ, 0 < ρ ∧ g u = (ρ * cos (A u), ρ * sin (A u)) := by
    intro u
    refine ⟨Real.exp (F u).re, Real.exp_pos _, ?_⟩
    have h1 := congrArg Complex.re (hFu u)
    have h2 := congrArg Complex.im (hFu u)
    rw [Complex.exp_re] at h1
    rw [Complex.exp_im] at h2
    simp [hG] at h1 h2
    exact Prod.ext h1.symm h2.symm
  have hstep : ∀ (a b : ℤ) (u : ℝ × ℝ), ∃ n : ℤ,
      A (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) - A u = n * (2 * π) := by
    intro a b u
    obtain ⟨n, hn⟩ := Complex.exp_eq_exp_iff_exists_int.1
      ((hFu _).trans ((hGp u a b).trans (hFu u).symm))
    refine ⟨n, ?_⟩
    have := congrArg Complex.im hn
    simp at this
    simp only [hA]
    linarith
  have hconst : ∀ (a b : ℤ), ∃ n : ℤ, ∀ u : ℝ × ℝ,
      A (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) = A u + n * (2 * π) := by
    intro a b
    obtain ⟨n, hn⟩ := hstep a b 0
    refine ⟨n, fun u => ?_⟩
    have hc := PreferredLattice_const
      (D := fun u => A (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) - A u)
      ((hAc.comp (continuous_id.add continuous_const)).sub hAc) (hstep a b) u
    linarith
  obtain ⟨k₁, hk₁⟩ := hconst 1 0
  obtain ⟨k₂, hk₂⟩ := hconst 0 1
  simp only [Int.cast_one, Int.cast_zero, one_mul, zero_mul] at hk₁ hk₂
  refine ⟨A, k₁, k₂, hAc, hrep, fun u a b => ?_⟩
  have e : u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π)) =
      (u + (a : ℝ) • ((2 * π, 0) : ℝ × ℝ)) + (b : ℝ) • ((0, 2 * π) : ℝ × ℝ) := by
    ext <;> simp
  rw [e, PreferredLattice_step hk₂ b, PreferredLattice_step hk₁ a]
  push_cast; ring

/-- The winding along a closed lattice line is read off from the periods of the argument. -/
theorem PreferredArgument_winding {g : ℝ × ℝ → ℝ × ℝ} {A : ℝ × ℝ → ℝ} {k₁ k₂ : ℤ}
    (hg : Continuous g) (hA : Continuous A)
    (hper : ∀ (u : ℝ × ℝ) (a b : ℤ), g (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) = g u)
    (hrep : ∀ u, ∃ ρ : ℝ, 0 < ρ ∧ g u = (ρ * cos (A u), ρ * sin (A u)))
    (hlat : ∀ (u : ℝ × ℝ) (a b : ℤ), A (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) =
      A u + ((a * k₁ + b * k₂ : ℤ) : ℝ) * (2 * π))
    (a b : ℤ) : HasWinding (fun τ => g ((a : ℝ) * τ, (b : ℝ) * τ)) (a * k₁ + b * k₂) := by
  have hline : Continuous fun τ : ℝ => ((a : ℝ) * τ, (b : ℝ) * τ) := by fun_prop
  refine ⟨(hg.comp hline).continuousOn, ?_, fun τ => A ((a : ℝ) * τ, (b : ℝ) * τ),
    (hA.comp hline).continuousOn, ?_, fun u _ => hrep _⟩
  · have h := hper 0 a b
    simp only [zero_add] at h
    simp only [mul_zero, h]
    rfl
  · have h := hlat 0 a b
    simp only [zero_add] at h
    simp only [mul_zero, h, Prod.mk_zero_zero]
    ring

/-- Along a path that turns a nonvanishing map `w` times, the argument gains `w` turns. -/
theorem PreferredArgument_pairing {g : ℝ × ℝ → ℝ × ℝ} {A : ℝ × ℝ → ℝ} {k₁ k₂ : ℤ}
    (hA : Continuous A)
    (hrep : ∀ u, ∃ ρ : ℝ, 0 < ρ ∧ g u = (ρ * cos (A u), ρ * sin (A u)))
    (hlat : ∀ (u : ℝ × ℝ) (a b : ℤ), A (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) =
      A u + ((a * k₁ + b * k₂ : ℤ) : ℝ) * (2 * π))
    {c : ℝ → ℝ × ℝ} (hc : ContinuousOn c (Set.Icc 0 (2 * π))) (hc0 : c 0 = 0) {p q w : ℤ}
    (hc1 : c (2 * π) = ((p : ℝ) * (2 * π), (q : ℝ) * (2 * π)))
    (hrot : ∀ v ∈ Set.Icc 0 (2 * π), g (c v) =
      (cos (w * v) * (g 0).1 - sin (w * v) * (g 0).2, sin (w * v) * (g 0).1 + cos (w * v) * (g 0).2)) :
    p * k₁ + q * k₂ = w := by
  obtain ⟨ρ₀, hρ₀, h₀⟩ := hrep 0
  have h2π : (0 : ℝ) ≤ 2 * π := by positivity
  have hfc : ContinuousOn (fun v => A (c v) - (A 0 + (w : ℝ) * v)) (Set.Icc 0 (2 * π)) :=
    (hA.comp_continuousOn hc).sub (by fun_prop)
  have hconst := PreferredAngle_const h2π hfc (fun v hv => by
    obtain ⟨ρ, hρ, h1⟩ := hrep (c v)
    refine PreferredAngle_eq hρ hρ₀ ?_
    rw [← h1, hrot v hv, h₀, cos_add, sin_add]
    ext <;> simp only <;> ring)
  simp only [hc0, mul_zero, add_zero, sub_self] at hconst
  rw [hc1] at hconst
  have h := hlat 0 p q
  simp only [zero_add] at h
  rw [h] at hconst
  have : ((p * k₁ + q * k₂ : ℤ) : ℝ) * (2 * π) = (w : ℝ) * (2 * π) := by linarith
  exact_mod_cast mul_right_cancel₀ (by positivity : (2 * π) ≠ 0) this

/-- A periodic waveform constant along a continuous phase that gains a full period is constant. -/
theorem PreferredPhase_const {b : ℝ → ℝ} (hb : Function.Periodic b (2 * π)) {f : ℝ → ℝ} {L : ℝ}
    (hL : 0 ≤ L) (hf : ContinuousOn f (Set.Icc 0 L)) (hconst : ∀ v ∈ Set.Icc 0 L, b (f v) = b (f 0))
    (hjump : 2 * π ≤ |f L - f 0|) : ∀ x y, b x = b y := by
  have hπ : (0 : ℝ) < 2 * π := by positivity
  suffices h : ∀ x, b x = b (f 0) by intro x y; rw [h x, h y]
  intro x
  rcases le_or_gt (f 0) (f L) with hle | hlt
  · rw [abs_of_nonneg (by linarith)] at hjump
    set n : ℤ := ⌊(x - f 0) / (2 * π)⌋
    have h1 := Int.floor_le ((x - f 0) / (2 * π))
    have h2 := Int.lt_floor_add_one ((x - f 0) / (2 * π))
    rw [le_div_iff₀ hπ] at h1
    rw [div_lt_iff₀ hπ] at h2
    obtain ⟨v, hv, hfv⟩ := intermediate_value_Icc hL hf
      (show x - n * (2 * π) ∈ Set.Icc (f 0) (f L) from ⟨by linarith, by nlinarith⟩)
    rw [← hb.sub_int_mul_eq n, ← hfv, hconst v hv]
  · rw [abs_of_neg (by linarith)] at hjump
    set n : ℤ := ⌈(x - f 0) / (2 * π)⌉
    have h1 := Int.le_ceil ((x - f 0) / (2 * π))
    have h2 : (n : ℝ) - 1 < (x - f 0) / (2 * π) := by
      linarith [Int.ceil_lt_add_one ((x - f 0) / (2 * π))]
    rw [div_le_iff₀ hπ] at h1
    rw [lt_div_iff₀ hπ] at h2
    obtain ⟨v, hv, hfv⟩ := intermediate_value_Icc' hL hf
      (show x - n * (2 * π) ∈ Set.Icc (f L) (f 0) from ⟨by nlinarith, by linarith⟩)
    rw [← hb.sub_int_mul_eq n, ← hfv, hconst v hv]

/-! ### Lifting through a chart -/

/-- Reduction of an angle into `[0, 2π)`. -/
theorem PreferredAngle_reduce (x : ℝ) :
    ∃ k : ℤ, x - k * (2 * π) ∈ Set.Icc 0 (2 * π) := by
  have hπ : (0 : ℝ) < 2 * π := by positivity
  refine ⟨⌊x / (2 * π)⌋, ?_, ?_⟩
  · have h1 := Int.floor_le (x / (2 * π))
    rw [le_div_iff₀ hπ] at h1
    linarith
  · have h2 := Int.lt_floor_add_one (x / (2 * π))
    rw [div_lt_iff₀ hπ] at h2
    linarith

/-- An element of `2πℤ` of absolute value below `2π` vanishes. -/
theorem PreferredLattice_small {k : ℤ} (h : |(k : ℝ) * (2 * π)| < 2 * π) : k = 0 := by
  have hπ : (0 : ℝ) < 2 * π := by positivity
  rw [abs_mul, abs_of_pos hπ] at h
  have h1 : |(k : ℝ)| < 1 := by
    by_contra h'
    nlinarith [not_lt.1 h']
  rw [← Int.cast_abs] at h1
  have h2 : |k| < 1 := by exact_mod_cast h1
  exact Int.abs_lt_one_iff.1 h2

/-- A joint chart is a covering map onto its leaf. -/
theorem PreferredChart_covering {S : Set E3} {B : E3 → E3} {s : E3 → ℝ} {X : ℝ × ℝ → E3}
    (hX : IsJointChart S B s X) (hXS : ∀ u, X u ∈ S) :
    IsCoveringMap (fun u : ℝ × ℝ => (⟨X u, hXS u⟩ : S)) := by
  set f : ℝ × ℝ → S := fun u => ⟨X u, hXS u⟩ with hf
  have hXc : Continuous X := hX.contDiff.continuous
  have hfc : Continuous f := hXc.subtype_mk _
  set Λ : AddSubgroup (ℝ × ℝ) :=
    (AddSubgroup.zmultiples (2 * π)).prod (AddSubgroup.zmultiples (2 * π)) with hΛ
  have hmem : ∀ g : ℝ × ℝ, g ∈ Λ ↔ ∃ m n : ℤ, g = ((m : ℝ) * (2 * π), (n : ℝ) * (2 * π)) := by
    intro g
    simp only [hΛ, AddSubgroup.mem_prod, AddSubgroup.mem_zmultiples_iff, zsmul_eq_mul]
    constructor
    · rintro ⟨⟨m, hm⟩, ⟨n, hn⟩⟩
      exact ⟨m, n, Prod.ext hm.symm hn.symm⟩
    · rintro ⟨m, n, rfl⟩
      exact ⟨⟨m, rfl⟩, ⟨n, rfl⟩⟩
  -- the quotient map property, from the compact square
  set K : Set (ℝ × ℝ) := Set.Icc 0 (2 * π) ×ˢ Set.Icc 0 (2 * π) with hK
  have hKc : IsCompact K := isCompact_Icc.prod isCompact_Icc
  have : CompactSpace K := isCompact_iff_compactSpace.1 hKc
  have hsurjK : Function.Surjective (f ∘ (Subtype.val : K → ℝ × ℝ)) := by
    rintro ⟨x, hx⟩
    rw [← hX.range_eq] at hx
    obtain ⟨u, rfl⟩ := hx
    obtain ⟨m, hm⟩ := PreferredAngle_reduce u.1
    obtain ⟨n, hn⟩ := PreferredAngle_reduce u.2
    refine ⟨⟨(u.1 - m * (2 * π), u.2 - n * (2 * π)), hm, hn⟩, ?_⟩
    simp only [Function.comp_apply, hf, Subtype.mk.injEq]
    refine (hX.fibers _ _).2 ⟨⟨-m, ?_⟩, ⟨-n, ?_⟩⟩ <;> push_cast <;> ring
  have hq : Topology.IsQuotientMap f := by
    have hcomp : Continuous (f ∘ (Subtype.val : K → ℝ × ℝ)) := hfc.comp continuous_subtype_val
    exact Topology.IsQuotientMap.of_comp continuous_subtype_val hfc
      ((hcomp.isClosedMap).isQuotientMap hcomp hsurjK)
  have hcv : ContinuousConstVAdd Λ (ℝ × ℝ) := inferInstance
  have hcov : IsAddQuotientCoveringMap f Λ := by
    refine (isAddQuotientCoveringMap_iff f Λ).2 ⟨hq, hcv, ?_, ?_⟩
    · intro e₁ e₂
      rw [AddAction.mem_orbit_iff]
      simp only [hf, Subtype.mk.injEq]
      rw [hX.fibers]
      constructor
      · rintro ⟨⟨m, hm⟩, ⟨n, hn⟩⟩
        refine ⟨⟨((m : ℝ) * (2 * π), (n : ℝ) * (2 * π)), (hmem _).2 ⟨m, n, rfl⟩⟩, ?_⟩
        rw [AddSubgroup.vadd_def, vadd_eq_add]
        ext <;> simp <;> linarith
      · rintro ⟨⟨g, hg⟩, rfl⟩
        obtain ⟨m, n, rfl⟩ := (hmem g).1 hg
        rw [AddSubgroup.vadd_def, vadd_eq_add]
        exact ⟨⟨m, by simp⟩, ⟨n, by simp⟩⟩
    · intro e
      refine ⟨Metric.ball e π, Metric.ball_mem_nhds e pi_pos, ?_⟩
      rintro ⟨g, hg⟩ ⟨y, ⟨x, hx, rfl⟩, hy⟩
      obtain ⟨m, n, rfl⟩ := (hmem g).1 hg
      dsimp only at hy
      rw [AddSubgroup.vadd_def, vadd_eq_add] at hy
      rw [Metric.mem_ball, Prod.dist_eq] at hx hy
      have hx1 := (le_max_left _ _).trans_lt hx
      have hx2 := (le_max_right _ _).trans_lt hx
      have hy1 := (le_max_left _ _).trans_lt hy
      have hy2 := (le_max_right _ _).trans_lt hy
      simp only [Real.dist_eq, Prod.fst_add, Prod.snd_add] at hx1 hx2 hy1 hy2
      have hm : m = 0 := PreferredLattice_small (by
        rw [abs_lt] at hx1 hy1 ⊢; constructor <;> linarith)
      have hn : n = 0 := PreferredLattice_small (by
        rw [abs_lt] at hx2 hy2 ⊢; constructor <;> linarith)
      subst hm hn
      ext <;> simp
  exact hcov.isCoveringMap

/-- Paths on a leaf lift through a joint chart over one turn. -/
theorem PreferredChart_lift {S : Set E3} {B : E3 → E3} {s : E3 → ℝ} {X : ℝ × ℝ → E3}
    (hX : IsJointChart S B s X) (γ : ℝ → E3) (hγ : Continuous γ) (hγS : ∀ v, γ v ∈ S)
    (u₀ : ℝ × ℝ) (h0 : γ 0 = X u₀) :
    ∃ c : ℝ → ℝ × ℝ, ContinuousOn c (Set.Icc 0 (2 * π)) ∧ c 0 = u₀ ∧
      ∀ v ∈ Set.Icc 0 (2 * π), X (c v) = γ v := by
  have hXS : ∀ u, X u ∈ S := fun u => hX.range_eq ▸ Set.mem_range_self u
  have hcov := PreferredChart_covering hX hXS
  have hπ : (0 : ℝ) < 2 * π := by positivity
  let γ' : C(unitInterval, S) :=
    ⟨fun τ => ⟨γ (2 * π * τ), hγS _⟩,
      (hγ.comp (continuous_const.mul continuous_subtype_val)).subtype_mk _⟩
  obtain ⟨Γ', hΓ', hΓ0⟩ := hcov.exists_path_lifts γ' u₀ (by
    apply Subtype.ext
    simp [γ', h0])
  refine ⟨fun v => Γ' (Set.projIcc 0 1 zero_le_one (v / (2 * π))), ?_, ?_, ?_⟩
  · exact (Γ'.continuous.comp (continuous_projIcc.comp
      (continuous_id.div_const _))).continuousOn
  · simp only [zero_div, Set.projIcc_left]
    exact hΓ0
  · intro v hv
    have hmem : v / (2 * π) ∈ Set.Icc (0 : ℝ) 1 :=
      ⟨div_nonneg hv.1 hπ.le, (div_le_one hπ).2 hv.2⟩
    simp only [Set.projIcc_of_mem _ hmem]
    have h := congrArg Subtype.val (congrFun hΓ' ⟨v / (2 * π), hmem⟩)
    simp only [Function.comp_apply, γ', ContinuousMap.coe_mk] at h
    rw [h, mul_div_cancel₀ _ hπ.ne']

/-- A joint chart is invariant under the lattice `(2πℤ)²`. -/
theorem PreferredChart_periodic {S : Set E3} {B : E3 → E3} {s : E3 → ℝ} {X : ℝ × ℝ → E3}
    (hX : IsJointChart S B s X) (u : ℝ × ℝ) (a b : ℤ) :
    X (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) = X u := by
  refine (hX.fibers _ _).2 ⟨⟨a, ?_⟩, ⟨b, ?_⟩⟩ <;> simp

/-- Solving an integral unimodular system modulo `2π`. -/
theorem PreferredUnimod_solve {a b' c d : ℤ} (hdet : a * d - b' * c = 1 ∨ a * d - b' * c = -1)
    {x y : ℝ} {m n : ℤ} (h1 : (a : ℝ) * x + (b' : ℝ) * y = m * (2 * π))
    (h2 : (c : ℝ) * x + (d : ℝ) * y = n * (2 * π)) :
    (∃ k : ℤ, x = k * (2 * π)) ∧ ∃ k : ℤ, y = k * (2 * π) := by
  rcases hdet with h | h
  · have h' : (a : ℝ) * d - b' * c = 1 := by exact_mod_cast h
    refine ⟨⟨d * m - b' * n, ?_⟩, ⟨a * n - c * m, ?_⟩⟩ <;> push_cast
    · linear_combination (d : ℝ) * h1 - (b' : ℝ) * h2 - x * h'
    · linear_combination (-(c : ℝ)) * h1 + (a : ℝ) * h2 - y * h'
  · have h' : (a : ℝ) * d - b' * c = -1 := by exact_mod_cast h
    refine ⟨⟨-(d * m - b' * n), ?_⟩, ⟨-(a * n - c * m), ?_⟩⟩ <;> push_cast
    · linear_combination (-(d : ℝ)) * h1 + (b' : ℝ) * h2 + x * h'
    · linear_combination (c : ℝ) * h1 - (a : ℝ) * h2 + y * h'

/-- Boozer rows in a combined direction. -/
theorem PreferredBoozer_combine {B : E3 → E3} {s : E3 → ℝ} {X : ℝ × ℝ → E3} {b₁ c₁ b₂ c₂ : ℝ}
    (h1 : HasBoozerCoefficients B s X (1, 0) b₁ c₁) (h2 : HasBoozerCoefficients B s X (0, 1) b₂ c₂)
    (α β : ℝ) (u : ℝ × ℝ) :
    inner ℝ (B (X u)) (fderiv ℝ X u (α, β)) = α * b₁ + β * b₂ ∧
      inner ℝ (gradient s (X u)) (cross (B (X u)) (fderiv ℝ X u (α, β))) /
        ‖gradient s (X u)‖ ^ 2 = α * c₁ + β * c₂ := by
  have e : ((α, β) : ℝ × ℝ) = α • ((1, 0) : ℝ × ℝ) + β • ((0, 1) : ℝ × ℝ) := by
    ext <;> simp
  obtain ⟨h1b, h1c⟩ := h1 u
  obtain ⟨h2b, h2c⟩ := h2 u
  rw [e, map_add, map_smul, map_smul]
  refine ⟨?_, ?_⟩
  · rw [inner_add_right, real_inner_smul_right, real_inner_smul_right, h1b, h2b]
  · rw [cross_add_right', cross_smul_right', cross_smul_right', inner_add_right,
      real_inner_smul_right, real_inner_smul_right, add_div, mul_div_assoc, mul_div_assoc, h1c,
      h2c]

/-- An integral unimodular change of angles keeps a primitive representation. -/
theorem PreferredChart_remark {S : Set E3} {B : E3 → E3} {s : E3 → ℝ} {X : ℝ × ℝ → E3}
    {M N : ℤ} {b : ℝ → ℝ} (h : IsPrimitiveRepresentation S B s X M N b) (a b' c d : ℤ)
    (hdet : a * d - b' * c = 1 ∨ a * d - b' * c = -1) :
    IsPrimitiveRepresentation S B s
      (fun u => X ((a : ℝ) * u.1 + (b' : ℝ) * u.2, (c : ℝ) * u.1 + (d : ℝ) * u.2))
      (M * a - N * c) (N * d - M * b') b := by
  obtain ⟨hX, hcop, hper, hnc, hval⟩ := h
  set L : ℝ × ℝ →L[ℝ] ℝ × ℝ :=
    ((a : ℝ) • ContinuousLinearMap.fst ℝ ℝ ℝ + (b' : ℝ) • ContinuousLinearMap.snd ℝ ℝ ℝ).prod
      ((c : ℝ) • ContinuousLinearMap.fst ℝ ℝ ℝ + (d : ℝ) • ContinuousLinearMap.snd ℝ ℝ ℝ) with hL
  have hLu : ∀ u : ℝ × ℝ,
      L u = ((a : ℝ) * u.1 + (b' : ℝ) * u.2, (c : ℝ) * u.1 + (d : ℝ) * u.2) := by
    intro u; simp [hL]
  have hfun : (fun u : ℝ × ℝ => X ((a : ℝ) * u.1 + (b' : ℝ) * u.2, (c : ℝ) * u.1 + (d : ℝ) * u.2))
      = X ∘ L := by
    funext u; simp [hLu]
  have hε : ((a * d - b' * c) * (a * d - b' * c) : ℤ) = 1 := by
    rcases hdet with h | h <;> rw [h] <;> norm_num
  have hε' : ((a : ℝ) * d - b' * c) * ((a : ℝ) * d - b' * c) = 1 := by exact_mod_cast hε
  set ε : ℝ := (a : ℝ) * d - b' * c with hεdef
  have hsurj : Function.Surjective L := by
    intro v
    refine ⟨ε • ((d : ℝ) * v.1 - (b' : ℝ) * v.2, (a : ℝ) * v.2 - (c : ℝ) * v.1), ?_⟩
    rw [hLu]
    ext <;> simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    · linear_combination v.1 * hε'
    · linear_combination v.2 * hε'
  have hinj : Function.Injective L := by
    intro u u' huu
    have h0 : L (u - u') = 0 := by rw [map_sub, huu, sub_self]
    rw [hLu] at h0
    have h1 : (a : ℝ) * (u - u').1 + (b' : ℝ) * (u - u').2 = 0 := congrArg Prod.fst h0
    have h2 : (c : ℝ) * (u - u').1 + (d : ℝ) * (u - u').2 = 0 := congrArg Prod.snd h0
    have e1 : (u - u').1 = 0 := by
      linear_combination ε * (d : ℝ) * h1 - ε * (b' : ℝ) * h2 - (u - u').1 * hε'
    have e2 : (u - u').2 = 0 := by
      linear_combination -(ε * (c : ℝ)) * h1 + ε * (a : ℝ) * h2 - (u - u').2 * hε'
    exact sub_eq_zero.1 (Prod.ext e1 e2)
  have hXd : Differentiable ℝ X := hX.contDiff.differentiable one_ne_zero
  have hD : ∀ u w : ℝ × ℝ, fderiv ℝ (X ∘ L) u w = fderiv ℝ X (L u) (L w) := by
    intro u w
    rw [fderiv_comp u (hXd (L u)) L.differentiableAt, L.fderiv]
    rfl
  have hMN : IsCoprime M N := by
    rw [Int.isCoprime_iff_gcd_eq_one, Int.gcd_eq_natAbs]; exact hcop
  have key : IsCoprime (M * a - N * c) (N * d - M * b') := by
    obtain ⟨x, y, hxy⟩ := hMN
    rcases hdet with h | h
    · exact ⟨x * d + y * b', x * c + y * a, by linear_combination (a * d - b' * c) * hxy + h⟩
    · exact ⟨-(x * d + y * b'), -(x * c + y * a),
        by linear_combination -(a * d - b' * c) * hxy - h⟩
  rw [Int.isCoprime_iff_gcd_eq_one, Int.gcd_eq_natAbs] at key
  obtain ⟨bθ, bφ, cθ, cφ, hθ, hφ⟩ := hX.coefficients
  rw [hfun]
  refine ⟨⟨hX.contDiff.comp L.contDiff, ?_, ?_, ?_, ?_⟩, key, hper, hnc, ?_⟩
  · rw [Set.range_comp, Set.range_eq_univ.mpr hsurj, Set.image_univ, hX.range_eq]
  · intro u v
    rw [Function.comp_apply, Function.comp_apply, hX.fibers, hLu, hLu]
    simp only [SameAngle]
    constructor
    · rintro ⟨⟨m, hm⟩, ⟨n, hn⟩⟩
      exact PreferredUnimod_solve hdet (x := u.1 - v.1) (y := u.2 - v.2) (m := m) (n := n)
        (by linear_combination hm) (by linear_combination hn)
    · rintro ⟨⟨m, hm⟩, ⟨n, hn⟩⟩
      exact ⟨⟨a * m + b' * n, by push_cast; linear_combination (a : ℝ) * hm + (b' : ℝ) * hn⟩,
        ⟨c * m + d * n, by push_cast; linear_combination (c : ℝ) * hm + (d : ℝ) * hn⟩⟩
  · intro u
    have : fderiv ℝ (X ∘ L) u = (fderiv ℝ X (L u)).comp L := by
      ext w <;> simp [hD]
    rw [this, ContinuousLinearMap.coe_comp]
    exact (hX.immersion (L u)).comp hinj
  · refine ⟨(a : ℝ) * bθ + (c : ℝ) * bφ, (b' : ℝ) * bθ + (d : ℝ) * bφ,
      (a : ℝ) * cθ + (c : ℝ) * cφ, (b' : ℝ) * cθ + (d : ℝ) * cφ, fun u => ?_, fun u => ?_⟩
    · have hL1 : L (1, 0) = ((a : ℝ), (c : ℝ)) := by rw [hLu]; simp
      dsimp only
      rw [hD, hL1, Function.comp_apply]
      exact PreferredBoozer_combine hθ hφ a c (L u)
    · have hL2 : L (0, 1) = ((b' : ℝ), (d : ℝ)) := by rw [hLu]; simp
      dsimp only
      rw [hD, hL2, Function.comp_apply]
      exact PreferredBoozer_combine hθ hφ b' d (L u)
  · intro u
    rw [Function.comp_apply, hval (L u), hLu]
    congr 1
    push_cast
    ring

/-! ### Rotations and the two projections -/

theorem PreferredRot_coord (e : E3) (v : ℝ) (y : E3) (i : Fin 3) :
    rotateVector e v y i =
      cos v * y i + sin v * cross e y i + (1 - cos v) * inner ℝ y e * e i := by
  simp only [rotateVector, PiLp.add_apply, PiLp.smul_apply, smul_eq_mul]

theorem PreferredUnit_coords {e : E3} (he : ‖e‖ = 1) : e 0 ^ 2 + e 1 ^ 2 + e 2 ^ 2 = 1 := by
  rw [← norm_sq_eq_coords, he, one_pow]

theorem PreferredRot_norm {e : E3} (he : ‖e‖ = 1) (v : ℝ) (y : E3) :
    ‖rotateVector e v y‖ = ‖y‖ := by
  have he' := PreferredUnit_coords he
  have hcs := sin_sq_add_cos_sq v
  have h2 : ‖rotateVector e v y‖ ^ 2 = ‖y‖ ^ 2 := by
    rw [norm_sq_eq_coords, norm_sq_eq_coords]
    simp only [PreferredRot_coord, cross_coord0, cross_coord1, cross_coord2, inner_eq_coords]
    linear_combination
      ((y 0 ^ 2 + y 1 ^ 2 + y 2 ^ 2) - (y 0 * e 0 + y 1 * e 1 + y 2 * e 2) ^ 2) * hcs +
      (sin v ^ 2 * (y 0 ^ 2 + y 1 ^ 2 + y 2 ^ 2) +
        (1 - cos v) ^ 2 * (y 0 * e 0 + y 1 * e 1 + y 2 * e 2) ^ 2) * he'
  exact (pow_left_inj₀ (norm_nonneg _) (norm_nonneg _) two_ne_zero).1 h2

theorem PreferredRot_inner {e : E3} (he : ‖e‖ = 1) (v : ℝ) (y : E3) :
    inner ℝ (rotateVector e v y) e = inner ℝ y e := by
  have he' := PreferredUnit_coords he
  simp only [inner_eq_coords, PreferredRot_coord, cross_coord0, cross_coord1, cross_coord2]
  linear_combination (1 - cos v) * (y 0 * e 0 + y 1 * e 1 + y 2 * e 2) * he'

theorem PreferredRot_sub {e : E3} (he : ‖e‖ = 1) (v : ℝ) (y : E3) :
    rotateVector e v (y - inner ℝ y e • e) = rotateVector e v y - inner ℝ y e • e := by
  have he' := PreferredUnit_coords he
  apply eq_of_coords <;>
    simp only [PreferredRot_coord, PiLp.sub_apply, PiLp.smul_apply, smul_eq_mul, cross_coord0,
      cross_coord1, cross_coord2, inner_eq_coords]
  · linear_combination (-(y 0 * e 0 + y 1 * e 1 + y 2 * e 2) * (1 - cos v) * e 0) * he'
  · linear_combination (-(y 0 * e 0 + y 1 * e 1 + y 2 * e 2) * (1 - cos v) * e 1) * he'
  · linear_combination (-(y 0 * e 0 + y 1 * e 1 + y 2 * e 2) * (1 - cos v) * e 2) * he'

theorem PreferredRot_core {o e : E3} (he : ‖e‖ = 1) (r v : ℝ) (x : E3) :
    coreProjection o e r (rotatePoint o e v x) = coreProjection o e r x := by
  simp only [coreProjection, rotatePoint, add_sub_cancel_left]
  rw [PreferredRot_inner he, ← PreferredRot_sub he, PreferredRot_norm he]

theorem PreferredRot_azimuth {o e d : E3} (he : ‖e‖ = 1) (hd : inner ℝ d e = 0) (v : ℝ) (x : E3) :
    azimuthProjection o e d (rotatePoint o e v x) =
      (cos v * (azimuthProjection o e d x).1 - sin v * (azimuthProjection o e d x).2,
        sin v * (azimuthProjection o e d x).1 + cos v * (azimuthProjection o e d x).2) := by
  have he' := PreferredUnit_coords he
  rw [inner_eq_coords] at hd
  simp only [azimuthProjection, rotatePoint, add_sub_cancel_left]
  set y := x - o
  refine Prod.ext ?_ ?_ <;>
    simp only [inner_eq_coords, PreferredRot_coord, cross_coord0, cross_coord1, cross_coord2]
  · linear_combination (1 - cos v) * (y 0 * e 0 + y 1 * e 1 + y 2 * e 2) * hd
  · linear_combination sin v * (y 0 * d 0 + y 1 * d 1 + y 2 * d 2) * he' -
      sin v * (y 0 * e 0 + y 1 * e 1 + y 2 * e 2) * hd

theorem PreferredRot_continuous (o e x : E3) : Continuous fun v : ℝ => rotatePoint o e v x := by
  unfold rotatePoint rotateVector
  fun_prop

theorem PreferredRot_two_pi (o e x : E3) : rotatePoint o e (2 * π) x = x := by
  simp [rotatePoint, rotateVector]

theorem PreferredCore_continuous (o e : E3) (r : ℝ) : Continuous (coreProjection o e r) := by
  unfold coreProjection
  fun_prop

theorem PreferredAzimuth_continuous (o e d : E3) : Continuous (azimuthProjection o e d) := by
  unfold azimuthProjection
  fun_prop

theorem PreferredCore_ne_zero {Γ : Set E3} {o e : E3} {r : ℝ} (hΓ : IsAxisCircle Γ o e r)
    {x : E3} (hx : x ∉ Γ) : coreProjection o e r x ≠ 0 := by
  intro h
  apply hx
  rw [hΓ.2.2]
  simp only [coreProjection, Prod.mk_eq_zero] at h
  obtain ⟨h1, h2⟩ := h
  rw [h2, zero_smul, sub_zero, sub_eq_zero] at h1
  exact ⟨h2, h1⟩

theorem PreferredCircle_neg {Γ : Set E3} {o e : E3} {r : ℝ} (h : IsAxisCircle Γ o e r) :
    IsAxisCircle Γ o (-e) r := by
  simpa only [IsAxisCircle, norm_neg, inner_neg_right, neg_eq_zero] using h

theorem PreferredRotation_neg {U Γ : Set E3} {B : E3 → E3} {s : E3 → ℝ} {I : Set ℝ} {o e : E3}
    (h : IsRotationSymmetry U Γ B s I o e) : IsRotationSymmetry U Γ B s I o (-e) := by
  have hV : ∀ v, rotateVector (-e) v = rotateVector e (-v) := by
    intro v; funext y
    simp only [rotateVector, cos_neg, sin_neg, cross_neg_left', inner_neg_right, neg_smul,
      smul_neg, mul_neg, neg_neg]
  have hP : ∀ v, rotatePoint o (-e) v = rotatePoint o e (-v) := by
    intro v; funext x
    simp only [rotatePoint, hV]
  intro v
  obtain ⟨h1, h2, h3⟩ := h (-v)
  exact ⟨by rw [hP]; exact h1, fun x hx => by rw [hP, hV]; exact h2 x hx,
    fun t ht => by rw [hP]; exact h3 t ht⟩

/-- On the circle the field is a nonzero multiple of the tangent `e × d`. -/
theorem PreferredAxis_field {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {o e : E3}
    {r : ℝ} (hF : IsAngularFilling U Γ B p s I) (hΓ : IsAxisCircle Γ o e r) {d : E3}
    (hd : ‖d‖ = 1) (hde : inner ℝ d e = 0) : inner ℝ (B (o + r • d)) (cross e d) ≠ 0 := by
  obtain ⟨hΓU, γ, L, hγ, hrange, hder⟩ := hF.axis
  obtain ⟨he, hr, hΓeq⟩ := hΓ
  have hon : ∀ x ∈ Γ, inner ℝ (x - o) e = 0 ∧ ‖x - o‖ = r := by
    intro x hx; rw [hΓeq] at hx; exact hx
  have hx0 : o + r • d ∈ Γ := by
    rw [hΓeq]
    refine ⟨?_, ?_⟩
    · rw [add_sub_cancel_left, real_inner_smul_left, hde, mul_zero]
    · rw [add_sub_cancel_left, norm_smul, hd, mul_one, Real.norm_eq_abs, abs_of_pos hr]
  have hγΓ : ∀ t, γ t ∈ Γ := fun t => hrange ▸ Set.mem_range_self t
  obtain ⟨t₀, ht₀⟩ : o + r • d ∈ Set.range γ := hrange ▸ hx0
  have hγd : HasDerivAt γ (deriv γ t₀) t₀ :=
    ((hγ.contDiff.differentiable one_ne_zero) t₀).hasDerivAt
  have h1 : inner ℝ (deriv γ t₀) e = 0 := by
    have hd1 := (hγd.sub_const o).inner ℝ (hasDerivAt_const t₀ e)
    have hz : (fun t => inner ℝ (γ t - o) e) = fun _ => (0 : ℝ) :=
      funext fun t => (hon _ (hγΓ t)).1
    rw [hz] at hd1
    have := hd1.unique (hasDerivAt_const t₀ (0 : ℝ))
    simpa using this
  have h2 : inner ℝ (γ t₀ - o) (deriv γ t₀) = 0 := by
    have hd2 := (hγd.sub_const o).inner ℝ (hγd.sub_const o)
    have hz : (fun t => inner ℝ (γ t - o) (γ t - o)) = fun _ => r ^ 2 :=
      funext fun t => by rw [real_inner_self_eq_norm_sq, (hon _ (hγΓ t)).2]
    rw [hz] at hd2
    have := hd2.unique (hasDerivAt_const t₀ (r ^ 2))
    rw [real_inner_comm (deriv γ t₀)] at this
    linarith [real_inner_comm (γ t₀ - o) (deriv γ t₀)]
  rw [ht₀, add_sub_cancel_left, real_inner_smul_left] at h2
  have h2' : inner ℝ (deriv γ t₀) d = 0 := by
    rw [real_inner_comm]
    exact (mul_eq_zero.1 h2).resolve_left hr.ne'
  have hB : B (o + r • d) = deriv γ t₀ := by rw [hder t₀, ht₀]
  intro hzero
  have hframe := eq_frame_sum he hd (by rw [real_inner_comm]; exact hde) (B (o + r • d))
  rw [hzero, hB, h1, h2', zero_smul, zero_smul, zero_smul, add_zero, add_zero] at hframe
  exact hF.equilibrium.nonzero _ (hΓU hx0) (hB.trans hframe)

/-- A unit vector normal to `e`, taken from the circle. -/
theorem PreferredAxis_direction {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {o e : E3}
    {r : ℝ} (hF : IsAngularFilling U Γ B p s I) (hΓ : IsAxisCircle Γ o e r) :
    ∃ d : E3, ‖d‖ = 1 ∧ inner ℝ d e = 0 := by
  obtain ⟨-, γ, L, -, hrange, -⟩ := hF.axis
  have hx : γ 0 ∈ Γ := hrange ▸ Set.mem_range_self 0
  rw [hΓ.2.2] at hx
  obtain ⟨hx1, hx2⟩ := hx
  have hr := hΓ.2.1
  refine ⟨r⁻¹ • (γ 0 - o), ?_, ?_⟩
  · rw [norm_smul, hx2, norm_inv, Real.norm_eq_abs, abs_of_pos hr, inv_mul_cancel₀ hr.ne']
  · rw [real_inner_smul_left, hx1, mul_zero]

/-! ### The meridian half-plane -/

/-- On the half-plane through `o + r d` spanned by `d` and `e`, the core projection is the
planar coordinate. -/
theorem PreferredMeridian_core {o e d : E3} (he : ‖e‖ = 1) (hd : ‖d‖ = 1)
    (hde : inner ℝ d e = 0) {r : ℝ} {w : ℝ × ℝ} (hw : 0 < r + w.1) :
    coreProjection o e r (o + (r + w.1) • d + w.2 • e) = w := by
  have hee : inner ℝ e e = (1 : ℝ) := by rw [real_inner_self_eq_norm_sq, he, one_pow]
  have hy : o + (r + w.1) • d + w.2 • e - o = (r + w.1) • d + w.2 • e := by abel
  have hin : inner ℝ ((r + w.1) • d + w.2 • e) e = w.2 := by
    rw [inner_add_left, real_inner_smul_left, real_inner_smul_left, hde, hee]; ring
  have hn : ‖(r + w.1) • d + w.2 • e - w.2 • e‖ = r + w.1 := by
    rw [add_sub_cancel_right, norm_smul, hd, Real.norm_eq_abs, abs_of_pos hw, mul_one]
  simp only [coreProjection, hy, hin, hn]
  ext <;> simp

/-- Every rotation orbit off the line meets the open meridian half-plane through `d`. -/
theorem PreferredRot_toHalfPlane {o e d : E3} (he : ‖e‖ = 1) (hde : inner ℝ d e = 0) {x : E3}
    (hx : azimuthProjection o e d x ≠ 0) :
    ∃ v : ℝ, 0 < (azimuthProjection o e d (rotatePoint o e v x)).1 ∧
      (azimuthProjection o e d (rotatePoint o e v x)).2 = 0 := by
  have key : ∀ a b : ℝ, (a, b) ≠ 0 →
      ∃ v : ℝ, 0 < cos v * a - sin v * b ∧ sin v * a + cos v * b = 0 := by
    intro a b hab
    set z : ℂ := ⟨a, b⟩ with hz'
    have hz : z ≠ 0 := by
      intro h
      apply hab
      have h1 : a = 0 := by simpa [z] using congrArg Complex.re h
      have h2 : b = 0 := by simpa [z] using congrArg Complex.im h
      exact Prod.ext h1 h2
    have hρ : 0 < ‖z‖ := norm_pos_iff.2 hz
    have ha : a = ‖z‖ * cos (Complex.arg z) := (Complex.norm_mul_cos_arg z).symm
    have hb : b = ‖z‖ * sin (Complex.arg z) := (Complex.norm_mul_sin_arg z).symm
    refine ⟨-Complex.arg z, ?_, ?_⟩
    · have e1 : cos (-Complex.arg z) * a - sin (-Complex.arg z) * b = ‖z‖ := by
        rw [cos_neg, sin_neg, ha, hb]
        linear_combination ‖z‖ * sin_sq_add_cos_sq (Complex.arg z)
      rw [e1]; exact hρ
    · rw [cos_neg, sin_neg, ha, hb]; ring
  obtain ⟨v, h1, h2⟩ := key (azimuthProjection o e d x).1 (azimuthProjection o e d x).2
    (by rwa [Prod.mk.eta])
  exact ⟨v, by rw [PreferredRot_azimuth he hde]; exact h1,
    by rw [PreferredRot_azimuth he hde]; exact h2⟩

/-- The leaf carries a meridian: the planar lemma applied to the label on the meridian
half-plane. The half-plane meets the circle only at `o + r d`, misses the rotation line on
`inside`, and the label is regular there because its gradient is normal to the rotation. -/
theorem PreferredLeaf_meridian : ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsAngularFilling U Γ B p s I →
      ∀ (o e : E3) (r : ℝ), IsAxisCircle Γ o e r → IsRotationSymmetry U Γ B s I o e →
        ∀ t ∈ I, ∃ h : ℝ → E3, Continuous h ∧ (∀ v, h v ∈ leaf (U \ Γ) s t) ∧
          h (2 * π) = h 0 ∧ (HasWinding (fun v => coreProjection o e r (h v)) 1 ∨
            HasWinding (fun v => coreProjection o e r (h v)) (-1)) := by
  intro U Γ B p s I hF o e r hΓ hR t ht
  obtain ⟨d, hd, hde⟩ := PreferredAxis_direction hF hΓ
  have he : ‖e‖ = 1 := hΓ.1
  have hr : 0 < r := hΓ.2.1
  have hee : inner ℝ e e = (1 : ℝ) := by rw [real_inner_self_eq_norm_sq, he, one_pow]
  have hdd : inner ℝ d d = (1 : ℝ) := by rw [real_inner_self_eq_norm_sq, hd, one_pow]
  have hed : inner ℝ e d = 0 := by rw [real_inner_comm]; exact hde
  have hdc : inner ℝ d (cross e d) = 0 := by rw [real_inner_comm]; exact inner_cross_self_right e d
  have hec : inner ℝ e (cross e d) = 0 := by rw [real_inner_comm]; exact inner_cross_self_left e d
  set V := U \ Γ with hV
  have hVo : IsOpen V := hF.label.isOpen
  have hsI : ∀ x ∈ V, s x ∈ I := fun x hx => by rw [← hF.label.image_eq]; exact ⟨x, hx, rfl⟩
  -- the half-plane
  set L : ℝ × ℝ →L[ℝ] E3 :=
    (ContinuousLinearMap.fst ℝ ℝ ℝ).smulRight d + (ContinuousLinearMap.snd ℝ ℝ ℝ).smulRight e
    with hL
  set φ : ℝ × ℝ → E3 := fun w => o + (r + w.1) • d + w.2 • e with hφ
  have hLw : ∀ w : ℝ × ℝ, L w = w.1 • d + w.2 • e := fun w => by simp [hL]
  have hφL : ∀ w, φ w = (o + r • d) + L w := by
    intro w
    simp only [hφ, hLw, add_smul]
    abel
  have hφc : Continuous φ := by
    have : φ = fun w => (o + r • d) + L w := funext hφL
    rw [this]; fun_prop
  have hφd : ContDiff ℝ 1 φ := by
    have : φ = fun w => (o + r • d) + L w := funext hφL
    rw [this]; exact contDiff_const.add L.contDiff
  have hcore : ∀ w : ℝ × ℝ, 0 < r + w.1 → coreProjection o e r (φ w) = w :=
    fun w hw => PreferredMeridian_core he hd hde hw
  have hφin : ∀ w : ℝ × ℝ,
      inner ℝ (φ w - o) (cross e d) = 0 ∧ inner ℝ (φ w - o) d = r + w.1 := by
    intro w
    have hy : φ w - o = (r + w.1) • d + w.2 • e := by simp only [hφ]; abel
    rw [hy]
    simp only [inner_add_left, real_inner_smul_left, hdc, hec, hdd, hed]
    constructor <;> ring
  have hφ0 : φ 0 ∈ Γ := by
    have h0 : φ 0 - o = r • d := by simp only [hφ]; simp
    rw [hΓ.2.2]
    refine ⟨?_, ?_⟩
    · rw [h0, real_inner_smul_left, hde, mul_zero]
    · rw [h0, norm_smul, hd, mul_one, Real.norm_eq_abs, abs_of_pos hr]
  have hΓcore : ∀ x ∈ Γ, coreProjection o e r x = 0 := by
    intro x hx
    rw [hΓ.2.2] at hx
    obtain ⟨h1, h2⟩ := hx
    simp only [coreProjection, h1, zero_smul, sub_zero, h2, sub_self, Prod.mk_zero_zero]
  have hφΓ : ∀ w : ℝ × ℝ, 0 < r + w.1 → φ w ∈ Γ → w = 0 := fun w hw hwΓ => by
    rw [← hcore w hw, hΓcore _ hwΓ]
  have hoff : ∀ x ∈ V, inner ℝ (x - o) d = 0 → inner ℝ (x - o) (cross e d) = 0 → False := by
    intro x hx h1 h2
    exact PreferredLeaf_offAxis U Γ B p s I hF o e r hΓ hR (s x) (hsI x hx) d hd hde x ⟨hx, rfl⟩
      (by simp only [azimuthProjection, h1, h2, Prod.mk_zero_zero])
  have hdecomp : ∀ x : E3, inner ℝ (x - o) (cross e d) = 0 →
      φ (inner ℝ (x - o) d - r, inner ℝ (x - o) e) = x := by
    intro x hx
    have hf := eq_frame_sum he hd hed (x - o)
    rw [hx, zero_smul, add_zero] at hf
    have h3 : x - o = inner ℝ (x - o) d • d + inner ℝ (x - o) e • e := hf.trans (add_comm _ _)
    have h2 : r + (inner ℝ (x - o) d - r) = inner ℝ (x - o) d := by ring
    simp only [hφ, h2]
    rw [add_assoc, ← h3]
    abel
  -- the planar data
  set Ω : Set (ℝ × ℝ) := {w | 0 < r + w.1 ∧ φ w ∈ V} with hΩ
  set σ : ℝ × ℝ → ℝ := fun w => s (φ w) with hσ
  have hpo : IsOpen {w : ℝ × ℝ | 0 < r + w.1} :=
    isOpen_lt continuous_const (continuous_const.add continuous_fst)
  have hΩo : IsOpen Ω := hpo.inter (hVo.preimage hφc)
  have h0Ω : (0 : ℝ × ℝ) ∉ Ω := fun h => h.2.2 hφ0
  have hσd : ContDiffOn ℝ 1 σ Ω :=
    (hF.label.smooth.of_le (by simp)).comp hφd.contDiffOn (fun w hw => hw.2)
  have hreg : ∀ w ∈ Ω, σ w = t → fderiv ℝ σ w ≠ 0 := by
    intro w hw _ hzero
    have hxV : φ w ∈ V := hw.2
    have hsd : DifferentiableAt ℝ s (φ w) :=
      (hF.label.smooth.contDiffAt (hVo.mem_nhds hxV)).differentiableAt (by simp)
    have hφD : HasFDerivAt φ L w := by
      have : φ = fun w => (o + r • d) + L w := funext hφL
      rw [this]; exact L.hasFDerivAt.const_add _
    have hσD : HasFDerivAt σ ((fderiv ℝ s (φ w)).comp L) w := hsd.hasFDerivAt.comp w hφD
    rw [hσD.fderiv] at hzero
    have h1 : fderiv ℝ s (φ w) d = 0 := by
      have := congrArg (fun T : ℝ × ℝ →L[ℝ] ℝ => T (1, 0)) hzero
      simpa [hLw] using this
    have h2 : fderiv ℝ s (φ w) e = 0 := by
      have := congrArg (fun T : ℝ × ℝ →L[ℝ] ℝ => T (0, 1)) hzero
      simpa [hLw] using this
    -- the derivative along the rotation vanishes
    set x := φ w with hx
    have hrotD : HasDerivAt (fun v : ℝ => rotatePoint o e v x) (cross e (x - o)) 0 := by
      have h := ((((hasDerivAt_cos 0).smul_const (x - o)).add
        ((hasDerivAt_sin 0).smul_const (cross e (x - o)))).add
        ((((hasDerivAt_const (0 : ℝ) (1 : ℝ)).sub (hasDerivAt_cos 0)).mul_const
          (inner ℝ (x - o) e)).smul_const e)).const_add o
      convert h using 1 <;> simp [rotatePoint, rotateVector]
    have hconst : ∀ v, s (rotatePoint o e v x) = s x := by
      intro v
      have h := (hR v).2.2 (s x) (hsI x hxV)
      have hmem : rotatePoint o e v x ∈ leaf V s (s x) := by
        rw [← h]; exact ⟨x, ⟨hxV, rfl⟩, rfl⟩
      exact hmem.2
    have hg : HasDerivAt (fun v => s (rotatePoint o e v x)) (fderiv ℝ s x (cross e (x - o))) 0 :=
      hsd.hasFDerivAt.comp_hasDerivAt_of_eq 0 hrotD (by simp [rotatePoint, rotateVector])
    have hg0 : fderiv ℝ s x (cross e (x - o)) = 0 := by
      have heq : (fun v => s (rotatePoint o e v x)) = fun _ => s x := funext hconst
      rw [heq] at hg
      exact hg.unique (hasDerivAt_const 0 (s x))
    have hy : x - o = (r + w.1) • d + w.2 • e := by simp only [hx, hφ]; abel
    rw [hy, cross_add_right', cross_smul_right', cross_smul_right', cross_self_eq_zero, smul_zero,
      add_zero, map_smul, smul_eq_mul] at hg0
    have h3 : fderiv ℝ s x (cross e d) = 0 :=
      (mul_eq_zero.1 hg0).resolve_left hw.1.ne'
    have hG : ∀ y : E3, inner ℝ (gradient s x) y = fderiv ℝ s x y := by
      intro y; rw [gradient, InnerProductSpace.toDual_symm_apply]
    have hframe := eq_frame_sum he hd hed (gradient s x)
    rw [hG, hG, hG, h1, h2, h3, zero_smul, zero_smul, zero_smul, add_zero, add_zero] at hframe
    exact hF.label.regular x hxV hframe
  -- compactness from `inside`, cut by the closed half-plane
  set P : Set E3 := {x | inner ℝ (x - o) (cross e d) = 0 ∧ 0 ≤ inner ℝ (x - o) d} with hP
  have hc1 : Continuous fun x : E3 => inner ℝ (x - o) (cross e d) :=
    (continuous_id.sub continuous_const).inner continuous_const
  have hc2 : Continuous fun x : E3 => inner ℝ (x - o) d :=
    (continuous_id.sub continuous_const).inner continuous_const
  have hPc : IsClosed P := (isClosed_eq hc1 continuous_const).inter (isClosed_le continuous_const hc2)
  have hReq : coreProjection o e r '' (inside U Γ s t ∩ P) = insert 0 {w | w ∈ Ω ∧ σ w ≤ t} := by
    ext w
    constructor
    · rintro ⟨x, ⟨hxin, hx1, hx2⟩, rfl⟩
      rcases hxin with hxΓ | ⟨hxV, hxt⟩
      · exact Or.inl (hΓcore x hxΓ)
      · have hpos : 0 < r + (inner ℝ (x - o) d - r) := by
          have hne : inner ℝ (x - o) d ≠ 0 := fun h0 => hoff x hxV h0 hx1
          have := lt_of_le_of_ne hx2 (Ne.symm hne)
          linarith
        have hxφ := hdecomp x hx1
        refine Or.inr ?_
        rw [← hxφ, hcore _ hpos]
        refine ⟨⟨hpos, ?_⟩, ?_⟩
        · rw [hxφ]; exact hxV
        · show s (φ _) ≤ t
          rw [hxφ]; exact hxt
    · rintro (rfl | ⟨⟨hpos, hwV⟩, hwt⟩)
      · refine ⟨φ 0, ⟨Or.inl hφ0, (hφin 0).1, ?_⟩, hΓcore _ hφ0⟩
        rw [(hφin 0).2]; simpa using hr.le
      · refine ⟨φ w, ⟨Or.inr ⟨hwV, hwt⟩, (hφin w).1, ?_⟩, hcore w hpos⟩
        rw [(hφin w).2]; exact hpos.le
  have hcpt : IsCompact (insert 0 {w | w ∈ Ω ∧ σ w ≤ t}) := by
    rw [← hReq]
    exact ((hF.enclosed t ht).1.inter_right hPc).image (PreferredCore_continuous o e r)
  have hnhds : insert 0 {w | w ∈ Ω ∧ σ w ≤ t} ∈ nhds (0 : ℝ × ℝ) := by
    have hopen : IsOpen {w : ℝ × ℝ | 0 < r + w.1 ∧ φ w ∈ interior (inside U Γ s t)} :=
      hpo.inter (isOpen_interior.preimage hφc)
    have h0mem : (0 : ℝ × ℝ) ∈ {w : ℝ × ℝ | 0 < r + w.1 ∧ φ w ∈ interior (inside U Γ s t)} :=
      ⟨by simpa using hr, (hF.enclosed t ht).2 hφ0⟩
    refine Filter.mem_of_superset (hopen.mem_nhds h0mem) ?_
    rintro w ⟨hpos, hwin⟩
    rcases interior_subset hwin with hwΓ | ⟨hwV, hwt⟩
    · exact Or.inl (hφΓ w hpos hwΓ)
    · exact Or.inr ⟨⟨hpos, hwV⟩, hwt⟩
  -- the level curve is the core projection of the leaf, hence connected
  have hLeq : coreProjection o e r '' leaf V s t = {w | w ∈ Ω ∧ σ w = t} := by
    ext w
    constructor
    · rintro ⟨x, hxS, rfl⟩
      have hxaz := PreferredLeaf_offAxis U Γ B p s I hF o e r hΓ hR t ht d hd hde x hxS
      obtain ⟨v, hv1, hv2⟩ := PreferredRot_toHalfPlane he hde hxaz
      set y := rotatePoint o e v x with hy
      have hyS : y ∈ leaf V s t := by
        have h := (hR v).2.2 t ht
        rw [← h]; exact ⟨x, hxS, rfl⟩
      have hy2 : inner ℝ (y - o) (cross e d) = 0 := hv2
      have hy1 : 0 < inner ℝ (y - o) d := hv1
      have hyφ := hdecomp y hy2
      have hpos : 0 < r + (inner ℝ (y - o) d - r) := by linarith
      rw [← PreferredRot_core he r v x, ← hy, ← hyφ,
        hcore (inner ℝ (y - o) d - r, inner ℝ (y - o) e) hpos]
      refine ⟨⟨hpos, ?_⟩, ?_⟩
      · rw [hyφ]; exact hyS.1
      · show s (φ _) = t
        rw [hyφ]; exact hyS.2
    · rintro ⟨⟨hpos, hwV⟩, hwt⟩
      exact ⟨φ w, ⟨hwV, hwt⟩, hcore w hpos⟩
  have hconn : IsConnected {w | w ∈ Ω ∧ σ w = t} := by
    rw [← hLeq]
    exact (hF.label.connected t ht).image _ (PreferredCore_continuous o e r).continuousOn
  obtain ⟨h, hhc, hh2π, hhΩ, hwind⟩ :=
    PreferredPlane_meridian hΩo h0Ω hσd hreg hconn hcpt hnhds
  have hback : (fun v => coreProjection o e r (φ (h v))) = h :=
    funext fun v => hcore (h v) (hhΩ v).1.1
  refine ⟨fun v => φ (h v), hφc.comp hhc, fun v => ⟨(hhΩ v).1.2, (hhΩ v).2⟩,
    by simp only [hh2π], ?_⟩
  beta_reduce
  rw [hback]
  exact hwind

/-! ### Integer algebra -/

theorem PreferredInt_perp {p q a b : ℤ} (hpq : IsCoprime p q) (h : p * a + q * b = 0) :
    ∃ j : ℤ, a = -(j * q) ∧ b = j * p := by
  obtain ⟨x, y, hxy⟩ := hpq
  refine ⟨x * b - y * a, ?_, ?_⟩
  · linear_combination x * h - a * hxy
  · linear_combination y * h - b * hxy

theorem PreferredInt_unit {j a b : ℤ} (h : IsCoprime (j * a) (j * b)) : j = 1 ∨ j = -1 := by
  obtain ⟨x, y, hxy⟩ := h
  exact Int.isUnit_iff.mp (IsUnit.of_mul_eq_one (x * a + y * b) (by linear_combination hxy))

/-- The core windings are `±(M, -N)` and the winding matrix is unimodular. -/
theorem PreferredInt_main {M N p q k₁ k₂ n₁ n₂ : ℤ} (hMN : IsCoprime M N) (hk : IsCoprime k₁ k₂)
    (hB : M * p - N * q = 0) (hW : p * k₁ + q * k₂ = 0) (hZ : p * n₁ + q * n₂ = 1) :
    ((k₁ = M ∧ k₂ = -N) ∨ (k₁ = -M ∧ k₂ = N)) ∧
      (k₁ * n₂ - k₂ * n₁ = 1 ∨ k₁ * n₂ - k₂ * n₁ = -1) := by
  have hpq : IsCoprime p q := ⟨n₁, n₂, by linear_combination hZ⟩
  obtain ⟨j, hj1, hj2⟩ := PreferredInt_perp hpq hW
  obtain ⟨i, hi1, hi2⟩ := PreferredInt_perp hpq (show p * M + q * (-N) = 0 by linear_combination hB)
  have hN : N = -(i * p) := by linear_combination -hi2
  have hj : j = 1 ∨ j = -1 := by
    apply PreferredInt_unit (a := -q) (b := p)
    rw [hj1, hj2] at hk
    convert hk using 2; ring
  have hi : i = 1 ∨ i = -1 := by
    apply PreferredInt_unit (a := -q) (b := -p)
    rw [hi1, hN] at hMN
    convert hMN using 2 <;> ring
  refine ⟨?_, ?_⟩
  · rcases hj with rfl | rfl <;> rcases hi with rfl | rfl
    · exact Or.inl ⟨by linear_combination hj1 - hi1, by linear_combination hj2 + hN⟩
    · exact Or.inr ⟨by linear_combination hj1 + hi1, by linear_combination hj2 - hN⟩
    · exact Or.inr ⟨by linear_combination hj1 + hi1, by linear_combination hj2 - hN⟩
    · exact Or.inl ⟨by linear_combination hj1 - hi1, by linear_combination hj2 + hN⟩
  · rcases hj with rfl | rfl
    · right; linear_combination n₂ * hj1 - n₁ * hj2 - hZ
    · left; linear_combination n₂ * hj1 - n₁ * hj2 + hZ

/-! ### One representation -/

/-- The circle data for one leaf and one primitive representation. -/
theorem PreferredRep_main {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (hF : IsAngularFilling U Γ B p s I) {o e : E3} {r : ℝ} (hΓ : IsAxisCircle Γ o e r)
    (hR : IsRotationSymmetry U Γ B s I o e) {t : ℝ} (ht : t ∈ I) {X : ℝ × ℝ → E3} {M N : ℤ}
    {b : ℝ → ℝ} (hrep : IsPrimitiveRepresentation (leaf (U \ Γ) s t) B s X M N b) {d : E3}
    (hd : ‖d‖ = 1) (hde : inner ℝ d e = 0) :
    ∃ k₁ k₂ n₁ n₂ : ℤ,
      (∀ a c : ℤ, HasWinding (fun τ => coreProjection o e r (X ((a : ℝ) * τ, (c : ℝ) * τ)))
        (a * k₁ + c * k₂)) ∧
      (∀ a c : ℤ, HasWinding (fun τ => azimuthProjection o e d (X ((a : ℝ) * τ, (c : ℝ) * τ)))
        (a * n₁ + c * n₂)) ∧
      ((k₁ = M ∧ k₂ = -N) ∨ (k₁ = -M ∧ k₂ = N)) ∧
      (k₁ * n₂ - k₂ * n₁ = 1 ∨ k₁ * n₂ - k₂ * n₁ = -1) := by
  set S := leaf (U \ Γ) s t with hS
  obtain ⟨hX, hph⟩ := hrep
  have he : ‖e‖ = 1 := hΓ.1
  have hXc : Continuous X := hX.contDiff.continuous
  have hXS : ∀ u, X u ∈ S := fun u => hX.range_eq ▸ Set.mem_range_self u
  have hXU : ∀ u, X u ∈ U \ Γ := fun u => (hXS u).1
  -- the two planar maps on the chart
  set gW : ℝ × ℝ → ℝ × ℝ := fun u => coreProjection o e r (X u) with hgW
  set gZ : ℝ × ℝ → ℝ × ℝ := fun u => azimuthProjection o e d (X u) with hgZ
  have hgWc : Continuous gW := (PreferredCore_continuous o e r).comp hXc
  have hgZc : Continuous gZ := (PreferredAzimuth_continuous o e d).comp hXc
  have hgW0 : ∀ u, gW u ≠ 0 := fun u => PreferredCore_ne_zero hΓ (hXU u).2
  have hgZ0 : ∀ u, gZ u ≠ 0 := fun u =>
    PreferredLeaf_offAxis U Γ B p s I hF o e r hΓ hR t ht d hd hde (X u) (hXS u)
  have hgWp : ∀ (u : ℝ × ℝ) (a b : ℤ), gW (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) = gW u :=
    fun u a b => by simp only [hgW, PreferredChart_periodic hX]
  have hgZp : ∀ (u : ℝ × ℝ) (a b : ℤ), gZ (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) = gZ u :=
    fun u a b => by simp only [hgZ, PreferredChart_periodic hX]
  obtain ⟨AW, k₁, k₂, hAWc, hAWrep, hAWlat⟩ := PreferredArgument_exists hgWc hgW0 hgWp
  obtain ⟨AZ, n₁, n₂, hAZc, hAZrep, hAZlat⟩ := PreferredArgument_exists hgZc hgZ0 hgZp
  have hWwind := PreferredArgument_winding hgWc hAWc hgWp hAWrep hAWlat
  have hZwind := PreferredArgument_winding hgZc hAZc hgZp hAZrep hAZlat
  -- the rotation orbit through `X 0`
  set γ : ℝ → E3 := fun v => rotatePoint o e v (X 0) with hγ
  have hγS : ∀ v, γ v ∈ S := by
    intro v
    have h := (hR v).2.2 t ht
    rw [hS, ← h]
    exact ⟨X 0, hXS 0, rfl⟩
  obtain ⟨c, hcc, hc0, hcX⟩ := PreferredChart_lift hX γ (PreferredRot_continuous o e (X 0)) hγS 0
    (by simp [hγ, rotatePoint, rotateVector])
  have hmem : (2 * π) ∈ Set.Icc (0 : ℝ) (2 * π) := ⟨by positivity, le_rfl⟩
  obtain ⟨⟨P, hP⟩, ⟨Q, hQ⟩⟩ := (hX.fibers (c (2 * π)) 0).1 (by
    rw [hcX _ hmem]; exact PreferredRot_two_pi o e (X 0))
  have hc1 : c (2 * π) = ((P : ℝ) * (2 * π), (Q : ℝ) * (2 * π)) := by
    ext
    · simpa using hP
    · simpa using hQ
  -- pairings along the orbit
  have hW : P * k₁ + Q * k₂ = 0 := by
    have := PreferredArgument_pairing (w := 0) hAWc hAWrep hAWlat hcc hc0 hc1 (fun v hv => by
      simp only [Int.cast_zero, zero_mul, cos_zero, sin_zero, one_mul, sub_zero, zero_add,
        Prod.mk.eta]
      simp only [hgW, hcX v hv, hγ, PreferredRot_core he])
    exact this
  have hZ : P * n₁ + Q * n₂ = 1 := by
    have := PreferredArgument_pairing (w := 1) hAZc hAZrep hAZlat hcc hc0 hc1 (fun v hv => by
      simp only [Int.cast_one, one_mul]
      simp only [hgZ, hcX v hv, hγ, PreferredRot_azimuth he hde])
    exact this
  -- the waveform along the orbit
  have hB : M * P - N * Q = 0 := by
    by_contra hne
    obtain ⟨hcop, hper, ⟨u₁, u₂, hne'⟩, hval⟩ := hph
    set f : ℝ → ℝ := fun v => (M : ℝ) * (c v).1 - (N : ℝ) * (c v).2 with hf
    have hfc : ContinuousOn f (Set.Icc 0 (2 * π)) := by
      have h1 : ContinuousOn (fun v => (c v).1) (Set.Icc 0 (2 * π)) :=
        continuous_fst.comp_continuousOn hcc
      have h2 : ContinuousOn (fun v => (c v).2) (Set.Icc 0 (2 * π)) :=
        continuous_snd.comp_continuousOn hcc
      exact (h1.const_smul (M : ℝ)).sub (h2.const_smul (N : ℝ))
    have hconst : ∀ v ∈ Set.Icc 0 (2 * π), b (f v) = b (f 0) := by
      intro v hv
      have h1 := hval (c v)
      have h2 := hval (c 0)
      simp only [hf]
      rw [← h1, ← h2, hcX v hv, hc0]
      simp only [hγ]
      rw [(hR v).2.1 (X 0) (hXU 0).1, PreferredRot_norm he]
    have hjump : 2 * π ≤ |f (2 * π) - f 0| := by
      have hval1 : f (2 * π) - f 0 = ((M * P - N * Q : ℤ) : ℝ) * (2 * π) := by
        simp only [hf, hc1, hc0, Prod.fst_zero, Prod.snd_zero]
        push_cast; ring
      rw [hval1, abs_mul, abs_of_pos (by positivity : (0 : ℝ) < 2 * π)]
      have : (1 : ℝ) ≤ |((M * P - N * Q : ℤ) : ℝ)| := by
        rw [← Int.cast_abs]
        exact_mod_cast Int.one_le_abs hne
      nlinarith [pi_pos]
    exact hne' (PreferredPhase_const hper (by positivity) hfc hconst hjump u₁ u₂)
  have hMN : IsCoprime M N := by
    rw [Int.isCoprime_iff_gcd_eq_one, Int.gcd_eq_natAbs]; exact hph.1
  -- a meridian on the leaf makes the core windings coprime
  have hk : IsCoprime k₁ k₂ := by
    obtain ⟨h, hhc, hhS, hh2π, hwind⟩ := PreferredLeaf_meridian U Γ B p s I hF o e r hΓ hR t ht
    obtain ⟨u₀, hu₀⟩ : h 0 ∈ Set.range X := hX.range_eq ▸ hhS 0
    obtain ⟨c', hcc', hc0', hcX'⟩ := PreferredChart_lift hX h hhc hhS u₀ hu₀.symm
    obtain ⟨⟨a, ha⟩, ⟨b', hb'⟩⟩ := (hX.fibers (c' (2 * π)) u₀).1 (by
      rw [hcX' _ hmem, hh2π, hu₀])
    have hc1' : c' (2 * π) = u₀ + ((a : ℝ) * (2 * π), (b' : ℝ) * (2 * π)) := by
      ext
      · simp only [Prod.fst_add]; linarith
      · simp only [Prod.snd_add]; linarith
    have hloop : HasWinding (fun v => coreProjection o e r (h v)) (a * k₁ + b' * k₂) := by
      refine ⟨((PreferredCore_continuous o e r).comp hhc).continuousOn, by simp only [hh2π],
        fun v => AW (c' v), hAWc.comp_continuousOn hcc', ?_, fun v hv => ?_⟩
      · simp only [hc1', hc0', hAWlat]; ring
      · beta_reduce
        rw [← hcX' v hv]; exact hAWrep (c' v)
    rcases hwind with hw | hw
    · have := PreferredWinding_unique hw hloop
      exact ⟨a, b', by linarith⟩
    · have := PreferredWinding_unique hw hloop
      exact ⟨-a, -b', by linarith⟩
  exact ⟨k₁, k₂, n₁, n₂, hWwind, hZwind, PreferredInt_main hMN hk hB hW hZ⟩

/-! ### One leaf -/

/-- Part 2 for one representation, for either normal. -/
theorem PreferredRep_windings {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (hF : IsAngularFilling U Γ B p s I) {o e : E3} {r : ℝ} (hΓ : IsAxisCircle Γ o e r)
    (hR : IsRotationSymmetry U Γ B s I o e) {t : ℝ} (ht : t ∈ I) {X : ℝ × ℝ → E3} {M N : ℤ}
    {b : ℝ → ℝ} (hrep : IsPrimitiveRepresentation (leaf (U \ Γ) s t) B s X M N b) :
    HasWindingPair (coreProjection o e r) X M (-N) ∨
      HasWindingPair (coreProjection o e r) X (-M) N := by
  obtain ⟨d, hd, hde⟩ := PreferredAxis_direction hF hΓ
  obtain ⟨k₁, k₂, n₁, n₂, hW, -, hk, -⟩ := PreferredRep_main hF hΓ hR ht hrep hd hde
  have h1 : HasWindingPair (coreProjection o e r) X k₁ k₂ :=
    ⟨by simpa using hW 1 0, by simpa using hW 0 1⟩
  rcases hk with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · exact Or.inl h1
  · exact Or.inr h1

/-- Part 1: a primitive representation in the preferred marking. -/
theorem PreferredLeaf_exists {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (hF : IsAngularFilling U Γ B p s I) {o e : E3} {r : ℝ} (hΓ : IsAxisCircle Γ o e r)
    (hR : IsRotationSymmetry U Γ B s I o e) {t : ℝ} (ht : t ∈ I) :
    ∃ (X : ℝ × ℝ → E3) (M N : ℤ) (b : ℝ → ℝ),
      IsPrimitiveRepresentation (leaf (U \ Γ) s t) B s X M N b ∧ IsPreferredMarking B o e r X := by
  obtain ⟨X, M, N, b, hrep⟩ := hF.angular t ht
  obtain ⟨d, hd, hde⟩ := PreferredAxis_direction hF hΓ
  have hfield := PreferredAxis_field hF hΓ hd hde
  -- the normal `f` orienting the circle by `B`
  obtain ⟨f, hf, hfpos, hΓf, hRf, hdf⟩ : ∃ f : E3, (f = e ∨ f = -e) ∧
      0 < inner ℝ (B (o + r • d)) (cross f d) ∧ IsAxisCircle Γ o f r ∧
      IsRotationSymmetry U Γ B s I o f ∧ inner ℝ d f = 0 := by
    rcases lt_or_gt_of_ne hfield with hneg | hpos
    · refine ⟨-e, Or.inr rfl, ?_, PreferredCircle_neg hΓ, PreferredRotation_neg hR, ?_⟩
      · rw [cross_neg_left', inner_neg_right]; linarith
      · rw [inner_neg_right, hde, neg_zero]
    · exact ⟨e, Or.inl rfl, hpos, hΓ, hR, hde⟩
  obtain ⟨k₁, k₂, n₁, n₂, hW, hZ, -, hdet⟩ := PreferredRep_main hF hΓf hRf ht hrep hd hdf
  set δ : ℤ := k₁ * n₂ - k₂ * n₁ with hδ
  have hδ2 : δ * δ = 1 := by rcases hdet with h | h <;> rw [h] <;> norm_num
  refine ⟨fun u => X (((-(δ * n₂) : ℤ) : ℝ) * u.1 + ((-(δ * k₂) : ℤ) : ℝ) * u.2,
      ((δ * n₁ : ℤ) : ℝ) * u.1 + ((δ * k₁ : ℤ) : ℝ) * u.2),
    M * (-(δ * n₂)) - N * (δ * n₁), N * (δ * k₁) - M * (-(δ * k₂)), b,
    PreferredChart_remark hrep _ _ _ _ ?_, f, d, hf, hd, hdf, hfpos, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · rcases hdet with h | h
    · right; linear_combination δ ^ 2 * hδ - (δ ^ 2 + δ + 1) * h
    · left; linear_combination δ ^ 2 * hδ - (δ ^ 2 - δ + 1) * h
  · convert hW (-(δ * n₂)) (δ * n₁) using 1
    · funext τ; simp
    · linear_combination hδ2 - δ * hδ
  · convert hW (-(δ * k₂)) (δ * k₁) using 1
    · funext τ; simp
    · ring
  · convert hZ (-(δ * n₂)) (δ * n₁) using 1
    · funext τ; simp
    · ring
  · convert hZ (-(δ * k₂)) (δ * k₁) using 1
    · funext τ; simp
    · linear_combination δ * hδ - hδ2

/-- Part 2 in the preferred marking. -/
theorem PreferredRep_marked {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (hF : IsAngularFilling U Γ B p s I) {o e : E3} {r : ℝ} (hΓ : IsAxisCircle Γ o e r)
    (hR : IsRotationSymmetry U Γ B s I o e) {t : ℝ} (ht : t ∈ I) {X : ℝ × ℝ → E3} {M N : ℤ}
    {b : ℝ → ℝ} (hrep : IsPrimitiveRepresentation (leaf (U \ Γ) s t) B s X M N b)
    (hpref : IsPreferredMarking B o e r X) : (M = 1 ∨ M = -1) ∧ N = 0 := by
  obtain ⟨f, d, hf, -, -, -, ⟨hW1, hW2⟩, -⟩ := hpref
  have key : ∀ f : E3, IsAxisCircle Γ o f r → IsRotationSymmetry U Γ B s I o f →
      HasWindingPair (coreProjection o f r) X (-1) 0 → (M = 1 ∨ M = -1) ∧ N = 0 := by
    intro f hΓf hRf ⟨h1, h2⟩
    rcases PreferredRep_windings hF hΓf hRf ht hrep with ⟨g1, g2⟩ | ⟨g1, g2⟩
    · have e1 := PreferredWinding_unique h1 g1
      have e2 := PreferredWinding_unique h2 g2
      exact ⟨Or.inr (by omega), by omega⟩
    · have e1 := PreferredWinding_unique h1 g1
      have e2 := PreferredWinding_unique h2 g2
      exact ⟨Or.inl (by omega), by omega⟩
  rcases hf with hfe | hfe
  · rw [hfe] at hW1 hW2
    exact key e hΓ hR ⟨hW1, hW2⟩
  · rw [hfe] at hW1 hW2
    exact key (-e) (PreferredCircle_neg hΓ) (PreferredRotation_neg hR) ⟨hW1, hW2⟩

end QS

open QS in
public theorem QS.PreferredHelicity.proof : QS.PreferredHelicity := by
  intro U Γ B p s I hF o e r hΓ hR t ht
  refine ⟨PreferredLeaf_exists hF hΓ hR ht, fun X M N b hrep => ⟨?_, fun hpref => ?_⟩⟩
  · exact PreferredRep_windings hF hΓ hR ht hrep
  · exact PreferredRep_marked hF hΓ hR ht hrep hpref
