# Integer jet inputs for X270

Use the [bounded equations](../../lean-pressure/QS/Lib/ClockEndBalanceBounded.lean)
and the [C1–C4 combinations](../X241/REVIEW_1.md#c1c4--bounded).
The generic X266 modules are unchanged from `3d433a6`.

* [ClockDivergentRow](../../lean-pressure/QS/Lib/ClockDivergentRow.lean)
  imports [ClockDivergentJet](../../lean-pressure/QS/Lib/ClockDivergentJet.lean).
  Its namespace is `QS.ClockCurve.Curve.IntegerJet`. Supply `J : IntegerJet w 2 2`,
  an environment `X : ℕ → ℂ`, and `p : ℕ → Coeffs`. For each input slot below
  the support bound, `Fits J X (p i) (y i)` requires `J.Good (y i)` and
  `Packed.Gives` for all three coefficients, including the constant.
  `(Coeffs.row_fits hs gap hb).get j hj` then evaluates any requested
  coefficient j ≤ 2 of the actual scaled series. Use `Coeffs.within` to
  check the support. Keep the guard `Packed.check` at the final comparison.
* [ClockDivergentEliminate](../../lean-pressure/QS/Lib/ClockDivergentEliminate.lean)
  is optional. Its `Divergent.Eliminate.derive_valid` turns vanishing rows
  into integer rewrite rules. Multiply the input equation by a factor
  such as i/n so that the planned pivot is an integer after earlier
  rewrites. A zero pivot skips that rewrite. The final `conclude` lemma
  requires a checked zero polynomial. The concrete sequence in
  [ClockDivergentCode](../../lean-pressure/QS/Lib/ClockDivergentCode.lean)
  and the proof in [ClockDivergentRead](../../lean-pressure/QS/Lib/ClockDivergentRead.lean)
  illustrate the interface. X270 can build directly on the generic modules.

## Raw rows and slots

Use X257’s input map in `swarm/X257/inputs.md` at `e8579f3` or the integrated
revision. Coordinate the shared caches with ORCH. The quintic references
here describe that source interface. X266 does not check the quintic identification.

| Integer row | Number of slots | Taylor input and vanishing equation | Weight guard in `DiskWeight` |
|---|---:|---|---|
| `RowLift.jet_C32_0` = 24 C₃₂ | 39 | `masked u.d u.s`, `Divergent.pilots u` second entry | `Divergent.lower.2.1.1` |
| `Quartic.row42` = 120 C₄₂ | 48 | `u.diskVars`, `u.c42_input` | `check42` |
| `Quartic.row` = 360 C₄₃ | 48 | `u.diskVars`, `c43` below | `check43` |
| `Quartic.rowQ4` = 60 Q₄ | 50 | `u.diskVars8`, `u.q4_input` | `checkQ4` |
| `Quintic.row52` = 4320 C₅₂ | 66 | `u.diskVars10`, `u.five_input.1` | `check52` |
| `Quintic.row54` = 8640 C₅₄ | 66 | `u.diskVars10`, `u.five_input.2` | `check54` |

For the first line see `ClockDivergentRows` and `ClockDivergentGuards`.
The masked slots 23 and 24 are absent in the pilot equation, even when
the actual cubic waves are present. The pilot has B₃₁, B₂₂, B₁₃, B₀₄
at 31–34. The larger rows have zeros there and those strengths at
44–47. In the full tables 23, 24 are the two cubic cosines and 40, 41
the corresponding sines. Keep them when using the zero equations above.
Quintic slots 61–64 are the cosine and sine of (4,2) then of (4,4).
In particular `jet_C43_0` alone does not give the unrestricted C₄₃.

## Normalization and order

Put H = 1/k and h = H² = J.H. Absorb the spare powers from
`DiskWeight.bounded_order` directly into the waves. Multiply **each**
degree-j cosine and sine by hʲ. Keep Y and all its derivatives unscaled.
This uses `waves` and `rest` together in the checked example below.
The original weight and parity guard suffices. The resulting row is
h^(m−1) times the raw degree-m row, so X241's [1], [2], [3] of hᵐ
become indices **0, 1, 2** of `Coeffs.row`. In particular use index 1
for [2]C₃₂ and index 2 for the [3] combinations. Restore the integer
row scales separately before combining. On the raw integer rows,
C₅₂ + 6 C₅₄ has multipliers (1, 3) and overall scale 4320.
C₅₂ − 3 C₅₄ has multipliers (2, −3) and overall scale 8640.

Write r = w.index u.k. By `w.phase_exact`, a present mode (j,q)
after scaling has h-order j − q/(2r). An absent mode is zero by
`inactive_zero`. For order ≥ 1 use `wave_good` below on both phases
with membership from `u.modes`. For strict order > k use `J.high` at
index k. A fractional order below 2 does not by itself kill index 2.

* **C1, half.** The scaled (4,4) can have order 0. Use
  `u.base_five Quintic.five_identity` and `u.base_five_columns.2`
  with `omit4 u.diskVars10` in the C₅₄ row. Use `scale` and
  `Coeffs.row_fits` at index 0 on this nonzero right side.
  It is 2880 h⁴ (sin₄₂ − 2 sin₄₄). The scaled (4,2) has order ≥ 2
  and the (4,4) sine residue is −i v. The resulting base row divided
  by 8640 has residue 2i v/3. Moving the increment back gives the
  sign in `half_four_raw`. This route needs no precision above the
  residue for (4,4).
* **C2, half.** The (4,4) pair is now absent. Keep the arbitrary
  index-2 coefficient of the scaled (3,1) and the given index-2
  cosine coefficient i n³ v of (4,2). `NoEarly` does not exclude (3,1).
* **C3, three quarters.** The orders for (3,1), (3,3), (4,2), (4,4)
  are at least 7/3, 1, 8/3, 4/3. The scaled (3,3) cosine has index-1
  coefficient i n³/72 from `f.fit.hm` and `J.shift`. Cancel (4,4)
  with `u.base_five_combinations` on `omit4` before projecting, or
  leave both index-2 coefficients free in the full combination.
* **C4, unit.** The scaled (3,1) and (4,2) start at orders ≥ 5/2 and
  ≥ 3. Keep the index-1 cosine coefficient i n² b from `f.pair.hb`
  for (2,2), and the index-2 cosine coefficient i n³ v for (4,4).
  Apply `J.shift` to the given normalizations before using `J.zero`.

For the scaled cosine A and sine S, `u.minus` makes S + i A of
order at least j + q/(2r), strictly above two for these retained
waves. Use the actual oscillator D A + 2j P A + q n S = 0.
If A₀ = 0, the index-2 equation is
`(2(j−2)P₀ − i q n) A₂ = −2(j−1) P₁ A₁`.
This determines A₂ for (3,3) at three quarters and (2,2) at unit.
At half for (3,1) the multiplier is zero.

In the axial slots use x₀ = −i n, P₀ = i n r, p = P + x, Y₀ = t,
and `Coeffs.deriv 2 speed` on both p and Y. D is −2Ph ∂/∂h.
The `Ready.riccati` term −n² is present at index **2**.
The xⱼ pivot is 2i n(1−jr). Keep x₂ free at half and x₁ free at unit.
The profile signature gives B₁₁ = B₂₁ = 0, B₂₀ = B₀₂ − Δ and
B₃₀ = B₁₂ + C₀. Keep the unfixed strengths and velocity coefficients
until eliminated by actual equations.

## Checked Lean example

The four lemmas below were checked in a scratch module with
`SW_MEM_GB=5 swarm/sw lean-pressure X266 lake lean scratch/X266Inputs.lean`
against the Lean tree at `7bf1c5c`. Their axiom queries returned only
the standard three. The snippet is local to this example. Move any
helpers used by X270 into its assigned modules.

```lean
module

import QS.Lib.ClockDivergentRow
import QS.Lib.ClockDiskInputBase
import QS.Lib.ClockCurveExclusionExact
import QS.Lib.ParticularPlaceEval
import QS.Lib.ClockCurveExclusionShiftEval
import Mathlib.Tactic.Ring

namespace QS.ClockCurve.Curve.BoundedInput

open ActiveClock Cert PressurePlace PressurePlace.DiskWeight MomentField
open PressureRowModel

noncomputable section

def waves : Powers := ⟨0, 2, 4, 6, 6, 8⟩

def rest (m q : ℕ) := (2 * (m-1) + digit q 1 - mass waves q) / 2

theorem scale {m : ℕ} {p : CPoly} (hc : DiskWeight.check m p = true)
    {H : Ser} (hn : H ≠ 0) (x : ℕ → Ser) :
    (H^2)^(m-1) * eval x p = series (H^2) (rest m) (scaled waves H x) p := by
  rw [← pow_mul]
  refine row_eq _ _ _ _ _ fun t ht => ?_
  rw [← pow_mul]
  refine term_eq waves hn x _ _ _ ?_
  obtain ⟨hw, hp⟩ := weight hc ht
  unfold total at hw
  simp only [rest, mass, waves]
  omega

variable {u : Curve} {w : EndPlace u}

theorem wave_good (J : IntegerJet w 2 2) {y : Ser} {j i : ℕ} (hy : y ∈ u.E)
    (ho : OrdGe w.o y (i*w.o u.z))
    (hr : (i:ℚ) ≤ (2*(j:ℚ)-2)*w.index u.k) :
    J.Good (J.H^j*y) := by
  apply J.order_two (a := 0) (mul_mem (pow_mem J.alg _) hy)
  rw [map_zero, sub_zero]
  have h := w.law.ge_mul (w.law.ge_pow (OrdGe.of_eq J.order) j) ho
  apply h.mono
  rw [EndPlace.index, ← mul_div_assoc, le_div_iff_of_neg w.pole] at hr
  rw [IntegerJet.ord, Nat.cast_ofNat]
  linarith

open IntegerJet

theorem projected_zero {J : IntegerJet w 2 2} {m b j : ℕ} {l : CPoly}
    {X : ℕ → ℂ} {p : ℕ → Coeffs} {x : ℕ → Ser}
    (hs : ∀ i < b, Fits J X (p i) (scaled waves u.k⁻¹ x i))
    (hw : DiskWeight.check m l = true) (hb : Coeffs.within b l = true)
    (hz : eval x l = 0) (hj : j ≤ 2) :
    Packed.Gives X (Coeffs.row p (rest m) b l j) 0 := by
  have hh := (Coeffs.row_fits hs (rest m) hb).get j hj
  rw [IntegerJet.H, ← inv_pow, ← scale hw (inv_ne_zero u.nk), hz,
    mul_zero, J.high (Higher.zero _ _)] at hh
  exact hh

theorem c43 (u : Curve) : eval u.diskVars Quartic.row = 0 := by
  have h := corrected_regular u.hr
  have hr := ratesOn_of_riccatiOn h (corrected_riccati u.d u.J)
  exact u.disk_transfer (fun _ hl => Quartic.c43_identity h hr hl)
    ((corrected_same u.hr u.hs u.rows).C_eq 4 3)
    ((u.rows.2 4 (by decide) (by decide)).2 3 (by decide) (by decide))

end
end QS.ClockCurve.Curve.BoundedInput
open QS.ClockCurve.Curve.BoundedInput
#print axioms scale
#print axioms wave_good
#print axioms projected_zero
#print axioms c43
```
