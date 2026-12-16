module

public import QS.Data.QuarticRigidityBoundSum
public import QS.Proofs.QuarticRigidityDeepInput
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.MvPolynomial.CommRing
import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.RingTheory.MvPolynomial.Homogeneous
import Mathlib.Tactic.Ring
import QS.Lib.PressureQuarticChain

/-! Bounded T over infinity, allowing arbitrary derivatives of T.
The two top polynomials are combined before taking the residue. The closed checks in
QS/Data/QuarticRigidityBound* come from gen/quartic_bound.py. -/

public section

namespace QS.Quartic

open QS.Cert PressureInput PressureQuartic Tables

variable {d : PressureData} {J : Set ℝ} {k : ℝ}

namespace Tables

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

theorem bound_cubic (h : FixedK d J k) :
    RepT (coords d (jets d)) J B (Pressure.shape d 3) bx3 ∧
    Rep (coords d (jets d)) J 3 (Pressure.Pu d (Pressure.shape d 3)) bpu ∧
    Rep (coords d (jets d)) J 3 (Pressure.Pv d (Pressure.shape d 3)) bpv := by
  have hi := jet_ins_ok h (n := 3) (by decide) (by decide)
  have hg := hi.env.guards
  have hn : 3 + 2 ≤ B := by decide
  have hx := repT_eqv hg (rep_shape hi hn 2 (by decide)) jx_check
  have hb : RepT (coords d (jets d)) J B (Pressure.beforeFree d 3 (Pressure.shape d 2)) jbf :=
    rep_bf_split hi hx le_rfl (by decide) hn jtt_check ja_check jb_check
  have hx3 : RepT (coords d (jets d)) J B (Pressure.shape d 3) bx3 :=
    repT_eqv hg (rep_advT hi hb le_rfl (by decide) hn) bx3_check
  exact ⟨hx3, rep_eqv hg (rep_Pu hi (hx3.mono (by decide))) bpu_check,
    rep_eqv hg (rep_Pv hi (hx3.mono (by decide))) bpv_check⟩

private theorem lastT (t : TTab) (f : OTab) (I : Ins) :
    (wP 4 I (addFree t 4 f)).T = (wP 4 I t).T := rfl

