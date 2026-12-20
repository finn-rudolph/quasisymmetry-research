module

public import QS.Defs.IsodynamicTests
public import QS.Proofs.ZeroJoinHighGeometry
import QS.Proofs.IsodynamicZeroJoinModes

/-! Lane M318, B4.4b. The four tests at zero pairing on an isodynamic join (M287 §5).

34's `Meridian.High.Join` no longer carries angular leaves (its setting is M316's
`JoinSetting`, with the central orbit as a field). So a `Join` is built from the isodynamic
data at zero pairing (`isoJoin`), and 34's `J_visible`, `delta_visible`, `quad_visible` apply
verbatim: they never read strength variation. The slow test `obs` of 34 reads strength
variation on the joining leaf (`Join.varies`, `Inflection.impossible`); its isodynamic
replacement (M287 §5, Z1–Z6) is open as the named lemma `obs_visible_iso`. -/

public section

namespace QS.IsoZeroJoin

open Meridian.High

variable {d : IsoJoin} {α : ℝ → ℝ} {U : Set E3} {c : ℝ}

/-- **Open: the slow test on an isodynamic join at zero pairing** (M287 §5 item 2, accepted
in outline by M287 REVIEW R4c, Z6 ACCEPTED; M181 Theorem 1 and Lemma 3).
34's `Point.View.exclude` (`ZeroJoinHighSecond.lean`) with `Join.varies` replaced:
`View.constants` gives `c, d` with `v.F = v.num c`, `v.F₁ c = v.num d`.
Z1: constant strength gives `g = Tb/b = 0` on `S`, so `c = 0`.
Z2: `p(XH) = p(r) Tλ/(2W)` (G3 and `View.xt`). Z3: `(Xp)|_S` is a constant `P₁`
(`pressure_TX`, `Point.force`). Z4: `XΛ = 2(bk/ρ - P₁)` on `S` (`pressure_force`), a `Trace`.
Z5: `v.F₁ 0 = v.num d` gives `Tλ = d b (2P₁ + λ)` on `S`; at a maximum and a minimum of `XΛ`,
`XΛ` is constant on `S`, so `k = c₀ ρ` with `c₀ ≠ 0` (`curved`).
Z6: `w = Tρ + c₀ ρ̄ ζ` has `Tw = -c₀²/2 (ρ - ρ̄)² (ρ + ρ̄) ≤ 0` and returns along `path`, so
`ρ` is constant on an arc and `t = 0` on `S`, against `turns`. -/
theorem obs_visible_iso {b : Join} (iso : HasConstantStrength b.S b.B) {x : E3}
    (hx : x ∈ b.S) : Visible b.f x ((terms b.f).obs (Meridian.along b.f.T)) := sorry

/-- 34's `Join` for the isodynamic data at zero pairing. -/
noncomputable def isoJoin (core : d.Core) (orb : d.Orbit) (hA : d.A d.t₀ = 0)
    (hc : d.Center c) (hα : α c = 0) (ha : d.Adapted α U) (jets : d.Jets α) : Join where
  V := d.V
  B := d.B
  p := d.p
  s := d.s
  I := d.I
  Φ := d.Φ
  K := d.K
  Ψ := d.Ψ
  A := d.A
  a := d.a
  o := d.o
  e := d.e
  t := d.t₀
  c := c
  α := α
  U := U
  setting := ⟨core.band, core.action, core.unit, core.mem,
    (core.action.no_common_zero _ core.mem).resolve_left fun h => h hA, core.flat⟩
  orbit := by
    obtain ⟨Y, M, N, hY, hYo⟩ := orb
    exact ⟨Y, M, N, 1, hY, hYo⟩
  hc := hc
  ha := hα
  adapted := adapted core ha
  inside := ha.inside
  jets := fun x hx i => jets x hx i

/-- **The four tests at zero pairing on an isodynamic join**: `J`, `Δ`, `quad` from 34,
`obs` from `obs_visible_iso`. The orbit hypothesis is `IsoZeroJoin.central_orbit`. -/
theorem zero_tests (core : d.Core) (orb : d.Orbit) (iso : HasConstantStrength d.S d.B)
    (hA : d.A d.t₀ = 0) (hc : d.Center c) (hα : α c = 0) (ha : d.Adapted α U)
    (jets : d.Jets α) : ∀ x ∈ d.S, d.Tests α x := by
  intro x hx
  let b := isoJoin core orb hA hc hα ha jets
  have hb : x ∈ b.S := hx
  have hiso : HasConstantStrength b.S b.B := iso
  have T : Tests b.f x :=
    ⟨Join.J_visible hb, Join.delta_visible hb, Join.quad_visible hb, obs_visible_iso hiso hb⟩
  have T' : Tests (ref d α) x := T
  exact (tests_iff x).mpr T'

end QS.IsoZeroJoin
