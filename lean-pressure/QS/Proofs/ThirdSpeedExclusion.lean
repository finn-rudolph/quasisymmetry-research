module

public import QS.Statements.ThirdSpeedExclusion
import QS.Data.ThirdSpeedPivots
import QS.Proofs.ThirdSpeedExclusionChain
import Mathlib.Tactic.IntervalCases

/-! 26C. The high cubic on a conic of type 4/3.

Use the P5 recurrence with the cubic in the radial source. Eleven of
X158 C's sixteen pivots suffice to obtain the four inputs to X313's
arithmetic contradiction. Neither phase of the wave is prescribed.
In particular we do not need to solve for U or use any condition on B₀₃.

The lower jets and the pivot identities are checked in
`QS.Data.ThirdSpeedLowerJets` and `QS.Data.ThirdSpeedPivots`. See
`gen/conic_lower.py` and `gen/conic_pivots.py`. -/

namespace QS.ThirdSpeed

open QS.Cert QS.Conic QS.PressureInput QS.Products

variable {d : PressureData} {J : Set ℝ} {A w l₀ U V : ℝ}

/-- The six row polynomials as identities on the given arc. -/
private structure Rows (d : PressureData) (J : Set ℝ) (A w U V : ℝ) : Prop where
  q2 : Row d J A w U V pQ2
  q3 : Row d J A w U V pQ3
  c32 : Row d J A w U V pC32
  q4 : Row d J A w U V pQ4
  c42 : Row d J A w U V pC42
  c43 : Row d J A w U V pC43

private theorem rows (h : Arc d J .third A w l₀ U V) (hp : Pressure.P5 d J) :
    Rows d J A w U V := by
  have t2 := rep_terminal (input_ok h (m := 2) (by decide) (by decide))
    ((two_ok h).mono (by decide)) le_rfl (by decide)
  have t3 := rep_terminal (input_ok h (m := 3) (by decide) (by decide))
    ((three_ok h).mono (by decide)) le_rfl (by decide)
  have t4 := rep_terminal (input_ok h (m := 4) (by decide) (by decide))
    ((four_ok h).mono (by decide)) le_rfl (by decide)
  have hc3 := Bool.and_eq_true.mp checks3
  have hc4 := Bool.and_eq_true.mp checks4
  have hc4' := Bool.and_eq_true.mp hc4.1
  exact ⟨column_zero h (by decide) t2 checks2
      (q_zero h (by decide) fun l hl => (hp.1.2 l hl).1),
    column_zero h (by decide) t3 hc3.1
      (q_zero h (by decide) fun l hl => (hp.1.2 l hl).2.2),
    column_zero h (by decide) t3 hc3.2 fun l hl => (hp.1.2 l hl).2.1,
    column_zero h (by decide) t4 hc4'.1
      (q_zero h (by decide) fun l hl => (hp.2 l hl).2.2),
    column_zero h (by decide) t4 hc4'.2 fun l hl => (hp.2 l hl).1,
    column_zero h (by decide) t4 hc4.2 fun l hl => (hp.2 l hl).2.1⟩

/-- Conditions still needed after the P4 pivots. -/
private structure Lower (x : ℕ → ℝ) : Prop where
  j2 : eval x (Quartic.Tables.atom 14) = 0
  ia : eval x inverseA = 0
  iw : eval x inverseW = 0
  b11 : eval x solveB11 = 0
  b02 : eval x solveB02 = 0
  b20 : eval x solveB20 = 0
  b12 : eval x solveB12 = 0
  pp : eval x solvePP = 0
  i4 : eval x solveI4 = 0
  b30 : eval x solveB30 = 0

