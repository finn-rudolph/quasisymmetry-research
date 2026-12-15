module

public import QS.Proofs.RankMixedJets
public import QS.Proofs.RankMixedFormal
public import QS.Statements.RankOneDisk
import QS.Proofs.RankMixedLowTwo
import QS.Proofs.RankMixedLowThree
import QS.Proofs.RankMixedLowThreeOne
import QS.Proofs.RankMixedFourRow42
import Mathlib.Tactic.Ring

/-! M232. The rows of companion 14 as undivided equations.

* `row21_eq` (proved from the free identities of 12): `R₂₁ = Q = 4 DE + 2 e w m` in L with `e ≠ 0`.
* `row32_identity` (proved, M245, `RankMixedLowThree`): `RankMixed.Row32Identity`, the evaluation of `R₃₂` giving
  `Da = φ`.
* `row20_identity`, `row31_reduced` (M245) and `row4_reduced` (X190) evaluate `R₂₀`, `R₃₁` and
  `R₄₂, R₄₃`. They imply `reduced_rows` (`RankMixed.ReducedRows`).
* `formal_moving_arc` (open): `RankMixed.FormalMovingArc`, X157's projection, surface and curve steps for
  real power series at one center; `moving_arc_algebra` follows (`RankMixedFormal`, no analyticity).
The two exact computations are checked on free jets by `lean-pressure/gen/rank_mixed_rows.py --check`
(`swarm/M232/rank_mixed_rows_check.txt`): on free jets `ident(R₃₂) = (w/6) D² R₂₀` exactly, and the rows after
the prescriptions agree with X157/disk.py (`swarm/M232/xcheck_disk.py`). -/

public section

namespace QS.RankMixed

open QS.RankOne

/-- Exactly the second conjunct of 12, proved separately by `RankDisk.freeIdentitiesOn`. -/
abbrev FreeRows : Prop :=
  ∀ (d : RankOne.Data) (J : Set ℝ), d.RegularOn J → d.RiccatiOn J → d.FreeIdentitiesOn J

/-- `R₂₁ = 4 DE + 2 e w m` in L with `e ≠ 0` (so `b = j = d₃ = 0`), from the recentered scalar identity in
the second part of 12 (`QS.RankOneDisk`, `FreeIdentitiesOn.recentered`). -/
theorem row21_eq_free (free : FreeRows) (d : RankOne.Data) (J : Set ℝ) (hL : d.c.InL)
    (he : d.c.e ≠ 0) (reg : d.RegularOn J) (ric : d.RiccatiOn J) :
    ∀ l ∈ J, d.row 2 1 l = Q d l := by
  intro l hl
  obtain ⟨_, hb, hj, _, hd⟩ := hL
  rw [(free d J reg ric).recentered hb l hl, hd he, hj]
  simp only [Q, E_eq_energy, w, m]
  ring

/-- Original interface with the full disk theorem as an assumption. -/
theorem row21_eq (disk : RankOneDisk) (d : RankOne.Data) (J : Set ℝ) (hL : d.c.InL)
    (he : d.c.e ≠ 0) (reg : d.RegularOn J) (ric : d.RiccatiOn J) :
    ∀ l ∈ J, d.row 2 1 l = Q d l :=
  row21_eq_free disk.2 d J hL he reg ric

/-- The exact evaluation of the actual row `R₃₂` in L (X177/result §14, X157/lpole.py `energy`).
Proved (M245, `RankMixedLowThree.row32_identity_proof`): `RankMixedLowThree.row32_exact` gives, on the open set,
exactly `R₃₂ + 4(Da - φ) + 2I DQ + (2y DQ - (2xy - Dy) Q)/3 = (w/6) D² R₂₀` (the degree-three coefficients of
`RankRowsCoeff3` written in the generators of `smooth J`, `RankRowsRing3Elem.rep_eR32`), and `D² R₂₀ = 0` where
`R₂₀ = 0` on the open set.
Inputs: `RegularOn` (smoothness, `k > 0`), `RiccatiOn` (`Ds = -1 - 2y/w` with `h = 1`, `b = 0`), `InL` with
`e ≠ 0` (`b = j = d₃ = 0`). Used in `RankMixedMain.constant_ode` and `RankMixedMoving.noMovingArc_of`. -/
theorem row32_identity : Row32Identity := row32_identity_proof

