module

public import QS.Statements.HalfSpeedTest
public import QS.Statements.ConicFifthSlots
import QS.Proofs.ConicFifthSlots
import QS.Lib.ConicType
import QS.Data.HalfSpeedPivots
import QS.Proofs.HalfSpeedTestChain
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum

/-! 23H. On a type 2 conic the half-speed test cannot vanish.

Use 19π for one representation and uniqueness to identify it with the
given triple. The twelve pivots below link the resulting numerator and
the P5 rows to the four inputs of the arithmetic obstruction. In the
elimination both phases U,V stay free. We use only j₂ V = 0 from the
selection rule after 19π.

The polynomial identities are in `QS.Data.HalfSpeedLowerJets` and
`QS.Data.HalfSpeedPivots`. See `gen/half_speed_test.py` and
`gen/half_speed_pivots.py`. -/

namespace QS.HalfSpeed

open QS.Cert QS.Conic QS.Products

variable {d : PressureData} {J : Set ℝ} {A w l₀ U V : ℝ}

/-- The two alternatives of compatibility give V = 0 or j₂ = 0.
In the absent case recover V at any point from the nonzero conic radius. -/
private theorem selected (h : Arc d J .half A w l₀ U V) (hne : J.Nonempty)
    (hc : d.CompatibleOn J) : eval (base d A w U V) shearWave = 0 := by
  have he : shearWave = [(1, 256 ^ 14 + 256 ^ 8)] := by decide +kernel
  rw [he, eval_cons, eval_nil, add_zero, Int.cast_one, one_mul,
    mono_add_unit _ (256 ^ 14) 8 (by decide), mono_unit]
  change d.profiles.j₂ * V = 0
  exact mul_eq_zero.mpr (h.selected (.inr rfl) hne hc).symm

private abbrev Rows (d : PressureData) (J : Set ℝ) (A w U V : ℝ) :=
  P5Rows d J A w U V pQ2 pQ3 pC32 pQ4 pC42 pC43

/-- The eight relations through degree three needed in the quartic rows. -/
private structure Lower (x : ℕ → ℝ) : Prop where
  b11 : eval x solveB11 = 0
  b02 : eval x solveB02 = 0
  j2 : eval x solveJ2 = 0
  b12 : eval x solveB12 = 0
  b20 : eval x solveB20 = 0
  pp : eval x solvePP = 0
  b30 : eval x solveB30 = 0
  i4 : eval x solveI4 = 0

/-- Read the K⁻¹, 1, K and η coefficients. With the eight pivots in
place, the constant term of Q₃ gives the first arithmetic input. -/
private theorem lower (h : Arc d J .half A w l₀ U V) (hne : J.Nonempty)
    (hj : IsPreconnected J) (r : Rows d J A w U V) :
    let x := base d A w U V
    Lower x ∧ eval x rawQ = 0 := by
  let x := base d A w U V
  have iw := (inverses h).2
  have q2 := r.q2.zero h hne hj
  have c32 := r.c32.zero h hne hj
  have q3 := r.q3.zero h hne hj
  have b11 := consequence (x := x) solveB11_check (by decide)
    ⟨q2 10 1 le_rfl, iw, trivial⟩
  have b02 := consequence (x := x) solveB02_check (by decide)
    ⟨q2 11 0 (by decide), iw, trivial⟩
  have j2 := consequence (x := x) solveJ2_check (by decide)
    ⟨c32 11 0 (by decide), b11, b02, trivial⟩
  have b12 := consequence (x := x) solveB12_check (by decide)
    ⟨q3 11 0 (by decide), b11, b02, j2, iw, trivial⟩
  have b20 := consequence (x := x) solveB20_check (by decide)
    ⟨q2 9 0 (by decide), b02, iw, trivial⟩
  have pp := consequence (x := x) solvePP_check (by decide)
    ⟨q2 10 0 (by decide), b02, b20, trivial⟩
  have b30 := consequence (x := x) solveB30_check (by decide)
    ⟨q3 9 0 (by decide), b11, b02, j2, b12, b20, pp, iw, trivial⟩
  have i4 := consequence (x := x) solveI4_check (by decide)
    ⟨c32 10 0 (by decide), b11, b02, j2, b12, b20, pp, b30, iw, trivial⟩
  exact ⟨⟨b11, b02, j2, b12, b20, pp, b30, i4⟩, consequence rawQ_check (by decide)
    ⟨q3 10 0 (by decide), b11, b02, j2, b12, b20, pp, b30, i4, trivial⟩⟩