/-- P4 gives seven pivots and two univariate-in-K coefficients. -/
private theorem lower (h : Arc d J .third A w l₀ U V) (hne : J.Nonempty)
    (hj : IsPreconnected J) (hj2 : d.profiles.j₂ = 0) (r : Rows d J A w U V) :
    let x := base d A w U V
    Lower x ∧ eval x rawQ2 = 0 ∧ eval x rawQ = 0 := by
  let x := base d A w U V
  have j2 : eval x (Quartic.Tables.atom 14) = 0 := by
    simp only [Quartic.Tables.atom, eval_cons, eval_nil, mono_unit, Int.cast_one, one_mul, add_zero]
    exact hj2
  obtain ⟨ia, iw⟩ := inverses h
  have q2 := r.q2.zero h hne hj
  have c32 := r.c32.zero h hne hj
  have q3 := r.q3.zero h hne hj
  have b11 := consequence (x := x) solveB11_check (by decide)
    ⟨q2 10 1 le_rfl, iw, trivial⟩
  have b02 := consequence (x := x) solveB02_check (by decide)
    ⟨q2 11 0 (by decide), iw, trivial⟩
  have b20 := consequence (x := x) solveB20_check (by decide)
    ⟨c32 11 0 (by decide), j2, b11, b02, iw, trivial⟩
  have b12 := consequence (x := x) solveB12_check (by decide)
    ⟨q3 11 0 (by decide), j2, b11, b02, b20, iw, trivial⟩
  have pp := consequence (x := x) solvePP_check (by decide)
    ⟨q2 10 0 (by decide), b02, b20, b12, trivial⟩
  have i4 := consequence (x := x) solveI4_check (by decide)
    ⟨c32 10 0 (by decide), j2, b11, b02, b20, b12, pp, iw, trivial⟩
  have b30 := consequence (x := x) solveB30_check (by decide)
    ⟨q3 10 0 (by decide), j2, b11, b02, b20, b12, pp, i4, ia, iw, trivial⟩
  exact ⟨⟨j2, ia, iw, b11, b02, b20, b12, pp, i4, b30⟩,
    consequence rawQ2_check (by decide) ⟨q2 9 0 (by decide), b02, b20, b12, trivial⟩,
    consequence rawQ_check (by decide)
      ⟨q3 9 0 (by decide), j2, b11, b02, b20, b12, pp, b30, iw, trivial⟩⟩

/-- Only V, B₀₄, pp₂ and B₂₂ are needed from the fourth-degree solve. -/
private theorem upper (h : Arc d J .third A w l₀ U V) (hne : J.Nonempty)
    (hj : IsPreconnected J) (r : Rows d J A w U V) (hlo : Lower (base d A w U V)) :
    eval (base d A w U V) rawR = 0 ∧ eval (base d A w U V) rawS = 0 := by
  let x := base d A w U V
  obtain ⟨j2, ia, iw, b11, b02, b20, b12, pp, i4, b30⟩ := hlo
  have c42 := r.c42.zero h hne hj
  have c43 := r.c43.zero h hne hj
  have q4 := r.q4.zero h hne hj
  have v := consequence (x := x) solveV_check (by decide)
    ⟨c42 12 0 (by decide), j2, b11, b02, b20, b12, trivial⟩
  have b04 := consequence (x := x) solveB04_check (by decide)
    ⟨c43 10 1 le_rfl, j2, b11, b02, b20, b12, pp, i4, b30, v, ia, iw, trivial⟩
  have pp2 := consequence (x := x) solvePP2_check (by decide)
    ⟨c42 10 0 (by decide), j2, b11, b02, b20, b12, pp, i4, b30, v, b04, ia, iw, trivial⟩
  have b22 := consequence (x := x) solveB22_check (by decide)
    ⟨c42 11 0 (by decide), j2, b11, b02, b20, b12, pp, i4, b30, v, b04, pp2, ia, iw, trivial⟩
  exact ⟨consequence rawR_check (by decide)
      ⟨q4 9 0 (by decide), j2, b11, b02, b20, b12, pp, i4, b30, v, pp2, b22, ia, iw, trivial⟩,
    consequence rawS_check (by decide)
      ⟨q4 10 0 (by decide), j2, b11, b02, b20, b12, pp, i4, b30, v, pp2, b22, ia, iw, trivial⟩⟩

/-- The arithmetic obstruction also covers the zero wave. -/
theorem excluded (h : Arc d J .third A w l₀ U V) (hne : J.Nonempty)
    (hj : IsPreconnected J) (hj2 : d.profiles.j₂ = 0) : ¬ Pressure.P5 d J := by
  intro hp
  have r := rows h hp
  obtain ⟨hlo, h₂, h₃⟩ := lower h hne hj hj2 r
  obtain ⟨h₄, h₀⟩ := upper h hne hj r hlo
  have he (p : CPoly) (hb : below 5 p = true) :
      eval (pt1 A w d.profiles.I₂) p = eval (base d A w U V) p :=
    eval_below _ _ _ _ hb (by intro i hi; interval_cases i <;> rfl)
  apply third_excluded A w d.profiles.I₂ h.conic.2.1 h.conic.2.2.1
  · rw [he rawQ2 (by decide +kernel), h₂]
  · rw [he rawQ rawQ_below, h₃]
  · rw [he rawR rawR_below, h₄]
  · rw [he rawS rawS_below, h₀]

end QS.ThirdSpeed

namespace QS

public theorem ThirdSpeedExclusion.proof : ThirdSpeedExclusion := by
  intro d J hne hj hr hj2 A w l₀ U V hc hw _
  have he : Conic.Speed.third.ratio = 4 / 3 := by
    norm_num [Conic.Speed.ratio, Conic.Speed.num, Conic.Speed.den]
  rw [← he] at hc hw
  exact ThirdSpeed.excluded (l₀ := l₀) (U := U) (V := V) (A := A) (w := w)
    ⟨hr, hc, hw⟩ hne hj hj2

end QS
