module

public import QS.Proofs.QuarticRigidityInputs
import Mathlib.Algebra.MvPolynomial.CommRing
import Mathlib.Tactic.Ring

/-! The particular input for P6. Degree five needs the degree-five
strength and the degree-four radial and angular coefficients. -/

@[expose] public section

namespace QS.Quartic.Ellipse

open QS.Cert Tables PressureInput PressureQuartic

noncomputable section

def angle5 (n a : ℕ) : OTab :=
  addO (addO (cO (data a).P.I₂) (mulO n (cO (data a).P.I₄) qO))
    (mulO n (cO (atom 7)) (powO n qO 2))

def slope5 (a : ℕ) : OTab :=
  addO (addO (cO (data a).P.pp) (mulO 4 (cO (data a).P.pp2) qO))
    (mulO 4 (cO (atom 8)) (powO 4 qO 2))

def long5 (a : ℕ) : OTab :=
  subO (combined4O 5 (data a)) (mulO 5 (mulO 5 (speedO 5 (data a).P) qO) (angle5 5 a))

def mean4 (s : OTab) : OTab :=
  mulO 4 (cstO 8 [(1,0)])
    (addO (addO (mulO 4 (cO [(3,0)]) (coeffO 4 0 s)) (coeffO 2 2 s))
      (mulO 4 (cO [(3,0)]) (coeffO 0 4 s)))

def centered (a : ℕ) : OTab :=
  let s := density4O 4 (data a)
  mulO 4 (slope5 a) (subO (subO (subO s oneO) (mulO 4 (mean2O (density4O 2 (data a))) qO))
    (mulO 4 (mean4 s) (powO 4 qO 2)))

def ang4 (f : OTab) : OTab :=
  subO (subO (subO (negO (RO (hcO 1 f))) (mulO 4 (cstO 4 [(1,0)]) (RO (hcO 2 f))))
    (mulO 4 (cstO 9 [(1,0)]) (addO (mulO 4 (cO ten) (RO (hcO 3 f))) (RO (RO (RO (hcO 3 f)))))))
    (mulO 4 (cstO 64 [(1,0)]) (addO (mulO 4 (cO [(20,0)]) (RO (hcO 4 f))) (RO (RO (RO (hcO 4 f))))))

def harm (j : ℕ) := sumO (fun i => transGQ (fun _ => []) (fun _ => []) j (1+i)) j

def rad5 (a : ℕ) : OTab :=
  addO (mulO 4 (prefactor 4 a) (ang4 (centered a))) (sumO (fun i => harm (1+i)) 4)

def fifth (a : ℕ) : Ins :=
  { input a 5 with longitudinal := long5 a, radial := rad5 a, angular := angle5 4 a }

variable {d : PressureData} {J : Set ℝ} {a n : ℕ} {A w l₀ : ℝ} {x : ℕ → ℝ → ℝ}

theorem strength_group (d : PressureData) (A w : ℝ) (m : ℕ) (hm : m ≤ 5) :
    Rep (vars d A w) J 5 (∑ j ∈ Finset.range (m+1),
      Pressure.scalar (d.profiles.b (m-j) j) * Pressure.u ^ (m-j) * Pressure.v ^ j)
      (strengthG 5 (data a).P m) := by
  unfold strengthG
  rw [Nat.ble_eq_true_of_le hm]
  refine rep_sum_range _ _ _ fun j hj => ?_
  exact rep_mul (rep_mul (rep_c fun l _ => b_value d A w _ _ (by omega) l) (rep_pow rep_u _))
    (rep_pow rep_v _)

theorem inv5 (d : PressureData) (A w : ℝ) :
    Rep (vars d A w) J 5 (Pressure.invStrengthSq d.profiles) (invO 5 (data a).P) := by
  have hs : Rep (vars d A w) J 5 (Pressure.strength d.profiles) (strengthO 5 (data a).P) :=
    rep_add (rep_add rep_one rep_u)
      (rep_sum_Icc _ (strengthG 5 (data a).P) 2 3 fun _ _ => strength_group d A w _ (by omega))
  refine rep_through_low (rep_sum_range _ _ _ fun i _ => ?_) le_rfl
  refine rep_mul (rep_axial fun l _ => ?_) (rep_pow (rep_sub hs rep_one) i)
  simp [val, mono_zero]

