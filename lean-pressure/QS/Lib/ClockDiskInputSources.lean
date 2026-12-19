module

public import QS.Lib.ClockDiskInputJets
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Ring

/-! Source terms for degree five, extending PressureQuarticSources.

The combined profile through degree five has the same formula as
at four. Include the fifth strengths in the inverse, and the full
quartic radial solution and angular profile in the transverse rows.
The coefficients of the pressure slope and of the mean are included
even where the angular derivative later kills their contributions. -/

@[expose] public section

namespace QS.PressurePlace.Quintic

open PressureInput PressureQuartic Cert Quartic

noncomputable section

def angular5 (n : ℕ) : OTab :=
  addO (addO (cO params5.I₂) (mulO n (cO params5.I₄) qO))
    (mulO n (cO (var 60)) (powO n qO 2))

def slope5 : OTab :=
  addO (addO (cO params5.pp) (mulO 4 (cO params5.pp2) qO))
    (mulO 4 (cO (var 65)) (powO 4 qO 2))

def mean4O (s : OTab) : OTab :=
  mulO B (cstO 8 [(1, 0)]) (addO (addO (mulO B (cO [(3, 0)]) (coeffO 4 0 s))
    (coeffO 2 2 s)) (mulO B (cO [(3, 0)]) (coeffO 0 4 s)))

def centered4 : OTab :=
  let s := density4O 4 profiles5
  mulO 4 slope5 (subO (subO (subO s oneO) (mulO 4 (mean2O s) qO))
    (mulO 4 (mean4O s) (powO 4 qO 2)))

def invAngular4 (f : OTab) : OTab :=
  let r (i : ℕ) := RO (hcO i f)
  subO (subO (subO (negO (r 1)) (mulO 4 (cstO 4 [(1, 0)]) (r 2)))
    (mulO 4 (cstO 9 [(1, 0)]) (addO (mulO 4 (cO ten) (r 3)) (RO (RO (r 3))))))
    (mulO 4 (cstO 64 [(1, 0)]) (addO (mulO 4 (cO [(20, 0)]) (r 4)) (RO (RO (r 4)))))

def particular4 : OTab :=
  mulO 4 (subO (cO params5.ni) (mulO 4 (cO params5.jn) qO)) (invAngular4 centered4)

def waves4 : OTab :=
  sumO (fun i => transGQ (fun m => var (59 + m)) (fun m => var (60 + m)) 4 (1 + i)) 4

def waves (j : ℕ) : OTab := if j = 4 then waves4 else trans4O profiles5 j

def radial5 : OTab := addO particular4 (sumO (fun i => waves (1 + i)) 4)

def inputs5 : Ins := { wideInputs with
  rs := wideInputs.rs ++ jetRates
  cs := wideInputs.cs ++ jetConsts
  density := density4O 5 profiles5
  longitudinal := subO (combined4O 5 profiles5) (mulO 5 (mulO 5 (speedO 5 params5) qO) (angular5 5))
  radial := radial5
  angular := angular5 4
  speed := speedO 5 params5 }

variable {d : PressureData} {J : Set ℝ} {n : ℕ}

theorem rep_strength5 :
    Rep (jets d) J n (Pressure.strength d.profiles) (strengthO n params5) := by
  refine rep_add (rep_add rep_one rep_u) (rep_sum_Icc _ (strengthG n params5) 2 3 ?_)
  intro i hi
  unfold strengthG
  cases hb : Nat.ble (2 + i) n
  · have hm := lt_of_ble_false hb
    refine rep_lowZero (lowZero_finset_sum _ _ fun j hj => ?_) hm
    have := lowZero_monomial (d.profiles.b (2 + i - j) j) (2 + i - j) j
    rw [Finset.mem_range] at hj
    rwa [show 2 + i - j + j = 2 + i by omega] at this
  · have hm := Nat.le_of_ble_eq_true hb
    refine rep_sum_range _ _ _ fun j hj => ?_
    exact rep_mul (rep_mul (rep_c (strength_coeff (by omega) (by omega))) (rep_pow rep_u _))
      (rep_pow rep_v _)

