module

public import QS.Proofs.QuarticRigidityZeroQ4
public import QS.Proofs.QuarticRigidityCircle
import QS.Lib.PressureQuarticChain
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.IntervalCases
import Mathlib.Algebra.MvPolynomial.CommRing
import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.RingTheory.MvPolynomial.Homogeneous
import Mathlib.Tactic.Ring

/-! The bounded face of X85 for T identically zero.

Use [x⁶] of 24 k² n² C₃₀ and [x¹⁰] of 180 n⁴ C₄₀. Multiply the first
by 189, add the second and get -414720 n. The proof only uses Q₃ and Q₄
after the Riccati equation. No other profile equations are required. -/

public section

namespace QS.Quartic

open QS.Cert PressureInput PressureQuartic Tables

variable {d : PressureData} {J : Set ℝ} {k : ℝ}

namespace Tables

theorem cubic_tables (h : FixedK d J k) (ht : ∀ l ∈ J, d.Yc l = 0) :
    RepT (coords d (jets d)) J B (Pressure.shape d 3) zx3 ∧
    Rep (coords d (jets d)) J 3 (Pressure.Pu d (Pressure.shape d 3)) zpu ∧
    Rep (coords d (jets d)) J 3 (Pressure.Pv d (Pressure.shape d 3)) zpv := by
  have hi := zero_ins_ok h ht (n := 3) (by decide) (by decide)
  have hg := hi.env.guards
  have hn : 3 + 2 ≤ B := by decide
  have hx := repT_eqv hg (rep_shape hi hn 2 (by decide)) zx2_check
  have hb : RepT (coords d (jets d)) J B (Pressure.beforeFree d 3 (Pressure.shape d 2)) zbf3 :=
    rep_bf_split hi hx le_rfl (by decide) hn zt3_check za3_check zb3_check
  have hx3 : RepT (coords d (jets d)) J B (Pressure.shape d 3) zx3 :=
    repT_eqv hg (rep_advT hi hb le_rfl (by decide) hn) zx3_check
  exact ⟨hx3, rep_eqv hg (rep_Pu hi (hx3.mono (by decide))) zpu_check,
    rep_eqv hg (rep_Pv hi (hx3.mono (by decide))) zpv_check⟩

theorem term4_eq (d : PressureData) (Y : Pressure.Triple) {i j : ℕ} (hij : i + j = 3) (l : ℝ) :
    Pressure.coeff (Pressure.terminal d Y 4) i j l =
      1 / 5 * (((i : ℝ) + 1) * Pressure.coeff (Pressure.Pv d Y) (i+1) j l -
        ((j : ℝ) + 1) * Pressure.coeff (Pressure.Pu d Y) i (j+1) l) := by
  have e1 : key i j + Finsupp.single 0 1 = key (i+1) j := by
    ext c; fin_cases c <;> simp [key]
  have e2 : key i j + Finsupp.single 1 1 = key i (j+1) := by
    ext c; fin_cases c <;> simp [key]
  change (Pressure.terminal d Y 4).coeff (key i j) l = 1 / 5 *
    (((i : ℝ) + 1) * (Pressure.Pv d Y).coeff (key (i+1) j) l -
      ((j : ℝ) + 1) * (Pressure.Pu d Y).coeff (key i (j+1)) l)
  simp only [Pressure.terminal, Pressure.scalar, Pressure.axial, MvPolynomial.coeff_C_mul,
    Pressure.degreePart, MvPolynomial.coeff_homogeneousComponent, degree_key, hij,
    show 4 - 1 = 3 by decide, ite_true, Pressure.du, Pressure.dv, MvPolynomial.coeff_sub,
    MvPolynomial.coeff_pderiv, key_apply0, key_apply1, e1, e2, Pi.mul_apply, Pi.sub_apply,
    Pi.add_apply, Pi.natCast_apply, Pi.one_apply]
  push_cast
  ring

theorem rep_nat {x : ℕ → ℝ → ℝ} (m : ℕ) :
    Rep x J B (Pressure.axial fun _ => (m : ℝ)) (cstO 1 [(m, 0)]) :=
  rep_axial fun l hl => by simp [val, mono_zero]

