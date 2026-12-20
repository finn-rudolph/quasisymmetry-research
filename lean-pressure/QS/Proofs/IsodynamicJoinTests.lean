module

public import QS.Statements.IsodynamicJoinTests
import QS.Proofs.IsoTestFast
import QS.Proofs.IsoTestSlow

/-! Lane M317. Proposition A, `QS.IsodynamicJoinTests` (M287 proof.md §§1–2, M181 §3).

The proof splits into the four tests. Each is open: M287's route reuses companion 34's
jet domain (`Point`, `View`, `Track`, `Trace`, `Path`, `Curve`, …), all built on 34's
`Meridian.High.Join`, which carries `ha : α c = 0` and `setting.leaves`; M287 §1.2
recommends re-basing those files on a core structure without both fields. The ring-level
core of the slow test (M287 §2.2 O0–O3 and §2.6 Step 1) is proved in
`QS.Proofs.IsodynamicJoinLayer`. See `swarm/M317/result.md`. -/

namespace QS.IsoJoin

/-- The hypotheses of Proposition A at one point, in the order of the frozen statement. -/
public structure TestSetting (d : IsoJoin) (c : ℝ) (α : ℝ → ℝ) (U : Set E3) (j : ℕ) (x : E3) :
    Prop where
  core : d.Core
  orbit : d.Orbit
  speed : d.a d.t₀ ≠ 0
  center : d.Center c
  pairing : α c ≠ 0
  adapted : d.Adapted α U
  jets : d.Jets α
  order : d.ExactOrder α j
  mem : x ∈ d.S

variable {d : IsoJoin} {c : ℝ} {α : ℝ → ℝ} {U : Set E3} {j : ℕ} {x : E3}

private theorem slow_eq' (T : (E3 → ℝ) → E3 → ℝ) (J H : E3 → ℝ) (q : Meridian.High.Block (E3 → ℝ)) :
    IsoJoin.observation T J H q.d q.a q.b q.i q.t q.m = Meridian.High.Row.obstruction T q J H := rfl

private theorem tests_eq' (d : IsoJoin) (α : ℝ → ℝ) :
    let g := Meridian.High.terms (Meridian.reference d.o d.e d.Ψ α)
    let T := Meridian.along (Meridian.reference d.o d.e d.Ψ α).T
    let q := g.block T
    d.tests α = ⟨g.J, g.Δ, g.quad T,
      IsoJoin.observation T g.J g.H q.d q.a q.b q.i q.t q.m⟩ := rfl

/-- M317's `obs_eq` (`IsodynamicJoinGlue`), repeated to keep the imports light. -/
private theorem obs_eq' (d : IsoJoin) (α : ℝ → ℝ) :
    (d.tests α).obs = (Meridian.High.terms (Meridian.reference d.o d.e d.Ψ α)).obs
      (Meridian.along (Meridian.reference d.o d.e d.Ψ α).T) := by
  rw [tests_eq']
  exact slow_eq' _ _ _ _

/-- The setting as M326's `Meridian.Iso.Join` (no pairing, no order). -/
private def TestSetting.join (h : d.TestSetting c α U j x) : Meridian.Iso.Join :=
  ⟨d, c, α, U, h.core, h.orbit, h.speed, h.center, h.adapted, h.jets⟩

/-- `order 0`: the join is isodynamic. -/
private theorem TestSetting.lam (h : d.TestSetting c α U j x) :
    ∃ r : ℝ, ∀ y ∈ h.join.S, Meridian.Iso.Join.Lam h.join y = r := by
  obtain ⟨r, hr⟩ := h.order.2.1 0 h.order.1
  exact ⟨r, fun y hy => hr y hy⟩

/-- **Test `J`** (M287 §2.4: `J = (1+η)β` on `U`, `β ≢ 0` on `S` by G4, `Join.visible`). -/
public theorem J_visible (h : d.TestSetting c α U j x) : d.Visible x (d.tests α).J :=
  Meridian.Iso.Join.J_visible (b := h.join) h.mem

/-- **Test `Δ`** (M287 §2.4: `Δ = (1+η)β²` on `S` since `H = 0` there, G3; then as `J`). -/
public theorem delta_visible (h : d.TestSetting c α U j x) : d.Visible x (d.tests α).Δ := by
  obtain ⟨r, hr⟩ := h.lam
  exact Meridian.Iso.Join.delta_visible (b := h.join) hr h.mem

/-- **Test `quad`**, the fast factor (M287 §2.5: shear `-2c(1+η)²t` on the join,
`Cyclic.degenerate`, `t ≢ 0` by `turns`). -/
public theorem quad_visible (h : d.TestSetting c α U j x) :
    d.Visible x (d.tests α).quad := by
  obtain ⟨r, hr⟩ := h.lam
  exact Meridian.Iso.Join.quad_visible (b := h.join) hr h.mem

/-- **Test `obs`**, the slow factor (M287 §2.6: the instance of `Layer₀` at the flux order
`j`, `obstruction₀`, the Wronskian in the clock `E = b² D`, N1–N4 and Lemma 2 (G6)). -/
public theorem obs_visible (h : d.TestSetting c α U j x) :
    d.Visible x (d.tests α).obs := by
  have o : h.join.Order j := ⟨h.order.1, h.order.2.1, h.order.2.2, h.pairing⟩
  rw [obs_eq']
  exact Meridian.Iso.Join.obs_visible o h.mem

end QS.IsoJoin

public theorem QS.IsodynamicJoinTests.proof : QS.IsodynamicJoinTests := by
  intro d core orb speed c hc α U hα ha jets j hj x hx
  have h : d.TestSetting c α U j x := ⟨core, orb, speed, hc, hα, ha, jets, hj, hx⟩
  exact ⟨QS.IsoJoin.J_visible h, QS.IsoJoin.delta_visible h, QS.IsoJoin.quad_visible h,
    QS.IsoJoin.obs_visible h⟩
