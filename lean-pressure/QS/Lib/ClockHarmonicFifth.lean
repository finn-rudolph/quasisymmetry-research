module

public import QS.Lib.ClockHarmonicRows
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

def extra : List (ℕ × CPoly) :=
  [(61, shiftP (-2) 0 (mulPair (var 2) (var 62))),
   (62, shiftP 2 0 (mulPair (var 2) (var 61))),
   (63, shiftP (-4) 0 (mulPair (var 2) (var 64))),
   (64, shiftP 4 0 (mulPair (var 2) (var 63)))]

def full : Ins := { inputs5 with rs := inputs5.rs ++ extra }

def tab : OTab := terminalO 5 full (advT 5 inputs5 5 before5) 5

variable {d : PressureData} {J : Set ℝ}

theorem full_ok (h : d.RegularOn J) (hr : d.RatesOn J) : InsOk (jets d) J d 5 full := by
  have hi := inputs5_ok h hr
  refine { hi with env := ⟨h.isOpen,smooth_jets h,?_,hi.env.consts,hi.env.guards⟩ }
  intro e he l hl
  rcases List.mem_append.mp he with he | he
  · exact hi.env.rates _ he _ hl
  have h₂ := (h.modes 4 2 le_rfl (by unfold TransportPairs.slot; decide)).2.2 l hl
  have h₄ := (h.modes 4 4 le_rfl (by unfold TransportPairs.slot; decide)).2.2 l hl
  simp only [extra,List.mem_cons,List.not_mem_nil,or_false] at he
  rcases he with rfl|rfl|rfl|rfl <;>
    rw [val_shiftP,val_mulPair _ _ (by decide) (by decide),val_var,val_var]
  · simpa only [mul_assoc,Nat.cast_ofNat,Int.cast_neg,Int.cast_ofNat] using! h₂.1
  · simpa only [mul_assoc,Nat.cast_ofNat,Int.cast_ofNat] using! h₂.2
  · simpa only [mul_assoc,Nat.cast_ofNat,Int.cast_neg,Int.cast_ofNat] using! h₄.1
  · simpa only [mul_assoc,Nat.cast_ofNat,Int.cast_ofNat] using! h₄.2

theorem rep (hs : supportF = true) (h : d.RegularOn J) (hr : d.RatesOn J) :
    Rep (jets d) J 5 (Pressure.terminal d (Pressure.shape d 5) 5) tab := by
  have hi := inputs5_ok h hr
  have hX : RepT (jets d) J PressureInput.B (Pressure.shape d 5) (advT 5 inputs5 5 before5) :=
    rep_adv hi (solved_jets checked_long checked_jac hs h hr) le_rfl (by decide) (by decide)
  exact rep_terminal (full_ok h hr) (hX.mono (by decide)) le_rfl (by decide)

theorem read_entry {N : ℕ} {T : Table}
    (ht : Rep (jets d) J 5 (Pressure.terminal d (Pressure.shape d 5) 5) (some (N,T)))
    {l : ℝ} (hl : l ∈ J) :
    val (jets d) l (lookT T 4 0) = (N : ℝ) * Pressure.C d 5 0 l := by
  rw [Rep] at ht
  have he := ht l hl 4 0 (by decide)
  rw [coeff_tpoly,MvPolynomial.coeff_C_mul,coeff_evl] at he
  exact he.symm

def value : OTab → Packed
  | none => ⟨[],false⟩
  | some (_,T) => Packed.times (Packed.times (Packed.const 4) nu)
      (packed true 66 (lookT T 4 0))

def denom : OTab → ℕ
  | none => 0
  | some (N,_) => N

variable {u : Curve} {U : ℂ}

theorem source (h : Fits u U true) {t : OTab}
    (ht : ∀ {d : PressureData} {J : Set ℝ}, d.RegularOn J → d.RatesOn J →
      Rep (jets d) J 5 (Pressure.terminal d (Pressure.shape d 5) 5) t) :
    Packed.Gives (point u U) (value t) 0 := by
  cases t with
  | none => intro h'; cases h'
  | some t =>
    obtain ⟨N,T⟩ := t
    let d := replaceTau u.d (corrected u.d)
    have hc := corrected_regular u.hr
    have hr := ratesOn_of_riccatiOn hc (corrected_riccati u.d u.J)
    have he : ∀ l ∈ u.J, val (jets d) l (lookT T 4 0) =
        (N : ℝ) * Pressure.C d 5 0 l := fun _ hl => read_entry (ht hc hr) hl
    have ht' := u.transfer_omitted (p := lookT T 4 0) (smooth_jets hc) he
      ((corrected_same u.hr u.hs u.rows).C_eq 5 0)
    rw [← u.diskVars10_corrected] at ht'
    have hz := (u.rows.2 5 (by decide) le_rfl).1
    have hq : Pressure.Q u.d 5 = fun l => (4*u.d.profiles.n) * Pressure.C u.d 5 0 l := by
      funext l; unfold Pressure.Q; push_cast; ring
    rw [hq,taylor_const_mul,Complex.ofReal_mul,Complex.ofReal_ofNat,map_mul,
      map_ofNat] at hz
    have hp : Packed.Gives (point u U) (packed true 66 (lookT T 4 0))
        (eval u.diskVars10 (lookT T 4 0)) := put_ok h _
    have ho := ((Packed.num (point u U) 4).mul (nu_ok u U)).mul hp
    rw [ht',Int.cast_ofNat,mul_left_comm,show 4*c u.n *
      Pressure.taylorAt (Pressure.C u.d 5 0) u.s = 0 from hz,mul_zero] at ho
    exact ho

theorem gives (h : Fits u U true) (hs : supportF = true) :
    Packed.Gives (point u U) (value tab) 0 :=
  source h (rep hs)

end
end QS.ClockCurve.Curve.Harmonic.Fifth
