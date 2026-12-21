module

public import QS.Proofs.QuarticRigidityRecurrence
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! M279 prototype. Route (a) of the bridge for X313's full-speed ending: 19's frozen recursion (23's table
framework) on **substituted** inputs.

`RIns` replaces the profile-constant leaves of 23's conic input (`QS.Quartic.Ellipse.input 1 n`) by arbitrary
tables, e.g. `cstO N P` with the value P / N of X312's regular pivots (`swarm/M279/probe_gen.py`, variant P).
`RInsOk` says that every leaf represents its constant. The source tables below are 23's
(`PressureInputSources`, `PressureQuarticSources`, `QuarticRigidityInputs`) with those leaves, exactly as in the
probe files that the cluster request `bench` timed. Their soundness proofs are 23's, leaf for leaf.

Result: `inputR_ok`, `fifthR_ok`, and through 23's generic `step_ok` the shapes `twoR_ok` … `fiveR_ok` and the
terminals `terminal4R_ok`, `terminal5R_ok`. The probes P4 and P5 (cluster request `bench`: 52 s / 8.8 GiB and
442 s / 62 GiB) force exactly those terminals. The fifth-level strength leaves enter only at degree 5.

For X312's pivot values see `QS/Data/ProjectedBridgeInputs` and `QS/Proofs/ProjectedBridgeRg`. Open: the
pivot identities from 19's lower rows, and the kernel read-off of F, D, H, L₈₃ from the terminals. -/

@[expose] public section

namespace QS.Quartic.Ellipse.Bridge

open QS.Cert Tables PressureInput PressureQuartic

noncomputable section

/-- The substituted profile constants of the conic input. -/
structure RIns where
  b : ℕ → ℕ → OTab
  n : OTab
  j₂ : OTab
  j₄ : OTab
  I₂ : OTab
  I₄ : OTab
  pp : OTab
  pp2 : OTab
  c4 : OTab
  pre : OTab

/-- Each leaf represents its constant, at every degree. -/
structure RInsOk (x : ℕ → ℝ → ℝ) (J : Set ℝ) (d : PressureData) (R : RIns) : Prop where
  b : ∀ i j, 2 ≤ i + j → i + j ≤ 5 → ∀ k, Rep x J k (Pressure.scalar (d.profiles.b i j)) (R.b i j)
  n : ∀ k, Rep x J k (Pressure.scalar d.profiles.n) R.n
  j₂ : ∀ k, Rep x J k (Pressure.scalar d.profiles.j₂) R.j₂
  j₄ : ∀ k, Rep x J k (Pressure.scalar d.profiles.j₄) R.j₄
  I₂ : ∀ k, Rep x J k (Pressure.scalar d.profiles.I₂) R.I₂
  I₄ : ∀ k, Rep x J k (Pressure.scalar d.profiles.I₄) R.I₄
  pp : ∀ k, Rep x J k (Pressure.scalar d.profiles.pp) R.pp
  pp2 : ∀ k, Rep x J k (Pressure.scalar d.profiles.pp2) R.pp2
  c4 : ∀ k, Rep x J k (Pressure.scalar (2 * d.profiles.j₂ * d.profiles.I₂ - d.profiles.pp2)) R.c4
  pre : ∀ k, Rep x J k (Pressure.scalar (d.profiles.j₂ / d.profiles.n ^ 2)) R.pre

section Tables

variable (R : RIns)

def strengthGR (n m : ℕ) : OTab :=
  bif Nat.ble m n then
    sumO (fun j => mulO n (mulO n (R.b (m - j) j) (powO n uO (m - j))) (powO n vO j)) (m + 1)
  else zeroO

def strengthOR (n : ℕ) : OTab := addO (addO oneO uO) (sumO (fun i => strengthGR R n (2 + i)) (3 + 1))

def invOR (n : ℕ) : OTab :=
  sumO (fun a => mulO n (cstO 1 [((-1) ^ a * ((a : ℤ) + 1), 0)]) (powO n (subO (strengthOR R n) oneO) a)) 6

