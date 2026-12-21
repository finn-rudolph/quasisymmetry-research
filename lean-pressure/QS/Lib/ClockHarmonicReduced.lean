module

public import QS.Lib.ClockHarmonicTrim
import QS.Lib.ParticularPlaceEval
import Mathlib.Tactic.Ring

/-! The matched Q₅ row. Use the same pressure recurrence and free
coefficient at each degree. Discard multiples of slots with zero series
before differentiating for the free coefficient and again after solving
it. Each representative agrees to all orders at the center. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Harmonic.Fifth

open PressureInput PressureRowModel Cert ActiveClock Pressure
open scoped ContDiff

noncomputable section

def solvedAt : ℕ → TTab
  | 0 => ⟨zeroO,zeroO,zeroO⟩
  | 1 => leadingO full
  | m + 2 =>
    let b := trimT (bfO (m + 2) full (m + 2) (solvedAt (m + 1)))
    trimT (advT (m + 2) full (m + 2) b)

def reduced : OTab := trim (terminalO 5 full (solvedAt 5) 5)

theorem solvedAt_rep {x : ℕ → ℝ → ℝ} {d : PressureData} {J : Set ℝ} {s : ℝ} {τ : ℝ → ℝ}
    (h : TauChange d s τ) (hi : InsOk x J (replaceTau d τ) 5 full)
    (hx : ∀ i, ContDiffAt ℝ ∞ (x i) s) (hz : ∀ i ∈ slots, taylorAt (x i) s = 0) :
    ∀ m, m ≤ 5 → ∃ Y, SameTriple s (shape d m) Y ∧ RepT x J PressureInput.B Y (solvedAt m)
  | 0, _ => ⟨_,h.shape_eq 0,rep_zero,rep_zero,rep_zero⟩
  | 1, _ => ⟨_,h.shape_eq 1,rep_leading hi⟩
  | m + 2, hm => by
    obtain ⟨Y,hy,hr⟩ := solvedAt_rep h hi hx hz (m + 1) (by omega)
    have hi' := hi.mono (by omega) hm
    have hb : m + 2 + 2 ≤ PressureInput.B := by unfold PressureInput.B; omega
    obtain ⟨Z,hz',hr'⟩ := trim_triple hx hz (h.before_eq hy (m + 2))
      (rep_bf hi' hr le_rfl (by omega) hb)
    let W := {Z with L := Z.L + axial (free (replaceTau d τ) (m + 2) Z) * Pressure.u ^ (m + 2)}
    have hw : SameTriple s (advance d (m + 2) (shape d (m + 1))) W :=
      ⟨hz'.N, hz'.L.add ((SamePoly.axial_eq (h.free_eq hz' (by omega))).mul
        (SamePoly.of_smooth (pow_mem disk_u (m + 2)))), hz'.T⟩
    have ht := rep_terminal hi' (hr'.mono (by omega)) le_rfl (by omega)
    rw [shape,solvedAt]
    apply trim_triple hx hz hw
    exact ⟨hr'.1, rep_add hr'.2.1 (rep_mul (rep_free hi' ht (by omega) (by omega))
      (rep_pow rep_u (m + 2))), hr'.2.2⟩

variable {u : Curve} {U : ℂ}

theorem slots_zero (hc : u.Conic (slope true)) (h : Fits u U true) :
    ∀ i ∈ slots, taylorAt (eleven (replaceTau u.d (corrected u.d)) i) u.s = 0 := by
  have he : (slots.all fun i => Nat.blt i 68 && (more i).ok && (more i).terms.isEmpty) = true :=
    by decide +kernel
  intro i hi
  obtain ⟨hi,hz⟩ := Bool.and_eq_true_iff.mp (List.all_eq_true.mp he i hi)
  obtain ⟨hi,hok⟩ := Bool.and_eq_true_iff.mp hi
  have hp := more_ok hc h i (Nat.blt_eq.mp hi) hok
  rw [Packed.val,List.isEmpty_iff.mp hz,eval_nil] at hp
  exact hp.symm

theorem reduced_rep (hc : u.Conic (slope true)) (h : Fits u U true) :
    ∃ g, SamePoly u.s (terminal u.d (shape u.d 5) 5) g ∧
      Rep (eleven (replaceTau u.d (corrected u.d))) u.J 5 g reduced := by
  have hr := corrected_regular u.hr
  have ht := corrected_same u.hr u.hs u.rows
  have hi := full_ok hr (ratesOn_of_riccatiOn hr (corrected_riccati u.d u.J))
  have hx := fun i => (smooth hr i).contDiffAt (u.hr.isOpen.mem_nhds u.hs)
  have hz := slots_zero hc h
  obtain ⟨Y,hy,hr⟩ := solvedAt_rep ht hi hx hz 5 le_rfl
  exact trim_rep hx hz (ht.terminal_eq hy 5)
    (rep_terminal hi (hr.mono (by decide)) le_rfl (by decide))

private theorem by_rep (h6 : u.lvl = 4) (hcon : u.Conic (slope true)) (h : Fits u U true) {t : OTab}
    {g : Poly} (hg : SamePoly u.s (terminal u.d (shape u.d 5) 5) g)
    (ht : Rep (eleven (replaceTau u.d (corrected u.d))) u.J 5 g t) :
    Packed.Gives (point u U) (value t) 0 := by
  rcases t with _|⟨N,T⟩
  · intro h'; cases h'
  let d := replaceTau u.d (corrected u.d)
  have hc := corrected_regular u.hr
  have he : ∀ l ∈ u.J, val (eleven d) l (lookT T 4 0) = (N : ℝ) * coeff g 4 0 l := by
    rw [Rep] at ht
    intro l hl
    have hh := ht l hl 4 0 (by decide)
    rw [coeff_tpoly,MvPolynomial.coeff_C_mul,coeff_evl] at hh
    exact hh.symm
  have ht' := u.transfer_omitted (p := lookT T 4 0) (f := Pressure.C u.d 5 0)
    (smooth hc) he (hg (key 4 0))
  have hz := ((u.rows_six h6).2 5 (by decide) le_rfl).1
  have hq : Q u.d 5 = fun l => (4*u.d.profiles.n) * Pressure.C u.d 5 0 l := by
    funext l; unfold Q; push_cast; ring
  rw [hq,taylor_const_mul,Complex.ofReal_mul,Complex.ofReal_ofNat,map_mul,map_ofNat] at hz
  have hp : Packed.Gives (point u U) (put more 68 (lookT T 4 0))
      (eval (fun i => taylorAt (eleven d i) u.s) (lookT T 4 0)) :=
    put_ok (more_ok hcon h) _
  have ho := ((Packed.num (point u U) 4).mul (nu_ok u U)).mul hp
  rw [ht',Int.cast_ofNat,mul_left_comm,show 4*c u.n *
    taylorAt (Pressure.C u.d 5 0) u.s = 0 from hz,mul_zero] at ho
  exact ho

theorem reduced_gives (h6 : u.lvl = 4) (hc : u.Conic (slope true)) (h : Fits u U true) :
    Packed.Gives (point u U) (value reduced) 0 := by
  obtain ⟨g,hg,hr⟩ := reduced_rep hc h
  exact by_rep h6 hc h hg hr

end
end QS.ClockCurve.Curve.Harmonic.Fifth
