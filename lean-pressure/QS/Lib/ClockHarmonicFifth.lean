module

public import QS.Lib.ClockHarmonicEleven
import QS.Lib.ClockDiskInputLong
import QS.Lib.ClockDiskInputJac
import QS.Lib.ParticularPlaceEval
import Mathlib.Tactic.Ring

/-! The Q₅ input of A §4.2. Pairing after solving the fifth binormal
coefficient differentiates the new cosines. The table denominator is
left symbolic. Failure of any carry or support check yields no table
and fails the final comparison. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Harmonic.Fifth

open PressureInput PressureRowModel PressureQuartic Cert PressurePlace.Quartic
open PressurePlace.Quintic ActiveClock Filter Topology

noncomputable section

def solved := advT 5 inputs5 5 before5

def supported (t : TTab) : Bool :=
  withinTable 66 t.N && withinTable 66 t.L && withinTable 66 t.T

def finish (t : TTab) : OTab :=
  if supported t then terminalO 5 full t 5 else none

def tab : OTab := finish solved

variable {d : PressureData} {J : Set ℝ}

theorem lift (h : d.RegularOn J) (hr : d.RatesOn J) {t : TTab}
    (ht : RepT (jets d) J PressureInput.B (Pressure.shape d 5) t) :
    Rep (eleven d) J 5 (Pressure.terminal d (Pressure.shape d 5) 5) (finish t) := by
  unfold finish
  split
  · rename_i hs
    obtain ⟨hl,ht'⟩ := Bool.and_eq_true_iff.mp hs
    obtain ⟨hn,hl⟩ := Bool.and_eq_true_iff.mp hl
    have ha := agree d
    have hX : RepT (eleven d) J PressureInput.B (Pressure.shape d 5) t :=
      ⟨extend_rep ha ht.1 hn,extend_rep ha ht.2.1 hl,extend_rep ha ht.2.2 ht'⟩
    exact rep_terminal (full_ok h hr) (hX.mono (by decide)) le_rfl (by decide)
  · simp only [Rep]

theorem rep (hs : supportF = true) (h : d.RegularOn J) (hr : d.RatesOn J) :
    Rep (eleven d) J 5 (Pressure.terminal d (Pressure.shape d 5) 5) tab :=
  lift (t := solved) h hr
    (rep_adv (inputs5_ok h hr) (solved_jets checked_long checked_jac hs h hr)
      le_rfl (by decide) (by decide))

theorem read_entry {N : ℕ} {T : Table}
    (ht : Rep (eleven d) J 5 (Pressure.terminal d (Pressure.shape d 5) 5) (some (N,T)))
    {l : ℝ} (hl : l ∈ J) :
    val (eleven d) l (lookT T 4 0) = (N : ℝ) * Pressure.C d 5 0 l := by
  rw [Rep] at ht
  have he := ht l hl 4 0 (by decide)
  rw [coeff_tpoly,MvPolynomial.coeff_C_mul,coeff_evl] at he
  exact he.symm

def value : OTab → Packed
  | none => ⟨[],false⟩
  | some (_,T) => Packed.times (Packed.times (Packed.const 4) nu)
      (put more 68 (lookT T 4 0))

def denom : OTab → ℕ
  | none => 0
  | some (N,_) => N

variable {u : Curve} {U : ℂ}

theorem source (h6 : u.lvl = 4) (hcon : u.Conic (slope true)) (h : Fits u U true) {t : OTab}
    (ht : ∀ {d : PressureData} {J : Set ℝ}, d.RegularOn J → d.RatesOn J →
      Rep (eleven d) J 5 (Pressure.terminal d (Pressure.shape d 5) 5) t) :
    Packed.Gives (point u U) (value t) 0 := by
  cases t with
  | none => intro h'; cases h'
  | some t =>
    obtain ⟨N,T⟩ := t
    let d := replaceTau u.d (corrected u.d)
    have hc := corrected_regular u.hr
    have hr := ratesOn_of_riccatiOn hc (corrected_riccati u.d u.J)
    have he : ∀ l ∈ u.J, val (eleven d) l (lookT T 4 0) =
        (N : ℝ) * Pressure.C d 5 0 l := fun _ hl => read_entry (ht hc hr) hl
    have ht' := u.transfer_omitted (p := lookT T 4 0) (smooth hc) he
      ((corrected_same u.hr u.hs u.rows).C_eq 5 0)
    have hz := ((u.rows_six h6).2 5 (by decide) le_rfl).1
    have hq : Pressure.Q u.d 5 = fun l => (4*u.d.profiles.n) * Pressure.C u.d 5 0 l := by
      funext l; unfold Pressure.Q; push_cast; ring
    rw [hq,taylor_const_mul,Complex.ofReal_mul,Complex.ofReal_ofNat,map_mul,
      map_ofNat] at hz
    have hp : Packed.Gives (point u U) (put more 68 (lookT T 4 0))
        (eval (fun i => Pressure.taylorAt (eleven d i) u.s) (lookT T 4 0)) :=
      put_ok (more_ok hcon h) _
    have ho := ((Packed.num (point u U) 4).mul (nu_ok u U)).mul hp
    rw [ht',Int.cast_ofNat,mul_left_comm,show 4*c u.n *
      Pressure.taylorAt (Pressure.C u.d 5 0) u.s = 0 from hz,mul_zero] at ho
    exact ho

theorem gives (h6 : u.lvl = 4) (hcon : u.Conic (slope true)) (h : Fits u U true) (hs : supportF = true) :
    Packed.Gives (point u U) (value tab) 0 :=
  source h6 hcon h (rep hs)

end
end QS.ClockCurve.Curve.Harmonic.Fifth