def h2OR (n : ℕ) : OTab := subO oneO (mulO n (mulO n (cstO 2 [(1, 0)]) R.pp) qO)

def mu2OR : OTab := mean2O (mulO 2 (invOR R 2) (h2OR R 2))

def combined4OR (n : ℕ) : OTab :=
  addO (addO (h2OR R n) (mulO n (mulO n (cstO 4 [(1, 0)]) (subO R.c4 (mulO n R.pp (mu2OR R))))
    (powO n qO 2))) zeroO

def density4OR (n : ℕ) : OTab := mulO n (invOR R n) (combined4OR R n)

def speedOR (n : ℕ) : OTab := addO (addO R.n (mulO n R.j₂ qO)) (mulO n R.j₄ (powO n qO 2))

def angularOR (n : ℕ) : OTab := addO (addO R.I₂ (mulO n R.I₄ qO)) zeroO

def longitudinal4OR (n : ℕ) : OTab :=
  subO (combined4OR R n) (mulO n (mulO n (speedOR R n) qO) (angularOR R n))

def slopeOR (n : ℕ) : OTab := addO (addO R.pp (mulO n R.pp2 qO)) zeroO

def densityOR (n : ℕ) : OTab := mulO n (invOR R n) (addO (addO (h2OR R n) zeroO) zeroO)

def f3OR : OTab :=
  mulO 3 (slopeOR R 3) (subO (subO (subO (densityOR R 3) oneO) (mulO 3 (mean2O (densityOR R 2)) qO)) zeroO)

def prefactorR (m : ℕ) : OTab := subO (cstO 1 (atom 3)) (mulO m R.pre qO)

def radialR : OTab :=
  addO (mulO 3 (prefactorR R 3) (angInv3O (f3OR R))) (sumO (fun i => trans4O (data 1) (1 + i)) 4)

/-- 23's full-speed input `input 1 n` with the substituted sources. -/
def inputR (n : ℕ) : Ins :=
  { input 1 n with
    density := density4OR R n
    longitudinal := longitudinal4OR R n
    radial := radialR R
    angular := angularOR R (n - 1)
    speed := speedOR R n }

def twoR := step 1 2 (inputR R 2) (leadingO (inputR R 2))
def threeR := step 1 3 (inputR R 3) (twoR R)
def fourR := step 1 4 (inputR R 4) (threeR R)

def angle5R (n : ℕ) : OTab :=
  addO (addO R.I₂ (mulO n R.I₄ qO)) (mulO n (cO (atom 7)) (powO n qO 2))

def slope5R : OTab := addO (addO R.pp (mulO 4 R.pp2 qO)) (mulO 4 (cO (atom 8)) (powO 4 qO 2))

def long5R : OTab := subO (combined4OR R 5) (mulO 5 (mulO 5 (speedOR R 5) qO) (angle5R R 5))

def centeredR : OTab :=
  let s := density4OR R 4
  mulO 4 (slope5R R) (subO (subO (subO s oneO) (mulO 4 (mean2O (density4OR R 2)) qO))
    (mulO 4 (mean4 s) (powO 4 qO 2)))

def rad5R : OTab := addO (mulO 4 (prefactorR R 4) (ang4 (centeredR R))) (sumO (fun i => harm (1 + i)) 4)

/-- 23's `fifth 1` with the substituted sources. -/
def fifthR : Ins :=
  { inputR R 5 with
    longitudinal := long5R R
    radial := rad5R R
    angular := angle5R R 4 }

def fiveR := step 1 5 (fifthR R) (fourR R)

end Tables

section Sound

variable {x : ℕ → ℝ → ℝ} {J : Set ℝ} {d : PressureData} {R : RIns} {n : ℕ}

theorem scalar_mul (a b : ℝ) : Pressure.scalar a * Pressure.scalar b = Pressure.scalar (a * b) := by
  simp only [Pressure.scalar, Pressure.axial, ← map_mul]
  rfl