/-- With q = Q₄[−1] and c = C₄₂[0], the two wave-independent combinations
are 10(3ωc − 2Aq) and 5j₂q + 8ω(j₂V). The last identity sends the
numerator from 19π (60 B) to the regular test (1440 B). -/
private theorem upper (h : Arc d J .half A w l₀ U V) (hne : J.Nonempty)
    (hj : IsPreconnected J) (r : Rows d J A w U V) (hl : Lower (base d A w U V))
    (hs : eval (base d A w U V) shearWave = 0)
    (hb : eval (base d A w U V) (fifthPoly Pressure.FifthValues.coeffB) = 0) :
    let x := base d A w U V
    eval x rawM = 0 ∧ eval x rawP = 0 ∧ eval x Breg = 0 := by
  let x := base d A w U V
  obtain ⟨b11, b02, j2, b12, b20, pp, b30, i4⟩ := hl
  have iw := (inverses h).2
  have c42 := r.c42.zero h hne hj
  have c43 := r.c43.zero h hne hj
  have q4 := r.q4.zero h hne hj
  have b04 := consequence (x := x) solveB04_check (by decide)
    ⟨c43 10 1 le_rfl, b11, b02, j2, b12, b20, pp, b30, i4, iw, trivial⟩
  have b22 := consequence (x := x) solveB22_check (by decide)
    ⟨c42 11 0 (by decide), b11, b02, j2, b12, b20, pp, b30, i4, b04, iw, trivial⟩
  have b40 := consequence (x := x) solveB40_check (by decide)
    ⟨q4 11 0 (by decide), b11, b02, j2, b12, b20, pp, b30, i4, b22, iw, trivial⟩
  have pp2 := consequence (x := x) solvePP2_check (by decide)
    ⟨q4 10 0 (by decide), b11, b02, j2, b12, b20, pp, b30, i4, b22, iw, trivial⟩
  exact ⟨consequence rawM_check (by decide)
      ⟨c42 10 0 (by decide), q4 9 0 (by decide), b11, b02, j2, b12, b20, pp, b30, i4,
        b04, b22, pp2, iw, trivial⟩,
    consequence rawP_check (by decide)
      ⟨q4 9 0 (by decide), hs, b11, b02, j2, b12, b20, pp, b30, i4, b22, iw, trivial⟩,
    consequence Breg_check (by decide)
      ⟨hb, b11, b02, j2, b12, b20, pp, b30, i4, b22, b40, iw, trivial⟩⟩

/-- At the common point of the four certificate inputs only A, ω,
their inverses and I₂ are needed. -/
private theorem nonzero (h : Arc d J .half A w l₀ U V) (hne : J.Nonempty)
    (hj : IsPreconnected J) (hc : d.CompatibleOn J) (hp : Pressure.P5 d J) :
    Pressure.FifthValues.B d.profiles A w U V ≠ 0 := by
  intro hb
  have hz : eval (base d A w U V) (fifthPoly Pressure.FifthValues.coeffB) = 0 := by
    rw [eval_fifthPoly h (by decide +kernel)]
    exact (div_eq_zero_iff.mp hb).resolve_right (by norm_num)
  have r := p5Rows h hp checks2 checks3 checks4
  obtain ⟨hl, hq⟩ := lower h hne hj r
  obtain ⟨hm, hp', hb'⟩ := upper h hne hj r hl (selected h hne hc) hz
  have he (p : CPoly) (hb : below 5 p = true) :
      eval (pt1 A w d.profiles.I₂ V) p = eval (base d A w U V) p :=
    eval_below _ _ _ _ hb (by intro i hi; interval_cases i <;> rfl)
  apply half_B_excluded A w d.profiles.I₂ V h.conic.2.1 h.conic.2.2.1
  · rw [he Breg (by decide +kernel), hb']
  · rw [he rawQ rawQ_below, hq]
  · rw [he rawM rawM_below, hm]
  · rw [he rawP rawP_below, hp']

end QS.HalfSpeed

namespace QS

/-- The half-speed exclusion with the fifth-row representation theorem as input. -/
public theorem HalfSpeedTest_of (slots : ConicFifthSlots) : HalfSpeedTest := by
  intro d J hne hj hr hc hp A w l₀ U V hcon hw t
  obtain ⟨t', _, ht'⟩ := slots d J hne hj hr hc hp 2 A w l₀ U V hcon hw
  have htype := (PressureData.hasConicOn_iff.mp hcon).2
  have ho := Conic.orbit hr htype
  rw [ho.fifth_unique (ho.infinite hr hne hj) t t', ht' rfl]
  have he : Conic.Speed.half.ratio = 2 := by
    norm_num [Conic.Speed.ratio, Conic.Speed.num, Conic.Speed.den]
  rw [← he] at htype hw
  exact HalfSpeed.nonzero (l₀ := l₀) ⟨hr, htype, hw⟩ hne hj hc hp

public theorem HalfSpeedTest.proof : HalfSpeedTest := HalfSpeedTest_of ConicFifthSlots.proof

end QS
