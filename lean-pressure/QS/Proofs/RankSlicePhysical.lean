module

public import QS.Defs.BinormalMoments
public import QS.Defs.NormalJets
public import QS.Defs.PhysicalRankOneRows
import QS.Proofs.RankSliceEnergy
import QS.Proofs.RankSliceConic
import QS.Proofs.RankSliceDrift
public import QS.Proofs.RankSliceReference
import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Topology.MetricSpace.Pseudo.Defs
import Mathlib.Topology.Order.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Companion 15, part two: the actual filling (X157/constant §§1 (5), 2, 3; X157/REVIEW §3
"Why the argument also covers flat minima"; X164/REVIEW line 52 for constant pressure;
X177/result §15).

Every disk with the conclusions of 12 in L at `e = 0` satisfies the hypotheses of part one with
period `2πg`. So `E` is constant, and

* if `k` is constant, `τ` is constant (`constantOn_of_k_const`, proved);
* if `k` varies, part one gives the travelling wave, the three tests `1, s, s² + ν²` are linearly
  independent (`tests_independent`, proved with `conic_coeffs_zero`), and the slice estimate of
  X157 §§2–3 (`slice_vanishes`, open) gives `H(0,t) = 0` for small `|t|`, which contradicts the
  strict minimum (`not_slice_vanishes`, proved). Strictness `0 < H z` for `z ≠ 0` is all that is
  used, so a flat minimum is covered. -/

namespace QS.RankSlice

open scoped ContDiff

/-- A continuous function nonzero at `s₀` is nonzero on an open interval around it. -/
theorem exists_Ioo_ne {f : ℝ → ℝ} (hf : Continuous f) {s₀ : ℝ} (h : f s₀ ≠ 0) :
    ∃ ε > 0, ∀ t ∈ Set.Ioo (s₀ - ε) (s₀ + ε), f t ≠ 0 := by
  obtain ⟨ε, hε, hball⟩ := Metric.isOpen_iff.mp (isOpen_ne_fun hf continuous_const) s₀ h
  refine ⟨ε, hε, fun t ht => hball ?_⟩
  rw [Real.ball_eq_Ioo]
  exact ht

/-- X157/constant §3, first paragraph, and X157/REVIEW §3: on a travelling wave with varying
`k`, the functions `1, s, s² + ν²` are linearly independent. Equivalently the three tests
`w, -2ws, w(s² + ν²)` of the recentered row (8) have an invertible Gram matrix. -/
public theorem tests_independent {d : RankOne.Data} {E : ℝ} (hL : d.c.InL)
    (reg : d.RegularOn Set.univ) (ric : d.RiccatiOn Set.univ) (hE : ∀ l, d.energy l = E)
    (hwave : d.TravellingWave) (hk : ∃ l t, d.k l ≠ d.k t) {α β γ : ℝ}
    (h : ∀ l, α + β * d.s l + γ * (d.s l ^ 2 + (d.K l)⁻¹ ^ 2) = 0) :
    α = 0 ∧ β = 0 ∧ γ = 0 := by
  obtain ⟨v, c, hw⟩ := hwave
  obtain ⟨l₀, hl₀⟩ := exists_L₀_ne reg hk
  obtain ⟨ε, hε, hx⟩ := exists_Ioo_ne (L₀_smooth reg).continuous hl₀
  have key := conic_coeffs_zero (E := E) (v := v) (c := c) (P₁ := α) (P₂ := -β / 2) (P₃ := γ)
    (w := d.K) (x := d.L₀) (y := d.y) (m := -d.s) (a := l₀ - ε) (b := l₀ + ε) (by linarith)
    ((K_smooth reg).differentiable (by simp)) ((m_smooth reg).differentiable (by simp))
    (fun l _ => K_pos reg l) (fun l _ => deriv_K reg l) (fun l _ => deriv_m hL ric l)
    (fun l _ => r_eq hE l) (fun l _ => (hw l).2.2) hx (fun l _ => by
      have := h l
      simp only [Pi.neg_apply]
      linear_combination this)
  obtain ⟨h1, h2, h3⟩ := key
  exact ⟨h1, by linarith, h3⟩

/-- X157/constant §1 (5), §2 (6)–(8) and §3 (9)–(11) (open). For the actual filling, on a
travelling wave with varying `k`, the primitive vanishes on a segment of the central strength
slice `x = 0`.