/-- `R₂₀ = 2w (Df₂ - fd₂)` (degree two). Proved (M245, `RankMixedLowTwo.row20_identity_proof`): the closed
form `RankRows.row_two_zero_closed` of `QS.RankOne.Data.row 2 0` for `b = 0` under the tilt law (M225's degree-two
coefficients and the differential ring `smooth J`), compared with `Data.fd2` in L. Used in `reducedRows_of`. -/
theorem row20_identity : Row20Identity := row20_identity_proof

/-- M245 compares `R₃₁` with `Data.r31` modulo `Df₂ = fd₂` (from `R₂₀ = 0` and the pivot `2w`)
and its derivative. Used in `reducedRows_of`. -/
theorem row31_reduced : Row31Reduced := row31_reduced_proof

/-- The last two columns of the fourth-degree row after `R₂₀ = R₃₀ = 0`.
`Four.On.df` and `Four.On.dg` prescribe the derivatives at pivots `2w` and `3w`.
Each triangular solve is represented on the open set, so the prescriptions apply
before differentiation. The value of `f₃` cancels and `f₄` does not occur. -/
theorem row4_reduced : Row4Reduced := by
  intro d J hL he reg ric h20 h30 l hl
  have H : Four.On d J := ⟨reg, ric, hL, he, h20, h30⟩
  exact ⟨Four.eqR42 H ⟨l, hl⟩, Four.eqR43 H ⟨l, hl⟩⟩

/-- The reduced rows from the three evaluations: `R₂₀ = 0` and the pivot `2w ≠ 0` give `Df₂ = fd₂`. -/
theorem reducedRows_of (r20 : Row20Identity) (r31 : Row31Reduced) (r4 : Row4Reduced) : ReducedRows := by
  intro d J hL he reg ric h20 h30 l hl
  have hw : w d l ≠ 0 := pow_ne_zero 2 (reg.positive l hl).ne'
  have e20 := r20 d J hL he reg ric l hl
  rw [h20 l hl] at e20
  have hf : deriv (d.f 2) l = Data.fd2 d.c (w d l) (w d l)⁻¹ (m d l) (d.f 2 l) (xj d l) (yj d l) := by
    rcases mul_eq_zero.mp e20.symm with h | h
    · exact absurd h (mul_ne_zero two_ne_zero hw)
    · exact sub_eq_zero.mp h
  exact ⟨hf, r31 d J hL he reg ric h20 l hl, (r4 d J hL he reg ric h20 h30 l hl).1,
    (r4 d J hL he reg ric h20 h30 l hl).2⟩

/-- The evaluation of `Df₂` (from `R₂₀`), `R₃₁`, `R₄₂`, `R₄₃` after `R₂₀ = R₃₀ = 0` in the state jets. -/
theorem reduced_rows : ReducedRows := reducedRows_of row20_identity row31_reduced row4_reduced

/-- X157's moving-arc exclusion (lproject, lsurface, lcurve; REVIEW §4) for real power series at one center
of the arc, as in the route of M207/M212 for companion 10 (`formal_mixed_arc_S_const`).
Open. Available: the system in `ℂ⸨X⸩` (`movingArc_laurent`) with X157's six-state flow (1)
(`movingArc_laurent_flow`, `x(0) ≠ 0` makes `G` a unit). Needed: lproject (all states algebraic over
`ℂ(w, G)`; rows `(B, C₀, D₀, b₀)` = `Df₂ - fd₂, r₄₃, r₄₂, D(Df₂ - fd₂)` after `r₃₁ = 0` solves `f₂`),
lsurface (transcendence degree one), lcurve (Puiseux degrees at a pole of `w`: the simple pole of `dl`, the
higher pole (`38u² + 19u + 2 = 0` against `v > 0`), the regular `dl` (`-160c ≠ 0`)), with places from
`QS/Lib/MomentField*`. The statement is equivalent to X157's analytic claim (formal solutions of the
explicit flow converge). Used in `moving_arc_algebra`; see `swarm/M232/result.md`. -/
theorem formal_moving_arc : FormalMovingArc := sorry

/-- X157's moving-arc exclusion on explicit equations, from the formal statement at the midpoint. -/
theorem moving_arc_algebra : MovingArcAlgebra := movingArcAlgebra_of_formal formal_moving_arc

end QS.RankMixed
