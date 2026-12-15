module

public import QS.Proofs.QuarticRigidityDeep
public import QS.Lib.QuarticRigidityGerm
import QS.Lib.PressureRowModelVars
import Mathlib.Tactic.IntervalCases

/-! Extend only the terminal jet environment. Before degree four's last
W all the tables use the original environment. The two unused slots
are identified by kernel checks of the support. -/

public section

namespace QS.Quartic.Tables

open PressureInput PressureRowModel Cert Pole
open scoped ContDiff

variable {d : PressureData} {J : Set ℝ} {k s : ℝ}

theorem short_eval {K : Type*} [CommRing K] {a b : ℕ → K}
    (ha : ∀ i, i ≠ 62 → i ≠ 63 → a i = b i)
    {P : CPoly} (hp : shortP P = true) : eval a P = eval b P := by
  induction P with
  | nil => rfl
  | cons t P ih =>
    simp only [shortP,List.all_cons,Bool.and_eq_true,decide_eq_true_eq] at hp
    rw [eval_cons,eval_cons,ih hp.2]
    have hh : mono a t.2 = mono b t.2 := by
      unfold mono
      apply Finset.prod_congr rfl
      intro i _
      by_cases h : digit t.2 i = 0
      · rw [h,pow_zero,pow_zero]
      rw [ha i (fun e => h (e.symm ▸ hp.1.1)) (fun e => h (e.symm ▸ hp.1.2))]
    rw [hh]

theorem deep_eq (d : PressureData) (i : ℕ) (ha : i ≠ 62) (hb : i ≠ 63) :
    deep d i = coords d (jets d) i := by simp [deep,ha,hb]

theorem rep_deep {m : ℕ} {f : Pressure.Poly} {t : OTab}
    (h : Rep (coords d (jets d)) J m f t) (hs : shortO t = true) :
    Rep (deep d) J m f t := by
  rcases t with _ | ⟨N,T⟩
  · simp only [Rep]
  have he (l : ℝ) : tpoly (deep d) l T = tpoly (coords d (jets d)) l T := by
    simp only [shortO] at hs
    clear h
    induction T with
    | nil => rfl
    | cons a T ih =>
      simp only [List.all_cons,Bool.and_eq_true] at hs
      have hv : val (deep d) l a.2 = val (coords d (jets d)) l a.2 :=
        short_eval (fun i r u => congrFun (deep_eq d i r u) l) hs.1
      rw [tpoly_cons, tpoly_cons,hv,ih hs.2]
  simp only [Rep] at h ⊢
  intro l hl
  rw [he]
  exact h l hl

theorem deep_env (h : FixedK d J k) : Env (deep d) J deepRates deepConsts where
  isOpen := h.regular.isOpen
  smooth i := by
    unfold deep
    split_ifs
    · exact contDiffOn_iterate_deriv h.regular.isOpen (contDiffOn_Yc h.regular) _
    · exact contDiffOn_iterate_deriv h.regular.isOpen (contDiffOn_Yc h.regular) _
    · exact (jet_env h).smooth _
  rates c hc l hl := by
    simp only [deepRates, jetRates, List.mem_append, List.mem_cons, List.not_mem_nil, or_false] at hc
    rcases hc with (rfl | rfl | rfl | rfl | rfl | rfl | rfl) | (rfl | rfl)
    all_goals try (simp only [val_atom]; rfl)
    change deriv d.x l = val (deep d) l fixedRate
    rw [fixed_rate_val h l hl]
    symm
    exact short_eval (fun i r u => congrFun (deep_eq d i r u) l) (by decide)
  consts i hi l hl := by
    have hle : i < 62 := by
      simp only [deepConsts,List.mem_append,List.mem_map,List.mem_range,List.mem_cons,
        List.not_mem_nil,or_false] at hi
      rcases hi with h0 | ⟨j,hj,rfl⟩ <;> omega
    rw [deep_eq d i (by omega) (by omega)]
    apply fixed_consts h _ i _ l hl
    have he : deepConsts ⊆ fixedConstants := by decide
    exact he hi
  guards := (jet_env h).guards

theorem deep_ok (h : FixedK d J k) : InsOk (deep d) J d 4 deepIns := by
  have hi := jet_ins_ok h (n := 4) (by decide) (by decide)
  refine ⟨hi.pos,deep_env h,fun m => rep_deep (hi.k m) (by decide),
    fun m => rep_deep (hi.τ m) (by decide),fun m => rep_deep (hi.σ m) (by decide),
    fun m => rep_deep (hi.ki m) (by decide), fun m => rep_deep (hi.k2i m) (by decide),
    ?_,rep_deep hi.density (by decide +kernel), rep_deep hi.longitudinal (by decide +kernel),
    rep_deep hi.radial (by decide +kernel),rep_deep hi.angular (by decide +kernel),
    rep_deep hi.speed (by decide +kernel)⟩
  intro l hl
  rw [hi.nk l hl]
  symm
  exact short_eval (fun i r u => congrFun (deep_eq d i r u) l) (by decide)

end QS.Quartic.Tables