theorem rep_inv5 (hn : n ≤ 5) :
    Rep (jets d) J n (Pressure.invStrengthSq d.profiles) (invO n params5) := by
  refine rep_through_low (rep_sum_range _ _ _ fun a _ => ?_) hn
  refine rep_mul (rep_axial fun l _ => ?_) (rep_pow (rep_sub rep_strength5 rep_one) a)
  simp [val, mono_zero]

theorem rep_combined5 :
    Rep (jets d) J 5 (Pressure.combined d.profiles) (combined4O 5 profiles5) := by
  have hQ := profiles5_ok (d := d) (J := J)
  have h4 : Rep (jets d) J 5 (Pressure.scalar (1 / 4)) (cstO 4 [(1, 0)]) :=
    rep_axial fun l _ => by rw [val_one]; norm_num
  refine rep_add (rep_add (rep_h2' hQ (by decide)) (rep_mul (rep_mul h4 (rep_sub (rep_c hQ.c4)
    (rep_mul (rep_c hQ.P.pp) (rep_mu2 hQ (by decide))))) (rep_pow (rep_q (by decide)) 2)))
    (rep_lowZero ?_ (show 5 < 2 * 3 by decide))
  exact (lowZero_q.pow 3).mul_left _

theorem rep_angular5 (hn : n ≤ B) :
    Rep (jets d) J n (Pressure.angular d.profiles) (angular5 n) := by
  have hp := params5_ok (d := d) (J := J)
  exact rep_add (rep_add (rep_c hp.I₂) (rep_mul (rep_c hp.I₄) (rep_q hn)))
    (rep_mul (rep_c fun l _ => (val_var (jets d) l 60).symm) (rep_pow (rep_q hn) 2))

theorem rep_slope5 : Rep (jets d) J 4 (Pressure.pressureSlope d.profiles) slope5 := by
  have hp := params5_ok (d := d) (J := J)
  exact rep_add (rep_add (rep_c hp.pp) (rep_mul (rep_c hp.pp2) (rep_q (by decide))))
    (rep_mul (rep_c fun l _ => (val_var (jets d) l 65).symm) (rep_pow (rep_q (by decide)) 2))

theorem rep_mean4 {s : Pressure.Poly} {t : OTab} (h : Rep (jets d) J 4 s t) :
    Rep (jets d) J 4 (Pressure.mean₄ s) (mean4O t) := by
  have h3 : Rep (jets d) J B (3 : Pressure.Poly) (cO [(3, 0)]) := by
    have e : (3 : Pressure.Poly) = Pressure.axial (fun _ => (3 : ℝ)) := by
      rw [Pressure.axial]; exact (map_ofNat MvPolynomial.C 3).symm
    rw [e]
    exact rep_axial fun l _ => by simp [val, mono_zero]
  have h8 : Rep (jets d) J B (Pressure.scalar (1 / 8)) (cstO 8 [(1, 0)]) :=
    rep_axial fun l _ => by rw [val_one]; norm_num
  exact (rep_mul h8 (rep_add (rep_add (rep_mul h3 (rep_coeff h (by decide)))
    (rep_coeff h (by decide))) (rep_mul h3 (rep_coeff h (by decide))))).mono (by decide)

theorem rep_centered4 :
    Rep (jets d) J 4 (Pressure.pressureSlope d.profiles * (Pressure.density d.profiles - 1 -
      Pressure.mean₂ (Pressure.density d.profiles) * Pressure.q -
      Pressure.mean₄ (Pressure.density d.profiles) * Pressure.q ^ 2)) centered4 := by
  have h := rep_density4 (profiles5_ok (d := d) (J := J)) le_rfl
  exact rep_mul rep_slope5 (rep_sub (rep_sub (rep_sub h rep_one)
    (rep_mul (rep_mean2 (h.mono (by decide)) (by decide)) (rep_q (by decide))))
    (rep_mul (rep_mean4 h) (rep_pow (rep_q (by decide)) 2)))