Route (X157/constant, ACCEPTED in X157/REVIEW §3):
1. **Reference motion (5).** From the wave, `f = (w/2 - C_*)T + k'N + k(τ - 2A_*)L` is constant
   (`A_* = I + v/2`, `C_* = E - v²/4 + A_*²`) and `(kL + 2A_*T)' = -f × T` (both proved:
   `axis_reference`, `RankSliceReference.lean`); the Killing field with linear part `-f×` has
   value `kL + 2A_*T` along the axis (proved: `killing_on_curve`), and its flow gives the screw
   curves `X⁰(l,t) = R_t γ(l - 2A_*t)` with `X⁰_t = k⁰L⁰` and constant energy (not formalized).
2. **Slice estimates (6).** On `(0,t)` put `u = H_y, b = H_x, h = H_xx`,
   `δ₀ = |H| + |u| + |b|`, `δ₁ = δ₀ + |u'| + |b'|`. The transport `Yρ = 0`, zero mean
   (`multiplier_mean`) and `RelativeBounds` give `ρ = O(δ₀)`, `ρ_x, ρ_y = O(δ₁)`, with any fixed
   number of `l` derivatives.
3. **Recentered row (8).** In the local radial gauge centered at `(0,t)` (the global
   `β̄_y = 0` on `x = 0`), the curve `X(·,t)` has `X_t = kL + O(δ₀)`, and the free-cubic scalar
   identity of 12 (`FreeIdentitiesOn.recentered`, with `(d₃,e,j) = (h', b'', u'')`) gives
   `4∂_l E + w{h' - 2s b'' + (s² + ν²)u''} = O(δ₁)`.
4. **Energy estimate (9)–(10).** For `D = T - T⁰`, `Z = ∫(|D|² + |D_l|²) dl` has
   `|Z'| ≤ C(Z + δ₀²)`, `Z(0) = 0`, and `|∫χ ∂_l E| ≤ C_χ(Z^{1/2} + δ₀)` for each smooth periodic
   test `χ`.
5. **Propagation (11).** The tests `w, -2ws, w(s² + ν²)` at `t = 0` are independent (`hind`,
   proved as `tests_independent`), so `|h'| + |b''| + |u''| ≤ C(δ₁ + Z^{1/2})`, and
   `Z + H(0,t)² + u² + b² + u'² + b'²` vanishes at `0` with derivative bounded by a constant times
   itself. Gronwall in both directions gives `H(0,t) = 0` near `t = 0`.

