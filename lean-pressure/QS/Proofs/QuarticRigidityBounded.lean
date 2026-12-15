module

public import QS.Proofs.QuarticRigidityBoundSum
public import QS.Proofs.QuarticRigidityLine
public import QS.Proofs.QuarticRigidityDeepInput
import Mathlib.Tactic.LinearCombination
import QS.Lib.PressureQuarticChain

/-! Bounded T over infinity, allowing arbitrary derivatives of T.
The two top polynomials are combined before taking the residue. -/

public section

namespace QS.Quartic

open QS.Cert PressureInput PressureQuartic Tables

variable {d : PressureData} {J : Set ℝ} {k : ℝ}

namespace Tables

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
    have hl : RepT (coords d (jets d)) J 4 (Pressure.Xl d X) bdl :=
      repT_eqv hg (rep_xlP hi (hX.mono (by decide))) (triple_check bdlN_check bdlL_check bdlT_check)
    have hw : RepT (coords d (jets d)) J 4 (Pressure.W d X) bdw :=
      repT_eqv hg (rep_wP hi (hX.mono (by decide))) (triple_check bdwN_check bdwL_check bdwT_check)
    have hr : Rep (coords d (jets d)) J 4 (Pressure.longResidual d X) (lonOf 4 (jetIns 4) bdw bdl) :=
      rep_sub (rep_dotP hw hl) (rep_mul hi.density hi.longitudinal)
    exact rep_eqv hg (rep_mul (hi.k2i B)
      (rep_eqv hg (rep_hc (n' := B) hr le_rfl) blr_check)) ba4_check
  have hb : GoodB (coords d (jets d)) J d 4 bz4 bb4 :=
    minorB hi bdl3_check (m := bm) (triple_check bmN_check bmL_check bmT_check) bjac_check bb4_check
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
    addFree4 hh' (free4_entries hi'
      (rep_eqv hi'.env.guards
      (rep_at_u hi' (i := 2) (j := 2) (c := bu22prod) hw (hh'.mono (by decide))
        (by decide) (triple_check bu22N_check bu22L_check bu22T_check)) bu22_check)
      (rep_eqv hi'.env.guards
      (rep_at_v hi' (i := 3) (j := 1) (c := bv31prod) hw (hh'.mono (by decide))
        (by decide) (triple_check bv31N_check bv31L_check bv31T_check)) bv31_check) bfree_check)
  have ht : (wP 4 deepIns bx4).T = (wP 4 deepIns bbf4).T := lastT bbf4 bfree deepIns
  have hw' : RepT (deep d) J 4 (Pressure.W d (Pressure.shape d 4)) bwx :=
    repT_eqv hi'.env.guards (rep_wP hi' (hx4.mono (by decide))) (triple_check bwxN_check bwxL_check
      (by rw [ht]; exact bwT_check))
  exact read_entries
    (rep_eqv hi'.env.guards
      (rep_at_u hi' (i := 3) (j := 1) (c := bu31prod) hw' (hx4.mono (by decide))
        (by decide) (triple_check bu31N_check bu31L_check bu31T_check)) bu31_check)
    (rep_eqv hi'.env.guards
      (rep_at_v hi' (i := 4) (j := 0) (c := bv40prod) hw' (hx4.mono (by decide))
        (by decide) (triple_check bv40N_check bv40L_check bv40T_check)) bv40_check)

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