theorem rep_strengthGR (hR : RInsOk x J d R) (hn : n ≤ 5) (m : ℕ) (hm2 : 2 ≤ m) :
    Rep x J n (∑ j ∈ Finset.range (m + 1),
      Pressure.scalar (d.profiles.b (m - j) j) * Pressure.u ^ (m - j) * Pressure.v ^ j)
      (strengthGR R n m) := by
  unfold strengthGR
  cases hb : Nat.ble m n
  · have hm : n < m := lt_of_ble_false hb
    refine rep_lowZero (lowZero_finset_sum _ _ fun j hj => ?_) hm
    have := lowZero_monomial (d.profiles.b (m - j) j) (m - j) j
    rw [Finset.mem_range] at hj
    rwa [show m - j + j = m by omega] at this
  · have hm : m ≤ n := Nat.le_of_ble_eq_true hb
    refine rep_sum_range _ _ _ fun j hj => ?_
    exact rep_mul (rep_mul (hR.b _ _ (by omega) (by omega) n) (rep_pow rep_u _)) (rep_pow rep_v _)

theorem rep_strengthOR (hR : RInsOk x J d R) (hn : n ≤ 5) :
    Rep x J n (Pressure.strength d.profiles) (strengthOR R n) :=
  rep_add (rep_add rep_one rep_u)
    (rep_sum_Icc _ (strengthGR R n) 2 3 fun _ _ => rep_strengthGR hR hn _ (by omega))

theorem rep_invOR (hR : RInsOk x J d R) (hn : n ≤ 5) :
    Rep x J n (Pressure.invStrengthSq d.profiles) (invOR R n) := by
  refine rep_through_low (rep_sum_range _ _ _ fun a _ => ?_) (by omega)
  refine rep_mul (rep_axial fun l _ => ?_) (rep_pow (rep_sub (rep_strengthOR hR hn) rep_one) a)
  simp [val, mono_zero]

theorem rep_h2OR (hR : RInsOk x J d R) (hn : n ≤ B) :
    Rep x J n (1 - Pressure.scalar (d.profiles.pp / 2) * Pressure.q) (h2OR R n) := by
  have h2 : Rep x J n (Pressure.scalar (1 / 2)) (cstO 2 [(1, 0)]) :=
    rep_axial fun l _ => by rw [val_one]; norm_num
  have e : Pressure.scalar (1 / 2) * Pressure.scalar d.profiles.pp = Pressure.scalar (d.profiles.pp / 2) := by
    rw [scalar_mul]; congr 1; ring
  exact rep_sub rep_one (rep_mul ((rep_mul h2 (hR.pp n)).congr e) (rep_q hn))

theorem rep_mu2R (hR : RInsOk x J d R) {k : ℕ} (hk : k ≤ B) :
    Rep x J k (Pressure.mean₂ (Pressure.invStrengthSq d.profiles *
      (1 - Pressure.scalar (d.profiles.pp / 2) * Pressure.q))) (mu2OR R) :=
  rep_mean2 (rep_mul (rep_invOR hR (by norm_num)) (rep_h2OR hR (by unfold B; norm_num))) hk

theorem rep_combined4R (hR : RInsOk x J d R) (hn : n ≤ 5) :
    Rep x J n (Pressure.combined d.profiles) (combined4OR R n) := by
  have hq : Rep x J n Pressure.q qO := rep_q (by unfold B; omega)
  have h4 : Rep x J n (Pressure.scalar (1 / 4)) (cstO 4 [(1, 0)]) :=
    rep_axial fun l _ => by rw [val_one]; norm_num
  refine rep_add (rep_add (rep_h2OR hR (by unfold B; omega)) (rep_mul (rep_mul h4 (rep_sub (hR.c4 n)
    (rep_mul (hR.pp n) (rep_mu2R hR (by unfold B; omega))))) (rep_pow hq 2)))
    (rep_lowZero ?_ (show n < 2 * 3 by omega))
  exact (lowZero_q.pow 3).mul_left _

theorem rep_density4R (hR : RInsOk x J d R) (hn : n ≤ 5) :
    Rep x J n (Pressure.density d.profiles) (density4OR R n) :=
  rep_through_low (rep_mul (rep_invOR hR hn) (rep_combined4R hR hn)) (by omega)