theorem combined5 (h : ConicInput d J a A w l₀) :
    Rep (vars d A w) J 5 (Pressure.combined d.profiles) (combined4O 5 (data a)) := by
  have hi := data_ok h
  have hq : Rep (vars d A w) J 5 Pressure.q qO := rep_q (by decide)
  have h4 : Rep (vars d A w) J 5 (Pressure.scalar (1/4)) (cstO 4 [(1,0)]) :=
    rep_axial fun l _ => by rw [val_one]; norm_num
  exact rep_add (rep_add (rep_h2' hi (by decide)) (rep_mul (rep_mul h4 (rep_sub (rep_c hi.c4)
    (rep_mul (rep_c hi.P.pp) (rep_mu2 hi (by decide))))) (rep_pow hq 2)))
    (rep_lowZero ((lowZero_q.pow 3).mul_left _) (by decide))

theorem rep_angle5 (h : ConicInput d J a A w l₀) (hn : n ≤ B) :
    Rep (vars d A w) J n (Pressure.angular d.profiles) (angle5 n a) := by
  have hi := (data_ok h).P
  exact rep_add (rep_add (rep_c hi.I₂) (rep_mul (rep_c hi.I₄) (rep_q hn)))
    (rep_mul (rep_c fun l _ => by rw [val_atom]; rfl) (rep_pow (rep_q hn) 2))

theorem rep_slope5 (h : ConicInput d J a A w l₀) :
    Rep (vars d A w) J 4 (Pressure.pressureSlope d.profiles) (slope5 a) := by
  have hi := (data_ok h).P
  exact rep_add (rep_add (rep_c hi.pp) (rep_mul (rep_c hi.pp2) (rep_q (by decide))))
    (rep_mul (rep_c fun l _ => by rw [val_atom]; rfl) (rep_pow (rep_q (by decide)) 2))

theorem rep_three : Rep x J 4 (3 : Pressure.Poly) (cO [(3,0)]) := by
  have e : (3 : Pressure.Poly) = Pressure.axial (fun _ => (3 : ℝ)) := (map_ofNat MvPolynomial.C 3).symm
  rw [e]
  exact rep_axial fun l _ => by simp [val, mono_zero]

theorem rep_twenty : Rep x J 4 (20 : Pressure.Poly) (cO [(20,0)]) := by
  have e : (20 : Pressure.Poly) = Pressure.axial (fun _ => (20 : ℝ)) := (map_ofNat MvPolynomial.C 20).symm
  rw [e]
  exact rep_axial fun l _ => by simp [val, mono_zero]

theorem rep_mean4 {s : Pressure.Poly} {t : OTab} (hs : Rep x J 4 s t) :
    Rep x J 4 (Pressure.mean₄ s) (mean4 t) := by
  have h8 : Rep x J 4 (Pressure.scalar (1/8)) (cstO 8 [(1,0)]) :=
    rep_axial fun l _ => by rw [val_one]; norm_num
  exact rep_mul h8 (rep_add (rep_add (rep_mul rep_three (rep_coeff hs (by decide)))
    (rep_coeff hs (by decide))) (rep_mul rep_three (rep_coeff hs (by decide))))

theorem rep_centered (h : ConicInput d J a A w l₀) :
    Rep (vars d A w) J 4 (Pressure.pressureSlope d.profiles * (Pressure.density d.profiles - 1 -
      Pressure.mean₂ (Pressure.density d.profiles) * Pressure.q -
      Pressure.mean₄ (Pressure.density d.profiles) * Pressure.q ^ 2)) (centered a) := by
  have hi := data_ok h
  dsimp only [centered]
  have hs := rep_density4 hi (n := 4) le_rfl
  have hq : Rep (vars d A w) J 4 Pressure.q qO := rep_q (by decide)
  exact rep_mul (rep_slope5 h) (rep_sub (rep_sub (rep_sub hs rep_one)
    (rep_mul (rep_mean2 (rep_density4 hi (by decide)) (by decide)) hq))
    (rep_mul (rep_mean4 hs) (rep_pow hq 2)))
