module

public import QS.Lib.CertElimDense
import QS.Lib.CertSum

public section
namespace QS.Cert
open ModArith

private theorem maxDigits_spec (acc : List ℕ) (code : ℕ) :
    (maxDigits acc code).length = acc.length ∧
    ∀ j < acc.length, (maxDigits acc code).getD j 0 = max (acc.getD j 0) (digit code j) := by
  induction acc generalizing code with
  | nil => simp [maxDigits]
  | cons a t ih =>
    change (maxN a (code%256) :: maxDigits t (code/256)).length = _ ∧ _
    refine ⟨by simp [(ih _).1], ?_⟩
    intro j hj
    cases j with
    | zero => simp [maxDigits, digit_zero, List.getD]
    | succ j => exact ((ih (code/256)).2 j (by simpa using hj)).trans (by rw [digit_succ]; rfl)

private noncomputable def mergeD (acc : List ℕ) (q : CPoly) : List ℕ :=
  List.rec acc (fun t _ d => maxDigits d t.2) q

private theorem mergeD_spec (acc : List ℕ) (q : CPoly) :
    (mergeD acc q).length = acc.length ∧ ∀ j < acc.length,
    acc.getD j 0 ≤ (mergeD acc q).getD j 0 ∧ ∀ t ∈ q, digit t.2 j ≤ (mergeD acc q).getD j 0 := by
  induction q with
  | nil => simp [mergeD]
  | cons t q ih =>
    change (maxDigits (mergeD acc q) t.2).length = _ ∧ _
    rw [(maxDigits_spec ..).1, ih.1]
    refine ⟨rfl, fun j hj => ?_⟩
    change _ ≤ (maxDigits (mergeD acc q) t.2).getD j 0 ∧ _
    change _ ∧ ∀ u ∈ t::q, digit u.2 j ≤ (maxDigits (mergeD acc q) t.2).getD j 0
    rw [(maxDigits_spec ..).2 j (by rwa [ih.1])]
    refine ⟨(ih.2 j hj).1.trans (le_max_left ..), fun u hu => ?_⟩
    rcases List.mem_cons.mp hu with rfl | hu
    · exact le_max_right .. 
    · exact ((ih.2 j hj).2 u hu).trans (le_max_left ..)

theorem degsOf_spec (r : ℕ) (f : List CPoly) : (degsOf r f).length = r ∧
    ∀ j < r, ∀ q ∈ f, ∀ t ∈ q, digit t.2 j ≤ (degsOf r f).getD j 0 := by
  induction f with
  | nil =>
    refine ⟨?_, by simp⟩
    change (zerosN r).length = r
    induction r <;> simp_all [zerosN]
  | cons q f ih =>
    change (mergeD (degsOf r f) q).length = r ∧ _
    refine ⟨(mergeD_spec ..).1.trans ih.1, fun j hj q' hq t ht => ?_⟩
    have hb := (mergeD_spec (degsOf r f) q).2 j (by rwa [ih.1])
    rcases List.mem_cons.mp hq with rfl | hq
    · exact hb.2 t ht
    · exact (ih.2 j hj q' hq t ht).trans hb.1

private def combineD (n m : ℕ) (as bs : List ℕ) : List ℕ :=
  List.rec (fun _ => []) (fun a _ k bs => List.rec [] (fun b bs' _ => (n*a+m*b) :: k bs') bs) as bs

private theorem combineD_spec (n m : ℕ) (as bs : List ℕ) (h : as.length = bs.length) :
    (combineD n m as bs).length = as.length ∧
    ∀ j < as.length, (combineD n m as bs).getD j 0 = n*as.getD j 0 + m*bs.getD j 0 := by
  induction as generalizing bs with
  | nil => simp [combineD]
  | cons a as ih =>
    cases bs with
    | nil => simp at h
    | cons b bs =>
      have hr := ih bs (by simpa using h)
      change ((n*a+m*b) :: combineD n m as bs).length = _ ∧ _
      refine ⟨by simp [hr.1], ?_⟩
      intro j hj
      cases j with
      | zero => rfl
      | succ j => exact hr.2 j (by simpa using hj)

theorem resBounds_spec (c : ResCert) : (resBounds c).length = c.r ∧
    ∀ j < c.r, (resBounds c).getD j 0 = (c.g.length-1)*(degsOf c.r c.f).getD j 0 +
      (c.f.length-1)*(degsOf c.r c.g).getD j 0 := by
  have hf := (degsOf_spec c.r c.f).1
  have hg := (degsOf_spec c.r c.g).1
  have hh := combineD_spec (lenL c.g-1) (lenL c.f-1) _ _ (hf.trans hg.symm)
  change (combineD _ _ _ _).length = _ ∧ _
  refine ⟨hh.1.trans hf, fun j hj => ?_⟩
  change (combineD (lenL c.g-1) (lenL c.f-1) _ _).getD j 0 = _
  simpa only [lenL_eq] using hh.2 j (by rwa [hf])

theorem expsLe_spec (e ds : List ℕ) (h : expsLe e ds = true) :
    e.length ≤ ds.length ∧ ∀ j, e.getD j 0 ≤ ds.getD j 0 := by
  induction e generalizing ds with
  | nil => simp [List.getD]
  | cons a e ih =>
    cases ds with
    | nil => contradiction
    | cons b ds =>
      change (Nat.ble a b && expsLe e ds) = true at h
      simp only [Bool.and_eq_true, Nat.ble_eq] at h
      have ht := ih ds h.2
      exact ⟨by simpa using ht.1, fun | 0 => h.1 | j+1 => ht.2 j⟩

theorem resHead_spec {c : ResCert} (h : resHead c = true) :
    c.f ≠ [] ∧ c.g ≠ [] ∧ (∀ q ∈ c.f, ∀ t ∈ q, t.2 < 256 ^ c.r) ∧
    (∀ q ∈ c.g, ∀ t ∈ q, t.2 < 256 ^ c.r) ∧ ∀ t ∈ c.elim, expsLe t.2 (resBounds c) = true := by
  have codes (B : ℕ) (f : List CPoly) (h : codesBelow B f = true) : ∀ q ∈ f, ∀ t ∈ q, t.2 < B := by
    induction f with
    | nil => simp
    | cons q f ih =>
      have hh (q : CPoly) (h : List.rec (codesBelow B f) (fun t _ r => Nat.blt t.2 B && r) q = true) :
          codesBelow B f = true ∧ ∀ t ∈ q, t.2 < B := by
        induction q with
        | nil => exact ⟨h, by simp⟩
        | cons t q ih =>
          obtain ⟨ha,hb⟩ := Bool.and_eq_true_iff.mp h
          simpa using And.intro (ih hb).1 (And.intro (Nat.blt_eq.mp ha) (ih hb).2)
      have hh' := hh q h
      simpa using And.intro hh'.2 (ih hh'.1)
  simp only [resHead, Bool.and_eq_true] at h
  refine ⟨fun e => by simp [e, isNilL] at h, fun e => by simp [e, isNilL] at h,
    codes _ _ h.1.1.2, codes _ _ h.1.2, ?_⟩
  have hh := h.2
  generalize c.elim = l at hh ⊢
  induction l with
  | nil => simp
  | cons t l ih =>
    obtain ⟨ht,hl⟩ := Bool.and_eq_true_iff.mp hh
    simpa using And.intro ht (ih hl)

end QS.Cert
