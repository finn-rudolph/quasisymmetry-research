module

public import QS.Lib.PressureFastTC
public import QS.Data.RowLiftJetC32
public import QS.Data.RowLiftJetQ3
import QS.Lib.CertUnit
import QS.Lib.CertSum

/-! M209. **The input rows `C₃₂` and `Q₃`, faster** (M205's `c32_input`, `q3_input`, same statements).

Fast route, check 2 of 2, one kernel evaluation. From `beforeFree d 3` (`PressureFastBF`), the checked literal
`w3` of its `W` and the checked coefficient `tc3` of its terminal polynomial (`PressureFastTC`): the free term
and the shape of degree 3 (`advAtO`); `W` of that shape as `w3` plus the change of the binormal component by the
free term (`WaddLO`, `rep_WaddL`: the derivative of the old component is not formed again); the four
coefficients `[Pu]₀₃`, `[Pv]₁₂`, `[Pu]₂₁`, `[Pv]₃₀` only, which give the coefficients `v²` and `u²` of the
terminal polynomial of row 3 (`termAtO`); both final comparisons with M190's jets. M205 computes `W`, `Pu`, `Pv`
of the shape of degree 3 as whole tables through degree 3 in three modules (`PressureInputRow3{PUX,T,TV}`). -/

@[expose] public section

namespace QS.PressureInput

open QS QS.Cert QS.PressureRowModel QS.PressureInput.Data

noncomputable section

/-- The shape of degree 3. -/
def fastX3 : TTab := advAtO (pilotIns 3) 3 fastBF3 tcL

/-- The change of the binormal component by `advance d 3`: `axial (free …) * u ^ 3`. -/
def fastG3 : OTab := mulO B (freeAtO (pilotIns 3) 3 tcL) (powO B uO 3)

/-- `W` of the shape of degree 3, as `w3` plus the change by the free term. -/
def fastWX : TTab := WaddLO 3 (pilotIns 3) w3L fastG3

/-- The coefficient `v²` of the terminal polynomial of row 3. -/
def fastC32 : OTab :=
  termAtO 3 0 2 (PuAtOf 0 3 (pilotIns 3) fastWX fastX3) (PvAtOf 1 2 (pilotIns 3) fastWX fastX3)

/-- The coefficient `u²` of the terminal polynomial of row 3. -/
def fastQ3 : OTab :=
  termAtO 3 2 0 (PuAtOf 2 1 (pilotIns 3) fastWX fastX3) (PvAtOf 3 0 (pilotIns 3) fastWX fastX3)

/-- The side conditions of `rep_WaddL`, and `jet_C32_0 = 24 [v²]`, `jet_Q3_0 = 24 nu [u²]` modulo the
guards, one evaluation. -/
def fastRow3Check : Bool :=
  scaleOk fastBF3.L && scaleOk fastG3 &&
  finalCheck 64 64 QS.RowLift.jet_C32_0 24 0 0 0 fastC32 &&
  finalCheck 64 64 QS.RowLift.jet_Q3_0 24 (256 ^ 2) 0 0 fastQ3

theorem fastRow3_check : fastRow3Check = true := by decide +kernel

section Sound

variable {d : PressureData} {J : Set ℝ}

theorem rep_fastX3 (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    RepT (vars d) J B (Pressure.shape d 3) fastX3 := by
  have hI := pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)
  exact rep_advAt hI (rep_fastBF3 h hR hP) (rep_tcL h hR hP) (by norm_num)

/-- `W` of the shape of degree 3 from the literal `w3` and the free term. -/
theorem rep_fastWX (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    RepT (vars d) J 3 (Pressure.W d (Pressure.shape d 3)) fastWX := by
  have hI := pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)
  have hBF3 := (rep_fastBF3 h hR hP).mono (n := B) (m := 3) (by unfold B; norm_num)
  have hg : Rep (vars d) J 3 (Pressure.axial (Pressure.free d 3
      (Pressure.beforeFree d 3 (Pressure.shape d 2))) * Pressure.u ^ 3) fastG3 :=
    (rep_mul (rep_freeAt hI (rep_tcL h hR hP) (by norm_num)) (rep_pow rep_u 3)).mono
      (by unfold B; norm_num)
  have hc := fastRow3_check
  simp only [fastRow3Check, Bool.and_eq_true] at hc
  exact rep_WaddL hI hBF3 hc.1.1.1 (rep_w3L h hR hP) hg hc.1.1.2

theorem rep_fastC32 (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    Rep (vars d) J 0 (Pressure.axial (Pressure.coeff (Pressure.terminal d (Pressure.shape d 3) 3) 0 2))
      fastC32 := by
  have hI := pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)
  have hW := rep_fastWX h hR hP
  have hX4 := (rep_fastX3 h hR hP).mono (n := B) (m := 3 + 1) (by unfold B; norm_num)
  exact rep_termAt (m := 3) (i := 0) (j := 2) (by norm_num)
    (rep_PuAtOf hI hW hX4 (i := 0) (j := 3) (by norm_num) 0)
    (rep_PvAtOf hI hW hX4 (i := 1) (j := 2) (by norm_num) 0) 0

theorem rep_fastQ3 (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    Rep (vars d) J 0 (Pressure.axial (Pressure.coeff (Pressure.terminal d (Pressure.shape d 3) 3) 2 0))
      fastQ3 := by
  have hI := pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)
  have hW := rep_fastWX h hR hP
  have hX4 := (rep_fastX3 h hR hP).mono (n := B) (m := 3 + 1) (by unfold B; norm_num)
  exact rep_termAt (m := 3) (i := 2) (j := 0) (by norm_num)
    (rep_PuAtOf hI hW hX4 (i := 2) (j := 1) (by norm_num) 0)
    (rep_PvAtOf hI hW hX4 (i := 3) (j := 0) (by norm_num) 0) 0

/-- `coeff (axial c) 0 0 = c`. -/
theorem coeff_axial_key00 (c : ℝ → ℝ) (l : ℝ) : (Pressure.axial c).coeff (key 0 0) l = c l := by
  have hk : key 0 0 = 0 := by simp [key]
  rw [hk, Pressure.axial, MvPolynomial.coeff_C, ite_eq_left rfl]

/-- **`C₃₂` is identified** on `J` in the pilot regime (M205's `c32_input`, faster route). -/
theorem c32_input_fast (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C32_0 l = 24 * Pressure.C d 3 2 l := by
  intro l hl
  have hg := pilot_guards h hl
  have hck := fastRow3_check
  simp only [fastRow3Check, Bool.and_eq_true] at hck
  have hc := finalCheck_sound (rep_fastC32 h hR hP) hck.1.2 (by norm_num) hl hg.1 hg.2
  rw [mono_zero, coeff_axial_key00] at hc
  have hv : val (vars d) l QS.RowLift.jet_C32_0 = inputValue d QS.RowLift.jet_C32_0 l := rfl
  rw [← hv, hc]
  unfold Pressure.C Pressure.column
  push_cast
  ring

/-- **`Q₃` is identified** on `J` in the pilot regime (M205's `q3_input`, faster route). -/
theorem q3_input_fast (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    ∀ l ∈ J, inputValue d QS.RowLift.jet_Q3_0 l = 12 * Pressure.Q d 3 l := by
  intro l hl
  have hg := pilot_guards h hl
  have hck := fastRow3_check
  simp only [fastRow3Check, Bool.and_eq_true] at hck
  have hc := finalCheck_sound (rep_fastQ3 h hR hP) hck.2 (by norm_num) hl hg.1 hg.2
  rw [mono_unit, coeff_axial_key00] at hc
  have hv : val (vars d) l QS.RowLift.jet_Q3_0 = inputValue d QS.RowLift.jet_Q3_0 l := rfl
  rw [← hv, hc]
  unfold Pressure.Q Pressure.C Pressure.column
  have hn : vars d 2 l = d.profiles.n := rfl
  rw [hn]
  push_cast
  ring

end Sound

end

end QS.PressureInput