theorem rep_speedR (hR : RInsOk x J d R) (hn : n ≤ B) :
    Rep x J n (Pressure.speed d.profiles) (speedOR R n) :=
  rep_add (rep_add (hR.n n) (rep_mul (hR.j₂ n) (rep_q hn))) (rep_mul (hR.j₄ n) (rep_pow (rep_q hn) 2))

theorem rep_speed_q_angularR (hR : RInsOk x J d R) (hn : n ≤ 4) :
    Rep x J n (Pressure.speed d.profiles * Pressure.q * Pressure.angular d.profiles)
      (mulO n (mulO n (speedOR R n) qO) (angularOR R n)) := by
  have hq : Rep x J n Pressure.q qO := rep_q (by unfold B; omega)
  have ha : Rep x J n (Pressure.scalar d.profiles.I₂ + Pressure.scalar d.profiles.I₄ * Pressure.q + 0)
      (angularOR R n) := rep_add (rep_add (hR.I₂ n) (rep_mul (hR.I₄ n) hq)) rep_zero
  refine rep_of_lowZero_sub (m := 6) (rep_mul (rep_mul (rep_speedR hR (by unfold B; omega)) hq) ha) ?_
    (by omega)
  have e : Pressure.speed d.profiles * Pressure.q * Pressure.angular d.profiles -
      Pressure.speed d.profiles * Pressure.q *
        (Pressure.scalar d.profiles.I₂ + Pressure.scalar d.profiles.I₄ * Pressure.q + 0) =
      Pressure.q * (Pressure.speed d.profiles * Pressure.scalar d.profiles.I₆ * Pressure.q ^ 2) := by
    simp only [Pressure.angular]; ring
  rw [e]
  have h2 : LowZero 4 (Pressure.speed d.profiles * Pressure.scalar d.profiles.I₆ * Pressure.q ^ 2) :=
    (lowZero_q.pow 2).mul_left _
  simpa using lowZero_q.mul h2

theorem rep_longitudinal4R (hR : RInsOk x J d R) (hn : n ≤ 4) :
    Rep x J n (Pressure.longitudinal d.profiles) (longitudinal4OR R n) :=
  rep_through_low (rep_sub (rep_combined4R hR (by omega)) (rep_speed_q_angularR hR hn)) (by omega)

theorem rep_angularR (hR : RInsOk x J d R) (hn : n ≤ 3) :
    Rep x J n (Pressure.angular d.profiles) (angularOR R n) :=
  rep_add (rep_add (hR.I₂ n) (rep_mul (hR.I₄ n) (rep_q (by unfold B; omega))))
    (rep_lowZero (lowZero_scalar_q_pow _ 2) (by omega))

theorem rep_slopeR (hR : RInsOk x J d R) (hn : n ≤ 3) :
    Rep x J n (Pressure.pressureSlope d.profiles) (slopeOR R n) :=
  rep_add (rep_add (hR.pp n) (rep_mul (hR.pp2 n) (rep_q (by unfold B; omega))))
    (rep_lowZero (lowZero_scalar_q_pow _ 2) (by omega))

theorem rep_combinedR (hR : RInsOk x J d R) (hn : n ≤ 3) :
    Rep x J n (Pressure.combined d.profiles) (addO (addO (h2OR R n) zeroO) zeroO) := by
  refine rep_add (rep_add (rep_h2OR hR (by unfold B; omega)) (rep_lowZero ?_ (show n < 2 * 2 by omega)))
    (rep_lowZero ?_ (show n < 2 * 3 by omega))
  · exact (lowZero_q.pow 2).mul_left _
  · exact (lowZero_q.pow 3).mul_left _

theorem rep_densityR (hR : RInsOk x J d R) (hn : n ≤ 3) :
    Rep x J n (Pressure.density d.profiles) (densityOR R n) :=
  rep_through_low (rep_mul (rep_invOR hR (by omega)) (rep_combinedR hR hn)) (by omega)

