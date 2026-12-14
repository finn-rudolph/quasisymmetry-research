module

public import QS.Lib.PressureQuarticChain
public import QS.Lib.PressureQuarticTrunc
import QS.Lib.CertUnit
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! M213. **The two entries of `C₄₃` from the triple modulo `u³`.**

`five_C43` reads `[v⁴] Pu d F` and `[u v³] Pv d F` (`F = beforeFree d 4 (shape d 3)`). The first needs `Pu`
modulo `u`, the second `Pv` modulo `u²` (`PressureQuarticTrunc`): `W` modulo `u` (resp. `u²`) from `Xl` of `F`
modulo `u` (resp. `u²`) and `R` of `F` modulo `u²` (resp. `u³`), and `∂u F`, `∂v F` from `F` modulo `u²`. The stages
`puStage`, `pvStage` compute exactly this from the tables `Ft a b`, with every product of the dot filtered at
`u`-degree `0` (resp. `1`) before its reduction, so the kernel never forms the products of the other entries.

`c43_of_checksU` is `c43_of_checks` with these two stages in place of the full `Pu`, `Pv` of degree 4. -/

@[expose] public section

namespace QS.PressureQuartic

open QS QS.Cert QS.PressureRowModel QS.PressureInput QS.PressureInput.Data

noncomputable section

/-- `[v⁴] Pu d F` from `F` modulo `u²` (`W` modulo `u`). -/
def puStage (a b : OTab) : OTab :=
  coeffO 0 4 (PuOfU 0 4 quarticIns (WOf 4 quarticIns (ufT 0 (Ft a b)) (ufT 1 (Ft a b))) (ufT 1 (Ft a b)))

/-- `[u v³] Pv d F` from `F` modulo `u³` (`W` modulo `u²`). -/
def pvStage (a b : OTab) : OTab :=
  coeffO 1 3 (PvOfU 1 4 quarticIns (WOf 4 quarticIns (ufT 1 (Ft a b)) (ufT 2 (Ft a b))) (ufT 1 (Ft a b)))

section Sound

variable {d : PressureData} {J : Set ℝ}

/-- **`C₄₃` from represented entries** (the end of `c43_of_checks`). -/
theorem c43_of_reps (h : d.RegularOn J) {pu pv : OTab}
    (hPu : Rep (vars4 d) J B (Pressure.axial (Pressure.coeff
      (Pressure.Pu d (Pressure.beforeFree d 4 (Pressure.shape d 3))) 0 4)) pu)
    (hPv : Rep (vars4 d) J B (Pressure.axial (Pressure.coeff
      (Pressure.Pv d (Pressure.beforeFree d 4 (Pressure.shape d 3))) 1 3)) pv)
    (hfin : finalCheck 64 64 QS.RowLift.jet_C43_0 72 0 0 0 (c43O pu pv) = true) :
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C43_0 l = 360 * Pressure.C d 4 3 l := by
  intro l hl
  have h4 : Rep (vars4 d) J B (Pressure.axial (fun _ => (4 : ℝ))) (cstO 1 [(4, 0)]) :=
    rep_axial fun l _ => by simp [val, mono_zero]
  have hc := finalCheck_sound (rep_sub hPv (rep_mul h4 hPu)) hfin (by norm_num) hl (guards4 h hl).1
    (guards4 h hl).2
  rw [mono_zero, coeff_axial_sub, val_vars4 l jetSmall] at hc
  have hv' : val (vars d) l QS.RowLift.jet_C43_0 = inputValue d QS.RowLift.jet_C43_0 l := rfl
  rw [← hv', hc, mul_one]
  have h5 := five_C43 d l
  push_cast
  linear_combination (-72) * h5

/-- **`C₄₃` from the checks modulo powers of `u`.** -/
theorem c43_of_checksU (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) {a b pu pv : OTab}
    (ha : eqvO aStage a = true) (hb : eqvO (bStage a) b = true)
    (hu : eqvO (puStage a b) pu = true) (hv : eqvO (pvStage a b) pv = true)
    (hfin : finalCheck 64 64 QS.RowLift.jet_C43_0 72 0 0 0 (c43O pu pv) = true) :
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C43_0 l = 360 * Pressure.C d 4 3 l := by
  have hI := quarticIns_ok h hR hP
  have G := hI.env.guards
  have hF : RepT (vars4 d) J (4 + 1) (Pressure.beforeFree d 4 (Pressure.shape d 3)) (Ft a b) :=
    (rep_F h hR hP ha hb).mono (by unfold B; norm_num)
  have hU : ∀ k : ℕ, RepUT (vars4 d) J (4 + 1) k (Pressure.beforeFree d 4 (Pressure.shape d 3))
      (ufT k (Ft a b)) := fun k => repUT_uf (RepUT.of_rep hF)
  have hw0 := repUT_WOf hI ((hU 0).mono (by norm_num) le_rfl) ((hU (0 + 1)).mono (by norm_num) le_rfl)
  have hw1 := repUT_WOf hI ((hU 1).mono (by norm_num) le_rfl) ((hU (1 + 1)).mono (by norm_num) le_rfl)
  have hPu := rep_eqv G (repU_coeff (n' := B) (repU_PuOfU hI hw0 (hU (0 + 1))) le_rfl (by norm_num)) hu
  have hPv := rep_eqv G (repU_coeff (n' := B) (repU_PvOfU hI hw1 (hU 1)) le_rfl (by norm_num)) hv
  exact c43_of_reps h hPu hPv hfin

end Sound

end

end QS.PressureQuartic