theorem rep_invAngular4 {f : Pressure.Poly} {t : OTab} (h : Rep (jets d) J 4 f t) :
    Rep (jets d) J 4 (Pressure.angularInverse f) (invAngular4 t) := by
  have h20 : Rep (jets d) J 4 (20 : Pressure.Poly) (cO [(20, 0)]) := by
    have e : (20 : Pressure.Poly) = Pressure.axial (fun _ => (20 : ℝ)) := by
      rw [Pressure.axial]; exact (map_ofNat MvPolynomial.C 20).symm
    rw [e]
    exact rep_axial fun l _ => by simp [val, mono_zero]
  have s4 : Rep (jets d) J 4 (Pressure.scalar (1 / 4)) (cstO 4 [(1, 0)]) :=
    rep_axial fun l _ => by rw [val_one]; norm_num
  have s9 : Rep (jets d) J 4 (Pressure.scalar (1 / 9)) (cstO 9 [(1, 0)]) :=
    rep_axial fun l _ => by rw [val_one]; norm_num
  have s64 : Rep (jets d) J 4 (Pressure.scalar (1 / 64)) (cstO 64 [(1, 0)]) :=
    rep_axial fun l _ => by rw [val_one]; norm_num
  have r3 := rep_R (rep_hc (n' := 4) h (m := 3) (by decide))
  have r4 := rep_R (rep_hc (n' := 4) h (m := 4) le_rfl)
  exact rep_sub (rep_sub (rep_sub (rep_neg (rep_R (rep_hc h (by decide))))
    (rep_mul s4 (rep_R (rep_hc h (by decide)))))
    (rep_mul s9 (rep_add (rep_mul rep_ten r3) (rep_R (rep_R r3)))))
    (rep_mul s64 (rep_add (rep_mul h20 r4) (rep_R (rep_R r4))))

theorem rep_particular4 : Rep (jets d) J 4 (Pressure.particular d.profiles) particular4 := by
  have hp := params5_ok (d := d) (J := J)
  exact rep_through_low (rep_mul (rep_sub (rep_c hp.ni) (rep_mul (rep_c hp.jn)
    (rep_q (by decide)))) (rep_invAngular4 rep_centered4)) le_rfl

theorem rep_waves4 : Rep (jets d) J B (Pressure.transported d.modes 4) waves4 := by
  unfold Pressure.transported waves4
  refine rep_sum_Icc _ _ 1 3 fun i hi => rep_transGQ 4 (1 + i) fun hp => ?_
  interval_cases i
  · exact absurd hp (by decide)
  · exact ⟨fun l _ => (val_var (jets d) l 61).symm, fun l _ => (val_var (jets d) l 62).symm⟩
  · exact absurd hp (by decide)
  · exact ⟨fun l _ => (val_var (jets d) l 63).symm, fun l _ => (val_var (jets d) l 64).symm⟩

theorem rep_waves (j : ℕ) (hj : 1 ≤ j) (hj' : j ≤ 4) :
    Rep (jets d) J 4 (Pressure.transported d.modes j) (waves j) := by
  have hQ := profiles5_ok (d := d) (J := J)
  unfold waves trans4O
  split_ifs with h4 h2 h3
  · subst j; exact rep_waves4.mono (by decide)
  · exact rep_trans_le2 hQ j hj h2 (by decide)
  · subst j; exact (rep_trans3 hQ).mono (by decide)
  · omega

theorem rep_radial5 : Rep (jets d) J 4 (Pressure.radial d) radial5 :=
  rep_add rep_particular4 (rep_sum_Icc _ waves 1 3 fun _ _ => rep_waves _ (by omega) (by omega))

theorem inputs5_ok (h : d.RegularOn J) (hr : d.RatesOn J) : InsOk (jets d) J d 5 inputs5 := by
  have hi := inputs4_ok h hr
  have hsp := rep_speed (params5_ok (d := d) (J := J)) (show 5 ≤ B by decide)
  exact ⟨by decide, env5 h hr, hi.k, hi.τ, hi.σ, hi.ki, hi.k2i, hi.nk,
    rep_through_low (rep_mul (rep_inv5 le_rfl) rep_combined5) le_rfl,
    rep_through_low (rep_sub rep_combined5 (rep_mul (rep_mul hsp (rep_q (by decide)))
      (rep_angular5 (by decide)))) (by decide), rep_radial5, rep_angular5 (by decide), hsp⟩

end

end QS.PressurePlace.Quintic
