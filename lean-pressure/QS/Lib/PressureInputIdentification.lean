module

public import QS.Lib.PressureInputQ2
public import QS.Lib.PressureInputRow3
public import QS.Data.RowLiftJetC43

/-! M205. **The input identification of M201's model** (`QS.PressureRowModel.InputIdentification`), from the
four input rows:

- `Q₂`: `q2_input` (`QS/Lib/PressureInputQ2.lean`), proved;
- `C₃₂`, `Q₃`: `c32_input`, `q3_input` (`QS/Lib/PressureInputRow3.lean`), proved;
- `C₄₃`: `c43_input` below, **open** (named `sorry`).

All four hypotheses are only `RegularOn J`, `RatesOn J` and `PilotRegime d`; no row of 19 is assumed.

`c43_input` needs the shape of degree 4 through table degree 4 (`rep_row` with `n = 4`), that is, beyond what
`PressureInputSources` provides: the sources through degree 4 (the strengths `b i j` with `i + j = 4`, among
them `b 4 0`, which has no variable in M201's list; `I₆`; `pp4`; the quartic parts of `combined` and `mean₄`),
the radial input through degree 3 (the particular solution at degree 3 and the transported pairs with
`j = 3`, which need the cubic sines `b₃₁`, `b₃₃` and the pair `(3, 3)`), and the arclength rates of the
variables these introduce (`a3`, `c3`, `P6`, `T6`, … have no rate in `QS.RowLift.rates`). With these the same
route applies: a pilot instance at degree 4 and kernel checks of the entry `u⁰ v³` of
`terminal d (shape d 4) 4` against `jet_C43_0 / 360`. -/

@[expose] public section

namespace QS.PressureInput

open QS QS.PressureRowModel

/-- **Open.** The input row `C₄₃` in the pilot regime (see the module docstring for what it needs). -/
theorem c43_input : ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.RatesOn J → PilotRegime d →
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C43_0 l = 360 * Pressure.C d 4 3 l := sorry

/-- **M201's remaining obligation**, from the four input rows (`C₄₃` still open). -/
theorem inputIdentification : InputIdentification := fun d J h hR hP l hl =>
  ⟨q2_input h hR hP l hl, c32_input h hR hP l hl, q3_input h hR hP l hl, c43_input d J h hR hP l hl⟩

/-- M201's physical end-to-end statement with the identification discharged (up to `c43_input`). -/
theorem physical_reduced_identified {D : BoozerDisk} {c : TransportPairs} (h : D.HasPressureRows c)
    (hj : D.profiles.j₂ = 0 ∧ D.profiles.j₄ = 0) :
    (∀ l, inputValue (D.rowData c) QS.RowLift.jet_C_0 l = 0) ∧
      (∀ l, inputValue (D.rowData c) QS.RowLift.jet_M_0 l = 0) ∧
      ∀ l, inputValue (D.rowData c) QS.RowLift.jet_N_0 l = 0 :=
  physical_reduced inputIdentification h hj

end QS.PressureInput
