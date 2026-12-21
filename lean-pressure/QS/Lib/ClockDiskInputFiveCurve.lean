module

public import QS.Lib.ClockDiskInputFive
public import QS.Lib.ClockDiskInputQ4Curve
import QS.Lib.ParticularPlaceEval

/-! Specialization of the common quintic rows to the same Taylor center
as C₄₂ and Q₄. Preserve the quartic modes, including both sines. -/

@[expose] public section

namespace QS.ClockCurve.Curve

open Pressure ActiveClock PressureRowModel PressurePlace.Quartic PressurePlace.Quintic
open Cert Filter Topology LaurentSeries

noncomputable section

variable (u : Curve)

def diskVars10 (i : ℕ) : Ser :=
  if i < 50 then u.diskVars8 i else
    match i with
    | 50 => (derivative ℂ)^[9] u.p
    | 51 => (derivative ℂ)^[9] u.Y
    | 52 => (derivative ℂ)^[10] u.p
    | 53 => (derivative ℂ)^[10] u.Y
    | 60 => c u.d.profiles.I₆
    | 61 => u.cosMode 4 2
    | 62 => u.sinMode 4 2
    | 63 => u.cosMode 4 4
    | 64 => u.sinMode 4 4
    | 65 => c u.d.profiles.pp4
    | _ => c (u.d.profiles.b (59 - i) (i - 54))

private theorem next_jet {v : Ser} {f : ℝ → ℝ} {m : ℕ}
    (h : (derivative ℂ)^[m] v = taylorAt (deriv^[m] f) u.s) :
    (derivative ℂ)^[m + 1] v = taylorAt (deriv^[m + 1] f) u.s := by
  rw [Function.iterate_succ_apply', Function.iterate_succ_apply' deriv, h, taylor_deriv]

theorem diskVars10_corrected :
    u.diskVars10 = fun i => taylorAt (jets (replaceTau u.d (corrected u.d)) i) u.s := by
  let d := replaceTau u.d (corrected u.d)
  have hp : (derivative ℂ)^[8] u.p = taylorAt (deriv^[8] d.pD) u.s :=
    congrFun u.diskVars8_corrected 48
  have hy : (derivative ℂ)^[8] u.Y = taylorAt (deriv^[8] d.Yc) u.s :=
    congrFun u.diskVars8_corrected 49
  funext i
  unfold diskVars10 jets
  split
  · exact congrFun u.diskVars8_corrected i
  split
  · exact u.next_jet hp
  · exact u.next_jet hy
  · exact u.next_jet (u.next_jet hp)
  · exact u.next_jet (u.next_jet hy)
  · exact (taylor_const _ _).symm
  · rfl
  · rfl
  · rfl
  · rfl
  · exact (taylor_const _ _).symm
  · split <;> first | contradiction | exact (taylor_const _ _).symm

theorem disk_transfer5 (h6 : u.lvl = 4) {p : CPoly} {a : ℝ} {i : ℕ} (hi : 2 ≤ i) (hi5 : i < 5)
    (he : ∀ l ∈ u.J, PressureInput.val (jets (replaceTau u.d (corrected u.d))) l p =
      a * C (replaceTau u.d (corrected u.d)) 5 i l) :
    eval u.diskVars10 p = 0 := by
  let d := replaceTau u.d (corrected u.d)
  have hn := u.hr.isOpen.mem_nhds u.hs
  have hs := fun j => (smooth_jets (corrected_regular u.hr) j).contDiffAt hn
  have hev : (fun l => eval (fun j => jets d j l) p) =ᶠ[𝓝 u.s] (fun l => a * C d 5 i l) :=
    eventually_of_mem hn he
  rw [u.diskVars10_corrected, ← (PressurePlace.Rows.transfer_eval hs p).2, taylor_congr hev,
    taylor_const_mul, ← ((corrected_same u.hr u.hs u.rows).C_eq 5 i).eq,
    ((u.rows_six h6).2 5 (by decide) le_rfl).2 i hi hi5, mul_zero]

theorem five_input_of_checks (h6 : u.lvl = 4) (ha : checkLong = true) (hb : checkJac = true) (hs : supportF = true)
    (hc : checkFive = true) : eval u.diskVars10 row52 = 0 ∧ eval u.diskVars10 row54 = 0 := by
  have h := corrected_regular u.hr
  have hr := ratesOn_of_riccatiOn h (corrected_riccati u.d u.J)
  have ht := fun l (hl : l ∈ u.J) => five_of_checks ha hb hs hc h hr hl
  exact ⟨u.disk_transfer5 h6 (i := 2) le_rfl (by decide) (fun l hl => (ht l hl).1),
    u.disk_transfer5 h6 (i := 4) (by decide) (by decide) (fun l hl => (ht l hl).2)⟩

end

end QS.ClockCurve.Curve