No order of the minimum, no monotonicity of the angular advance and no vanishing theorem for the
defect are used. Constant pressure is allowed (X164/REVIEW line 52: `a_H(0) = -2I - p_H(0)`,
`HasRows.central`). -/
public theorem slice_vanishes {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (fill : IsAngularFilling U Γ B p s I) {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ}
    {A a : ℝ → ℝ} {F₀ A₀ Ψ₀ ε : ℝ} (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    (sig : HasPrimitiveSignature Γ K Ψ 1 ε) {c : DiskScale} {d : RankOne.Disk}
    (cov : RankOne.Covers U Γ B p Φ K Ψ F₀ A₀ Ψ₀ ε c d) (rows : d.HasRows)
    (hL : d.data.c.InL) (he : d.data.c.e = 0) {E : ℝ} (hmom : d.data.HasDriftingMoments E)
    (hwave : d.data.TravellingWave) (hk : ∃ l t, d.data.k l ≠ d.data.k t)
    (hind : ∀ α β γ : ℝ,
      (∀ l, α + β * d.data.s l + γ * (d.data.s l ^ 2 + (d.data.K l)⁻¹ ^ 2) = 0) →
        α = 0 ∧ β = 0 ∧ γ = 0) :
    ∃ δ > 0, ∀ t : ℝ, |t| < δ → d.H (0, t) = 0 := sorry

/-- Step 1 of `slice_vanishes` on the actual axis (proved, `RankSliceReference.lean`): on the
wave `(v, c)` the reference vector `f` of the normalized axis is constant and
`(kL + 2A_*T)' = -f × T` with `A_* = I + v/2`. -/
public theorem axis_reference {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} {d : RankOne.Disk}
    (disk : RankOne.IsStrengthDisk U B p d) (rows : d.HasRows) {E v c : ℝ}
    (hE : ∀ l, d.data.energy l = E)
    (hw : ∀ l, deriv d.data.L₀ l = c * d.data.y l / d.data.K l - d.data.K l / 4 ∧
      deriv d.data.y l = -c * d.data.L₀ l / d.data.K l ∧ 2 * d.data.y l = v + c / d.data.K l) :
    ∃ f : E3, ∀ l, refVector d.data d.axis E v l = f ∧
      HasDerivAt (fun l => d.data.k l • Frenet.binormal d.axis l +
        (2 * (d.data.c.I + v / 2)) • deriv d.axis l) (-cross f (deriv d.axis l)) l := by
  refine ⟨refVector d.data d.axis E v 0, fun l => ⟨?_, ?_⟩⟩
  · exact refVector_const disk.smooth_axis disk.unit_speed rfl rfl rows.regular hE hw l
  · rw [← refVector_const disk.smooth_axis disk.unit_speed rfl rfl rows.regular hE hw l]
    exact hasDerivAt_screw disk.smooth_axis disk.unit_speed rfl rfl rows.regular E v l

/-- A strict minimum cannot vanish on a segment of the slice, however flat it is. -/
public theorem not_slice_vanishes {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} {d : RankOne.Disk}
    (disk : RankOne.IsStrengthDisk U B p d) (h : ∃ δ > 0, ∀ t : ℝ, |t| < δ → d.H (0, t) = 0) :
    False := by
  obtain ⟨δ, hδ, hH⟩ := h
  have hrad := disk.radius_pos
  obtain ⟨t, ht⟩ : ∃ t : ℝ, t = min δ d.radius / 2 := ⟨_, rfl⟩
  have hmin : 0 < min δ d.radius := lt_min hδ hrad
  have ht0 : 0 < t := by rw [ht]; positivity
  have htδ : |t| < δ := by
    rw [abs_of_pos ht0, ht]
    have := min_le_left δ d.radius
    linarith
  have htr : t < d.radius := by
    rw [ht]
    have := min_le_right δ d.radius
    linarith
  have hbase : ((0 : ℝ), t) ∈ d.base := by
    show (0 : ℝ) ^ 2 + t ^ 2 < d.radius ^ 2
    nlinarith
  have hne : ((0 : ℝ), t) ≠ 0 := by
    intro h0
    have := congrArg Prod.snd h0
    simp only [Prod.snd_zero] at this
    linarith
  have hpos := (disk.strict _ hbase hne).1
  rw [hH t htδ] at hpos
  exact lt_irrefl 0 hpos

/-- The lower rows of a disk with the conclusions of 12. -/
theorem lowerRowsOn_of {d : RankOne.Disk} (rows : d.HasRows) : d.data.LowerRowsOn Set.univ :=
  fun l _ => ⟨rows.rows 2 (by norm_num) (by norm_num) 0 (by norm_num) l,
    rows.rows 2 (by norm_num) (by norm_num) 1 (by norm_num) l,
    rows.rows 3 (by norm_num) (by norm_num) 0 (by norm_num) l,
    rows.rows 3 (by norm_num) (by norm_num) 1 (by norm_num) l,
    rows.rows 3 (by norm_num) (by norm_num) 2 (by norm_num) l⟩

/-- Companion 15, part two, with the free identities of 12 as a hypothesis. -/
public theorem part_two
    (free : ∀ (d : RankOne.Data) (J : Set ℝ), d.RegularOn J → d.RiccatiOn J → d.FreeIdentitiesOn J)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (fill : IsAngularFilling U Γ B p s I) (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ)
    (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ ε : ℝ) (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    (sig : HasPrimitiveSignature Γ K Ψ 1 ε) (c : DiskScale) (d : RankOne.Disk)
    (cov : RankOne.Covers U Γ B p Φ K Ψ F₀ A₀ Ψ₀ ε c d) (rows : d.HasRows)
    (hL : d.data.c.InL) (he : d.data.c.e = 0) : d.data.ConstantOn Set.univ := by
  have low := lowerRowsOn_of rows
  have reg := rows.regular
  have fr := free d.data Set.univ reg rows.riccati
  have hE : ∀ l, d.data.energy l = d.data.energy 0 :=
    energy_const hL he reg rows.periodic fr low
  obtain ⟨⟨E, hmom⟩, hTW⟩ := part_one free d.data d.period hL he reg rows.periodic rows.riccati low
  by_cases hk : ∃ l t, d.data.k l ≠ d.data.k t
  · have hwave := hTW hk
    exact (not_slice_vanishes cov.disk (slice_vanishes fill core sig cov rows hL he hmom hwave hk
      fun _ _ _ hrel => tests_independent hL reg rows.riccati hE hwave hk hrel)).elim
  · push Not at hk
    exact constantOn_of_k_const reg hE fun l => hk l 0

end QS.RankSlice