theorem free4_entries {x : ℕ → ℝ → ℝ} {Y : Pressure.Triple} {I : Ins} {u v f : OTab}
    (hi : InsOk x J d 4 I)
    (hu : Rep x J B (Pressure.axial (Pressure.coeff (Pressure.Pu d Y) 2 2)) u)
    (hv : Rep x J B (Pressure.axial (Pressure.coeff (Pressure.Pv d Y) 3 1)) v)
    (hf : eqvO (mulO B (cstO 12 I.nk)
      (subO (mulO B (cstO 1 [(3, 0)]) v) (mulO B (cstO 1 [(2, 0)]) u))) f = true) :
    Rep x J B (Pressure.axial (Pressure.free d 4 Y)) f := by
  have hk : Rep x J B (Pressure.axial fun l => (d.profiles.n)⁻¹ * (d.k l)⁻¹ / 12)
      (cstO 12 I.nk) := by
    refine rep_axial fun l hl => ?_
    rw [← hi.nk l hl]
    push_cast
    ring
  have he : Pressure.free d 4 Y =
      (fun l => (d.profiles.n)⁻¹ * (d.k l)⁻¹ / 12) *
      ((fun _ => ((3 : ℕ) : ℝ)) * Pressure.coeff (Pressure.Pv d Y) 3 1 -
       (fun _ => ((2 : ℕ) : ℝ)) * Pressure.coeff (Pressure.Pu d Y) 2 2) := by
    rw [free_eq]
    funext l
    simp only [Pi.mul_apply, Pi.sub_apply]
    rw [term4_eq d Y (i := 2) (j := 1) (by decide)]
    norm_num
    ring
  rw [he, Pressure.axial, map_mul, map_sub, map_mul, map_mul]
  exact rep_eqv hi.env.guards (rep_mul hk
    (rep_sub (rep_mul (rep_nat 3) hv) (rep_mul (rep_nat 2) hu))) hf