theorem bound_quartic (h : FixedK d J k) :
    Rep (deep d) J B (Pressure.axial (fun l => 5 * Pressure.C d 4 0 l)) bqTab := by
  have hi := jet_ins_ok h (n := 4) (by decide) (by decide)
  have hg := hi.env.guards
  obtain ⟨hx,hu,hv⟩ := bound_cubic h
  have he : Rep (coords d (jets d)) J (3 + 1) (Pressure.euler d (Pressure.shape d 3))
      (addO (shiftUO bpu) (shiftVO bpv)) := rep_add (rep_shiftU hu) (rep_shiftV hv)
  have htt : Rep (coords d (jets d)) J B (Pressure.scalar (1 / ((4 : ℕ) : ℝ)) *
      Pressure.degreePart (Pressure.euler d (Pressure.shape d 3)) 4) bt4 :=
    rep_mul (rep_scalar_inv (by decide)) (rep_hc (n' := B) he le_rfl)
  have ha : GoodA (coords d (jets d)) J d 4 by4 ba4 := by
    intro X hX
    exact rep_eqv hg (rep_mul (hi.k2i B)
      (rep_hc (n' := B) (rep_lonP hi (hX.mono (by decide))) le_rfl)) ba4_check
  have hb : GoodB (coords d (jets d)) J d 4 bz4 bb4 := by
    intro X hX
    have hk := hi.mono (k := 3) (by decide) (by decide)
    -- Only Xl is clipped. Xu and Xv differentiate the full quartic shape.
    have hd := rep_xlP hk (rep_clip (hX.mono (by decide)))
    have hy := hX.mono (m := 3+1) (by decide)
    have he : Rep (coords d (jets d)) J 3 (Pressure.jacResidual d X)
        (jacOf 3 (jetIns 4) bz4 (xlP 3 (jetIns 4) (clip 3 bz4))) :=
      rep_sub (rep_detP (rep_Xu hy) (rep_Xv hy) hd) hk.density
    exact rep_eqv hg (rep_mul (hi.k B) (rep_intV (n := 63) (rep_hc he le_rfl))) bb4_check
  have hh : RepT (coords d (jets d)) J B (Pressure.beforeFree d 4 (Pressure.shape d 3)) bbf4 :=
    rep_beforeAB hx htt ha hb
  have hi' := deep_ok h
  have hs := shape_short
  simp only [Bool.and_eq_true] at hs
  have hh' : RepT (deep d) J B (Pressure.beforeFree d 4 (Pressure.shape d 3)) bbf4 :=
    ⟨rep_deep hh.1 hs.1.1, rep_deep hh.2.1 hs.1.2, rep_deep hh.2.2 hs.2⟩
  have hw : RepT (deep d) J 4 (Pressure.W d (Pressure.beforeFree d 4 (Pressure.shape d 3))) bw :=
    repT_eqv hi'.env.guards (rep_wP hi' (hh'.mono (by decide))) (triple_check bwN_check bwL_check bwT_check)
  have hx4 : RepT (deep d) J B (Pressure.shape d 4) bx4 :=
    addFree4 hh' (rep_free4 hi' hh' hw bu22_check bv31_check bfree_check)
  have ht : (wP 4 deepIns bx4).T = (wP 4 deepIns bbf4).T := lastT bbf4 bfree deepIns
  have hw' : RepT (deep d) J 4 (Pressure.W d (Pressure.shape d 4)) bwx :=
    repT_eqv hi'.env.guards (rep_wP hi' (hx4.mono (by decide))) (triple_check bwxN_check bwxL_check
      (by rw [ht]; exact bwT_check))
  exact read4 hi' hx4 hw' bu31_check bv40_check

open Pole

theorem bounded_eq {K : Type*} [Field K] (a b : ℕ → K)
    (hs : ∀ i, i ≠ 62 → i ≠ 63 → a i = b i)
    (h3 : eval b bq3 = 0) (h4 : eval a bq4 = 0) :
    balance brest bp7 bp8 b (a 62) (a 63) := by
  unfold balance
  have hu := brest_short
  simp only [Bool.and_eq_true] at hu
  have he := checkSum_sound a _ bsum_check
  simp only [List.map_cons, List.sum_cons, List.map_nil, List.sum_nil, eval_cons,eval_nil,
    atom, mono_zero, mono_unit, topCode_val, short_eval hs hu.1.1.1, short_eval hs hu.1.1.2,
    short_eval hs hu.1.2, short_eval hs hu.2, hs 2 (by decide) (by decide),
    hs 6 (by decide) (by decide), h3, h4, mul_zero] at he
  push_cast at he
  linear_combination he

theorem bound_vanish (h : FixedK d J k) (l : ℝ) (hl : l ∈ J) :
    val (coords d (jets d)) l bq3 = 0 ∧ val (deep d) l bq4 = 0 := by
  have hg := (jet_env h).guards l hl
  obtain ⟨_, hu, hv⟩ := bound_cubic h
  have ha := finalCheck_sound (rep_termOf hu hv (m := 3) (by decide)) bq3_check (by decide) hl hg.1 hg.2
  have hd := (deep_env h).guards l hl
  have hb := finalCheck_sound (bound_quartic h) bq4_check (by decide) hl hd.1 hd.2
  have h3 : Pressure.C d 3 0 l = 0 := (mul_eq_zero.mp (h.rows.1.2 l hl).2.2).resolve_left
    (mul_ne_zero (by norm_num) h.regular.transverse)
  have h4 : Pressure.C d 4 0 l = 0 := (mul_eq_zero.mp (h.rows.2 l hl).2.2).resolve_left
    (mul_ne_zero (by norm_num) h.regular.transverse)
  change (Pressure.terminal d (Pressure.shape d 3) 3).coeff (key 2 0) l = 0 at h3
  rw [show key 0 0 = 0 by simp [key], Pressure.axial, MvPolynomial.coeff_zero_C, h4] at hb
  simp only [ha,hb,h3,mul_zero,and_self]

end Tables

open Pole

theorem FixedK.bounded_rows (h : FixedK d J k) : BoundedRows d J := by
  refine ⟨brest,bp7,bp8,brest_weight,bp7_weight,bp8_weight,?_⟩
  intro s hs
  let a := fun i => germ s (deep d i)
  have eq : ∀ i, i ≠ 62 → i ≠ 63 → a i = Pole.chart d s i := by
    intro i r u
    simp only [a, Pole.chart, deep_eq d i r u]
  have h3 : eval (Pole.chart d s) bq3 = 0 :=
    transfer_poly h.regular.isOpen hs (jet_env h).smooth (fun l hl => (bound_vanish h l hl).1)
  have h4 : eval a bq4 = 0 :=
    transfer_poly h.regular.isOpen hs (deep_env h).smooth (fun l hl => (bound_vanish h l hl).2)
  have he := bounded_eq a (Pole.chart d s) eq h3 h4
  rw [show a 62 = ordinary^[7] (germ s d.Yc) from (germ_iterate s d.Yc 7).symm,
    show a 63 = ordinary^[8] (germ s d.Yc) from (germ_iterate s d.Yc 8).symm] at he
  exact he

end QS.Quartic