theorem rep_f3R (hR : RInsOk x J d R) :
    Rep x J 3 (Pressure.pressureSlope d.profiles * (Pressure.density d.profiles - 1 -
      Pressure.mean₂ (Pressure.density d.profiles) * Pressure.q -
      Pressure.mean₄ (Pressure.density d.profiles) * Pressure.q ^ 2)) (f3OR R) :=
  rep_mul (rep_slopeR hR (by norm_num))
    (rep_sub (rep_sub (rep_sub (rep_densityR hR (by norm_num)) rep_one)
      (rep_mul (rep_mean2 (rep_densityR hR (by norm_num)) (by unfold B; omega))
        (rep_q (by unfold B; omega))))
      (rep_lowZero ((lowZero_q.pow 2).mul_left _) (by norm_num)))

variable {A w l₀ : ℝ}

theorem rep_prefactorR (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hR : RInsOk (vars d A w) J d R)
    (hm : n ≤ B) :
    Rep (vars d A w) J n
      (Pressure.scalar (d.profiles.n⁻¹) - Pressure.scalar (d.profiles.j₂ / d.profiles.n ^ 2) * Pressure.q)
      (prefactorR R n) := by
  have hn := h.conic.2.2.2.1
  refine rep_sub (rep_axial fun l _ => ?_) (rep_mul (hR.pre n) (rep_q hm))
  rw [val_atom, hn]
  change _ = w⁻¹
  push_cast
  ring

theorem rep_radialR (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hR : RInsOk (vars d A w) J d R) :
    Rep (vars d A w) J 3 (Pressure.radial d) (radialR R) := by
  have q := data_ok h
  exact rep_add (rep_through_low (rep_mul (rep_prefactorR h hR (by decide)) (rep_angInv3 (rep_f3R hR)))
    (by decide)) (rep_sum_Icc _ (trans4O (data 1)) 1 3 fun _ _ => rep_trans4 q _ (by omega))

/-- **The substituted input represents 19's inputs** (23's `input_ok` with substituted leaves). -/
theorem inputR_ok (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hR : RInsOk (vars d A w) J d R)
    (h1 : 1 ≤ n) (hn : n ≤ 4) : InsOk (vars d A w) J d n (inputR R n) := by
  have hi := input_ok h h1 hn
  exact ⟨hi.pos, hi.env, hi.k, hi.τ, hi.σ, hi.ki, hi.k2i, hi.nk, rep_density4R hR (by omega),
    rep_longitudinal4R hR hn, (rep_radialR h hR).mono (by omega), rep_angularR hR (by omega),
    rep_speedR hR (by unfold B; omega)⟩

theorem twoR_ok (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hR : RInsOk (vars d A w) J d R) :
    RepT (vars d A w) J B (Pressure.shape d 2) (twoR R) := by
  have hi := inputR_ok h hR (n := 2) (by decide) (by decide)
  exact step_ok h hi (by decide) (by decide) (rep_leading hi)

theorem threeR_ok (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hR : RInsOk (vars d A w) J d R) :
    RepT (vars d A w) J B (Pressure.shape d 3) (threeR R) :=
  step_ok h (inputR_ok h hR (n := 3) (by decide) (by decide)) (by decide) (by decide) (twoR_ok h hR)

theorem fourR_ok (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hR : RInsOk (vars d A w) J d R) :
    RepT (vars d A w) J B (Pressure.shape d 4) (fourR R) :=
  step_ok h (inputR_ok h hR (n := 4) (by decide) (by decide)) (by decide) (by decide) (threeR_ok h hR)

/-- **The step-4 terminal of the substituted recursion represents 19's** (the table forced by probe P4). -/
theorem terminal4R_ok (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hR : RInsOk (vars d A w) J d R) :
    Rep (vars d A w) J 4 (Pressure.terminal d (Pressure.shape d 4) 4) (terminalO 4 (inputR R 4) (fourR R) 4) :=
  rep_terminal (inputR_ok h hR (n := 4) (by decide) (by decide)) ((fourR_ok h hR).mono (by decide)) le_rfl
    (by decide)

/-! Step five: 23's `fifth` with the substituted leaves. -/