theorem rep_ang4 {s : Pressure.Poly} {t : OTab} (hs : Rep x J 4 s t) :
    Rep x J 4 (Pressure.angularInverse s) (ang4 t) := by
  have h4 : Rep x J 4 (Pressure.scalar (1/4)) (cstO 4 [(1,0)]) :=
    rep_axial fun l _ => by rw [val_one]; norm_num
  have h9 : Rep x J 4 (Pressure.scalar (1/9)) (cstO 9 [(1,0)]) :=
    rep_axial fun l _ => by rw [val_one]; norm_num
  have h64 : Rep x J 4 (Pressure.scalar (1/64)) (cstO 64 [(1,0)]) :=
    rep_axial fun l _ => by rw [val_one]; norm_num
  have r3 := rep_R (rep_hc (n' := 4) hs (m := 3) (by decide))
  have r4 := rep_R (rep_hc (n' := 4) hs (m := 4) le_rfl)
  exact rep_sub (rep_sub (rep_sub (rep_neg (rep_R (rep_hc hs (by decide))))
    (rep_mul h4 (rep_R (rep_hc hs (by decide)))))
    (rep_mul h9 (rep_add (rep_mul rep_ten r3) (rep_R (rep_R r3)))))
    (rep_mul h64 (rep_add (rep_mul rep_twenty r4) (rep_R (rep_R r4))))

theorem rep_harm (h : ConicInput d J a A w l₀) (j : ℕ) (hj : j ≤ 3) :
    Rep (vars d A w) J 4 (Pressure.transported d.modes (1+j)) (harm (1+j)) := by
  have hj' : 1 + j = j + 1 := by omega
  rw [hj']
  unfold Pressure.transported harm
  rw [show Finset.Icc 1 (j+1) = Finset.Icc 1 (1+j) by rw [hj']]
  apply Rep.mono (n := B) _ (by decide)
  refine rep_sum_Icc (fun m => if (j+1) % 2 = m % 2 then Pressure.q ^ ((j+1-m) / 2) *
      (Pressure.axial (d.modes.a (j+1) m) * (Pressure.harmonic m).1 +
       Pressure.axial (d.modes.b (j+1) m) * (Pressure.harmonic m).2) else 0) (transGQ (fun _ => []) (fun _ => []) (j+1)) 1 j fun i hi =>
    rep_transGQ (j+1) (1+i) fun hp => ?_
  have hh := h.particular (j+1) (1+i) (by omega) ⟨by omega, by omega, hp⟩
  exact ⟨fun l hl => by simpa [val] using (hh l hl).1, fun l hl => by simpa [val] using (hh l hl).2⟩

theorem rep_rad5 (h : ConicInput d J a A w l₀) :
    Rep (vars d A w) J 4 (Pressure.radial d) (rad5 a) :=
  rep_add (rep_through_low (rep_mul (rep_prefactor h (by decide)) (rep_ang4 (rep_centered h)))
    le_rfl) (rep_sum_Icc _ harm 1 3 fun i hi => rep_harm h i (by omega))

theorem fifth_ok (h : ConicInput d J a A w l₀) :
    InsOk (vars d A w) J d 5 (fifth a) := by
  have h4 := input_ok h (n := 4) (by decide) le_rfl
  have hq := data_ok h
  refine ⟨by decide, env h, h4.k, h4.τ, h4.σ, h4.ki, h4.k2i, h4.nk, ?_, ?_, ?_, ?_, ?_⟩
  all_goals dsimp only [fifth, input]
  · exact rep_through_low (rep_mul (inv5 d A w) (combined5 h)) le_rfl
  · exact rep_through_low (rep_sub (combined5 h)
      (rep_mul (rep_mul (rep_speed hq.P (by decide)) (rep_q (by decide)))
        (rep_angle5 h (by decide)))) (by decide)
  · exact rep_rad5 h
  · exact rep_angle5 h (by decide)
  · exact rep_speed hq.P (by decide)

end

end QS.Quartic.Ellipse