theorem rep_free4 {x : ℕ → ℝ → ℝ} {Y : Pressure.Triple}
    {I : Ins} {t w : TTab} {u v f : OTab}
    (hi : InsOk x J d 4 I)
    (hx : RepT x J B Y t) (hw : RepT x J 4 (Pressure.W d Y) w)
    (hu2 : eqvO (coeffO 2 2 (puP 4 I w t)) u = true)
    (hv3 : eqvO (coeffO 3 1 (pvP 4 I w t)) v = true)
    (hf : eqvO (mulO B (cstO 12 I.nk)
      (subO (mulO B (cstO 1 [(3, 0)]) v) (mulO B (cstO 1 [(2, 0)]) u))) f = true) :
    Rep x J B (Pressure.axial (Pressure.free d 4 Y)) f := by
  have hu := rep_eqv hi.env.guards
    (rep_coeff (n' := B) (rep_puP hi hw (hx.mono (by decide))) (i := 2) (j := 2) (by decide)) hu2
  have hv := rep_eqv hi.env.guards
    (rep_coeff (n' := B) (rep_pvP hi hw (hx.mono (by decide))) (i := 3) (j := 1) (by decide)) hv3
  exact free4_entries hi hu hv hf

theorem addFree4 {x : ℕ → ℝ → ℝ} {t : TTab} {f : OTab} {Y : Pressure.Triple}
    (hb : RepT x J B (Pressure.beforeFree d 4 Y) t)
    (hf : Rep x J B (Pressure.axial (Pressure.free d 4 (Pressure.beforeFree d 4 Y))) f) :
    RepT x J B (Pressure.advance d 4 Y) (addFree t 4 f) :=
  ⟨hb.1, rep_add hb.2.1 (rep_mul hf (rep_pow rep_u 4)), hb.2.2⟩

theorem read_entries {x : ℕ → ℝ → ℝ} {u v : OTab}
    (hu' : Rep x J B (Pressure.axial (Pressure.coeff (Pressure.Pu d (Pressure.shape d 4)) 3 1)) u)
    (hv' : Rep x J B (Pressure.axial (Pressure.coeff (Pressure.Pv d (Pressure.shape d 4)) 4 0)) v) :
    Rep x J B (Pressure.axial (fun l => 5 * Pressure.C d 4 0 l))
      (subO (mulO B (cstO 1 [(4, 0)]) v) u) := by
  have he' : (fun l => 5 * Pressure.C d 4 0 l) =
      (fun _ => ((4 : ℕ) : ℝ)) * Pressure.coeff (Pressure.Pv d (Pressure.shape d 4)) 4 0 -
        Pressure.coeff (Pressure.Pu d (Pressure.shape d 4)) 3 1 := by
    funext l
    simp only [Pressure.C, Pressure.column, Pi.mul_apply, Pi.sub_apply]
    rw [show 4 - 1 - 0 = 3 by decide, term4_eq d _ (i := 3) (j := 0) (by decide)]
    norm_num
    ring
  rw [he', Pressure.axial, map_sub, map_mul]
  exact rep_sub (rep_mul (rep_nat 4) hv') hu'

theorem read4 {x : ℕ → ℝ → ℝ} {I : Ins} {t w : TTab} {u v : OTab}
    (hi : InsOk x J d 4 I) (hx4 : RepT x J B (Pressure.shape d 4) t)
    (hwr' : RepT x J 4 (Pressure.W d (Pressure.shape d 4)) w)
    (hu : eqvO (coeffO 3 1 (puP 4 I w t)) u = true)
    (hv : eqvO (coeffO 4 0 (pvP 4 I w t)) v = true) :
    Rep x J B (Pressure.axial (fun l => 5 * Pressure.C d 4 0 l))
      (subO (mulO B (cstO 1 [(4, 0)]) v) u) := by
  have hg := hi.env.guards
  have hu' := rep_eqv hg
    (rep_coeff (n' := B) (rep_puP hi hwr' (hx4.mono (by decide))) (i := 3) (j := 1) (by decide)) hu
  have hv' := rep_eqv hg
    (rep_coeff (n' := B) (rep_pvP hi hwr' (hx4.mono (by decide))) (i := 4) (j := 0) (by decide)) hv
  exact read_entries hu' hv'

private theorem wt_eq (n m : ℕ) (I : Ins) (t : TTab) (f : OTab) :
    (WO n I (addFree t m f)).T = (WO n I t).T := rfl

theorem quartic_table (h : FixedK d J k) (ht : ∀ l ∈ J, d.Yc l = 0) :
    Rep (coords d (jets d)) J B (Pressure.axial (fun l => 5 * Pressure.C d 4 0 l)) qTab := by
  have hi := zero_ins_ok h ht (n := 4) (by decide) (by decide)
  have hg := hi.env.guards
  obtain ⟨hx, hu, hv⟩ := cubic_tables h ht
  have he : Rep (coords d (jets d)) J (3 + 1) (Pressure.euler d (Pressure.shape d 3))
      (addO (shiftUO zpu) (shiftVO zpv)) := rep_add (rep_shiftU hu) (rep_shiftV hv)
  have htt : Rep (coords d (jets d)) J B (Pressure.scalar (1 / ((4 : ℕ) : ℝ)) *
      Pressure.degreePart (Pressure.euler d (Pressure.shape d 3)) 4) zt4 :=
    rep_mul (rep_scalar_inv (by decide)) (rep_hc (n' := B) he le_rfl)
  have hb : RepT (coords d (jets d)) J B (Pressure.beforeFree d 4 (Pressure.shape d 3)) zbf4 :=
    rep_bf4 hi hx htt za4_check zb4_check
  have hw := rep_W hi (hb.mono (by decide))
  have hwr : RepT (coords d (jets d)) J 4 (Pressure.W d (Pressure.beforeFree d 4 (Pressure.shape d 3))) zw :=
    ⟨rep_eqv hg hw.1 zwN_check, rep_eqv hg hw.2.1 zwL_check, rep_eqv hg hw.2.2 zwT_check⟩
  have hx4 : RepT (coords d (jets d)) J B (Pressure.shape d 4) zx4 :=
    addFree4 hb (rep_free4 hi hb hwr zu22_check zv31_check zf_check)
  have hwx := rep_W hi (hx4.mono (by decide))
  have hwr' : RepT (coords d (jets d)) J 4 (Pressure.W d (Pressure.shape d 4)) zwx :=
    ⟨rep_eqv hg hwx.1 zwxN_check, rep_eqv hg hwx.2.1 zwxL_check,
      rep_eqv hg hwx.2.2 (by rw [zx4, wt_eq]; exact zwT_check)⟩
  exact read4 hi hx4 hwr' zu31_check zv40_check

theorem line_rows (h : FixedK d J k) (ht : ∀ l ∈ J, d.Yc l = 0) :
    ∀ l ∈ J, val (coords d (jets d)) l zq3 = 0 ∧ val (coords d (jets d)) l zq4 = 0 := by
  intro l hl
  have hg := (jet_env h).guards l hl
  obtain ⟨_, hu, hv⟩ := cubic_tables h ht
  have ha := finalCheck_sound (rep_termOf hu hv (m := 3) (by decide)) zq3_check (by decide) hl hg.1 hg.2
  have hb := finalCheck_sound (quartic_table h ht) zq4_check (by decide) hl hg.1 hg.2
  have h3 : Pressure.C d 3 0 l = 0 := (mul_eq_zero.mp (h.rows.1.2 l hl).2.2).resolve_left
    (mul_ne_zero (by norm_num) h.regular.transverse)
  have h4 : Pressure.C d 4 0 l = 0 := (mul_eq_zero.mp (h.rows.2 l hl).2.2).resolve_left
    (mul_ne_zero (by norm_num) h.regular.transverse)
  change (Pressure.terminal d (Pressure.shape d 3) 3).coeff (key 2 0) l = 0 at h3
  rw [show key 0 0 = 0 by simp [key], Pressure.axial, MvPolynomial.coeff_zero_C, h4] at hb
  simp only [ha, hb, h3, mul_zero, and_self]

theorem line_coeff (h : FixedK d J k) (hx : ∀ l ∈ J, deriv d.x l ≠ 0)
    {p : CPoly} (hp : lineReduced p = true)
    (hz : ∀ l ∈ J, val (coords d (jets d)) l p = 0) (e : ℕ) :
    eval (center d k 0) (Project.select p 6 4 e) = 0 := by
  rw [← Project.coeff_part]
  suffices Project.part p 6 4 0 (center d k 0) = 0 by rw [this, Polynomial.coeff_zero]
  apply Polynomial.eq_of_infinite_eval_eq
  apply (h.infinite_x hx).mono
  rintro _ ⟨l, hl, rfl⟩
  change Polynomial.eval _ _ = Polynomial.eval _ 0
  rw [Polynomial.eval_zero]
  refine Eq.trans ?_ (hz l hl)
  symm
  have he : eval (fun i => coords d (jets d) i l) p =
      (Project.part p 6 4 0 (center d k 0)).eval (d.x l) +
      0 * (Project.part p 6 4 1 (center d k 0)).eval (d.x l) := by
    apply Project.project
    intro t ht
    simp only [lineReduced, List.all_eq_true, decide_eq_true_eq] at hp
    obtain ⟨ha, hb, hc, hd, hf, hg, hh⟩ := hp t ht
    refine ⟨by omega, ?_⟩
    intro u hu
    by_cases h6 : u = 6
    · subst u
      change d.x l = 1 * (if (6 : ℕ) = 6 then d.x l else 1) * (if (6 : ℕ) = 4 then 0 else 1)
      simp
    have hm : ¬(4 ≤ u ∧ u < 12) := by
      rintro ⟨h4, h12⟩
      interval_cases u <;> contradiction
    have h4 : u ≠ 4 := by omega
    have h10 : u ≠ 10 := by omega
    simp only [h4, h6, ite_false, mul_one, coords, center, h.const l hl, h10, hm]
  rw [zero_mul, add_zero] at he
  exact he

theorem mono_repeat (v : ℕ → ℝ) (i n : ℕ) (hn : n < 256) :
    mono v (n * 256 ^ i) = v i ^ n := by
  induction n with
  | zero => simp [mono_zero]
  | succ n ih =>
    have h : digit (n * 256 ^ i) i < 255 := by
      unfold digit
      rw [Nat.mul_div_cancel _ (by positivity), Nat.mod_eq_of_lt (by omega)]
      omega
    rw [Nat.succ_mul, mono_add_unit _ _ _ h, ih (by omega), pow_succ]

end Tables

theorem FixedK.exclude_zero_T (h : FixedK d J k) (hx : ∀ l ∈ J, deriv d.x l ≠ 0)
    (ht : ∀ l ∈ J, d.Yc l = 0) : False := by
  have hz := line_rows h ht
  have hc : eval (center d k 0) transverse = 0 := by
    apply vanishes_of_sum line_sum
    intro c hc
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hc
    rcases hc with rfl | rfl
    · exact line_coeff h hx line3 (fun l hl => (hz l hl).1) 6
    · exact line_coeff h hx line4 (fun l hl => (hz l hl).2) 10
  simp only [transverse, eval_cons, eval_nil, Nat.add_comm (256 ^ 2) (10 * 256 ^ 6),
    mono_add_unit _ (10 * 256 ^ 6) 2 (by decide), mono_repeat _ 6 10 (by decide)] at hc
  have hn : center d k 0 2 = d.profiles.n := rfl
  have h1 : center d k 0 6 = 1 := rfl
  rw [hn, h1] at hc
  norm_num [h.regular.transverse] at hc

end QS.Quartic