theorem rep_angle5R (hR : RInsOk (vars d A w) J d R) (hn : n ≤ B) :
    Rep (vars d A w) J n (Pressure.angular d.profiles) (angle5R R n) :=
  rep_add (rep_add (hR.I₂ n) (rep_mul (hR.I₄ n) (rep_q hn)))
    (rep_mul (rep_c fun l _ => by rw [val_atom]; rfl) (rep_pow (rep_q hn) 2))

theorem rep_slope5R (hR : RInsOk (vars d A w) J d R) :
    Rep (vars d A w) J 4 (Pressure.pressureSlope d.profiles) (slope5R R) :=
  rep_add (rep_add (hR.pp 4) (rep_mul (hR.pp2 4) (rep_q (by decide))))
    (rep_mul (rep_c fun l _ => by rw [val_atom]; rfl) (rep_pow (rep_q (by decide)) 2))

theorem rep_centeredR (hR : RInsOk (vars d A w) J d R) :
    Rep (vars d A w) J 4 (Pressure.pressureSlope d.profiles * (Pressure.density d.profiles - 1 -
      Pressure.mean₂ (Pressure.density d.profiles) * Pressure.q -
      Pressure.mean₄ (Pressure.density d.profiles) * Pressure.q ^ 2)) (centeredR R) := by
  dsimp only [centeredR]
  have hs := rep_density4R hR (n := 4) (by norm_num)
  have hq : Rep (vars d A w) J 4 Pressure.q qO := rep_q (by decide)
  exact rep_mul (rep_slope5R hR) (rep_sub (rep_sub (rep_sub hs rep_one)
    (rep_mul (rep_mean2 (rep_density4R hR (n := 2) (by norm_num)) (by decide)) hq))
    (rep_mul (rep_mean4 hs) (rep_pow hq 2)))

theorem rep_rad5R (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hR : RInsOk (vars d A w) J d R) :
    Rep (vars d A w) J 4 (Pressure.radial d) (rad5R R) :=
  rep_add (rep_through_low (rep_mul (rep_prefactorR h hR (by decide)) (rep_ang4 (rep_centeredR hR)))
    le_rfl) (rep_sum_Icc _ harm 1 3 fun i _ => rep_harm h i (by omega))

/-- **The substituted fifth input represents 19's** (23's `fifth_ok` with substituted leaves). -/
theorem fifthR_ok (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hR : RInsOk (vars d A w) J d R) :
    InsOk (vars d A w) J d 5 (fifthR R) := by
  have h4 := input_ok h (n := 4) (by decide) le_rfl
  refine ⟨by decide, env h, h4.k, h4.τ, h4.σ, h4.ki, h4.k2i, h4.nk, ?_, ?_, ?_, ?_, ?_⟩
  all_goals dsimp only [fifthR, inputR]
  · exact rep_density4R hR (by norm_num)
  · exact rep_through_low (rep_sub (rep_combined4R hR (by norm_num))
      (rep_mul (rep_mul (rep_speedR hR (by decide)) (rep_q (by decide)))
        (rep_angle5R hR (by decide)))) (by decide)
  · exact rep_rad5R h hR
  · exact rep_angle5R hR (by decide)
  · exact rep_speedR hR (by decide)

theorem fiveR_ok (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hR : RInsOk (vars d A w) J d R) :
    RepT (vars d A w) J B (Pressure.shape d 5) (fiveR R) :=
  step_ok h (fifthR_ok h hR) (by decide) (by decide) (fourR_ok h hR)

/-- **The step-5 terminal of the substituted recursion represents 19's** (the P5 table). -/
theorem terminal5R_ok (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hR : RInsOk (vars d A w) J d R) :
    Rep (vars d A w) J 5 (Pressure.terminal d (Pressure.shape d 5) 5) (terminalO 5 (fifthR R) (fiveR R) 5) :=
  rep_terminal (fifthR_ok h hR) ((fiveR_ok h hR).mono (by decide)) le_rfl (by decide)

end Sound

end

end QS.Quartic.Ellipse.Bridge
