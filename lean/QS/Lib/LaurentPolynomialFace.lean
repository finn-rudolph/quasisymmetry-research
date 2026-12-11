module

public import QS.Lib.LaurentBoundary
public import QS.Lib.ChartExpressions
public import QS.Lib.CertChart
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A Laurent polynomial with two weights. Two supporting linear forms expose a
face throughout the open cone between them. The two forms may coincide on a ray. -/

@[expose] public section
namespace QS.LaurentBoundary
open Cert HahnSeries
noncomputable section

variable {K : Type*} [Field K] {κ : K}

theorem At.pow_nat {f : LaurentSeries K} {i : ℤ} {a : K}
    (h : At κ f i a) (hκ : κ ≠ 0) (m : ℕ) : At κ (f^m) (i*m) (a^m) := by
  induction m with
  | zero => simpa using At.constant κ (1 : K)
  | succ m ih => simpa [pow_succ, mul_add] using ih.mul h hκ

structure Degree where
  x : ℤ
  y : ℤ
  deriving DecidableEq, Inhabited

def Degree.dot (a b : Degree) : ℤ := a.x*b.x + a.y*b.y

def Degree.atIndex (a : Degree) (n m : ℤ) : ℤ := a.x*n + a.y*m

structure Cone where
  first : Degree
  second : Degree

def Cone.bounds (s : Cone) (v w : Degree) : Bool :=
  decide (s.first.dot w ≤ s.first.dot v ∧ s.second.dot w ≤ s.second.dot v)

def Cone.ties (s : Cone) (v w : Degree) : Bool :=
  decide (s.first.dot w = s.first.dot v ∧ s.second.dot w = s.second.dot v)

/-- Negative of the order vector belongs to the positive span of the two rays. -/
def Cone.Contains (s : Cone) (n m : ℤ) : Prop :=
  ∃ a b d : ℤ, 0 < a ∧ 0 < b ∧ 0 < d ∧
    d*(-n) = a*s.first.x + b*s.second.x ∧ d*(-m) = a*s.first.y + b*s.second.y

theorem Cone.index_cmp {s : Cone} {v w : Degree} {n m : ℤ} (hc : s.Contains n m)
    (h : s.bounds v w = true) :
    if s.ties v w then v.atIndex n m = w.atIndex n m else v.atIndex n m < w.atIndex n m := by
  obtain ⟨a,b,d,ha,hb,hd,hx,hy⟩ := hc
  obtain ⟨hf,hg⟩ := of_decide_eq_true h
  have hi : d*(w.atIndex n m-v.atIndex n m) =
      a*(s.first.dot v-s.first.dot w) + b*(s.second.dot v-s.second.dot w) := by
    dsimp [Degree.dot,Degree.atIndex]
    linear_combination (v.x-w.x)*hx + (v.y-w.y)*hy
  split
  · rename_i he
    obtain ⟨h₁,h₂⟩ := of_decide_eq_true he
    rw [h₁,h₂,sub_self,sub_self,mul_zero,mul_zero,add_zero] at hi
    exact (sub_eq_zero.mp ((mul_eq_zero.mp hi).resolve_left hd.ne')).symm
  · rename_i he
    have ht : s.first.dot w ≠ s.first.dot v ∨ s.second.dot w ≠ s.second.dot v := by
      by_contra! hn
      exact he (decide_eq_true hn)
    have pos : 0 < a*(s.first.dot v-s.first.dot w) + b*(s.second.dot v-s.second.dot w) := by
      rcases ht with ht | ht
      · exact add_pos_of_pos_of_nonneg (mul_pos ha (sub_pos.mpr (lt_of_le_of_ne hf ht)))
          (mul_nonneg hb.le (sub_nonneg.mpr hg))
      · exact add_pos_of_nonneg_of_pos (mul_nonneg ha.le (sub_nonneg.mpr hf))
          (mul_pos hb (sub_pos.mpr (lt_of_le_of_ne hg ht)))
    exact sub_pos.mp (pos_of_mul_pos_right (hi.symm ▸ pos) hd.le)

def degreeFrom (w : ℕ → Degree) (start : ℕ) : ℕ → ℕ → Degree
  | 0, _ => ⟨0,0⟩
  | N+1, code =>
    if code=0 then ⟨0,0⟩ else
      let t := degreeFrom w (start+1) N (code/256)
      let e := code%256
      if e=0 then t else ⟨(w start).x*e+t.x,(w start).y*e+t.y⟩

def monDegree (w : ℕ → Degree) (N code : ℕ) : Degree := degreeFrom w 0 N code

private theorem mon_from {z : ℕ → LaurentSeries K} {β : ℕ → K} (hκ : κ ≠ 0)
    {w : ℕ → Degree} {n m : ℤ}
    (h : ∀ i, At κ (z i) ((w i).atIndex n m) (β i)) (N code start : ℕ)
    (hb : code < 256^N) :
    At κ (mono (fun i => z (start+i)) code) ((degreeFrom w start N code).atIndex n m)
      (mono (fun i => β (start+i)) code) := by
  induction N generalizing code start with
  | zero =>
    have : code = 0 := by simpa using hb
    simpa [this,degreeFrom,Degree.atIndex,mono_zero] using At.constant κ (1 : K)
  | succ N ih =>
    by_cases hz : code=0
    · simpa [hz,degreeFrom,Degree.atIndex,mono_zero] using At.constant κ (1 : K)
    have hd : code/256 < 256^N := (Nat.div_lt_iff_lt_mul (by decide)).mpr (by simpa [pow_succ] using hb)
    have ht := ih (code/256) (start+1) hd
    rw [ChartCalc.Expr.mono_uncons,ChartCalc.Expr.mono_uncons (fun i => β (start+i))]
    have ez : (fun i => z (start+(i+1))) = (fun i => z (start+1+i)) := by
      funext i; congr 1; omega
    have eb : (fun i => β (start+(i+1))) = (fun i => β (start+1+i)) := by
      funext i; congr 1; omega
    rw [ez,eb,Nat.add_zero]
    by_cases he : code%256 = 0
    · simpa [degreeFrom,hz,he] using ht
    · simp only [degreeFrom,if_neg hz,if_neg he]
      convert ((h start).pow_nat hκ (code%256)).mul ht hκ using 1
      dsimp [Degree.atIndex]
      ring

private theorem mon_at {z : ℕ → LaurentSeries K} {β : ℕ → K} (hκ : κ ≠ 0)
    {w : ℕ → Degree} {n m : ℤ}
    (h : ∀ i, At κ (z i) ((w i).atIndex n m) (β i)) (N code : ℕ) (hb : code < 256^N) :
    At κ (mono z code) ((monDegree w N code).atIndex n m) (mono β code) := by
  simpa [monDegree] using mon_from hκ h N code 0 hb

theorem polynomial_face {z : ℕ → LaurentSeries K} {β : ℕ → K} (hκ : κ ≠ 0)
    {w : ℕ → Degree} {n m : ℤ} {s : Cone} {v : Degree}
    (h : ∀ i, At κ (z i) ((w i).atIndex n m) (β i)) (hc : s.Contains n m)
    (N : ℕ) (P : CPoly)
    (hb : P.all (fun t => decide (t.2 < 256^N) && s.bounds v (monDegree w N t.2)) = true) :
    At κ (eval z P) (v.atIndex n m) (eval β (P.filter fun t => s.ties v (monDegree w N t.2))) := by
  induction P with
  | nil => simpa [eval] using At.zero κ (v.atIndex n m)
  | cons t P ih =>
    obtain ⟨ht,hr⟩ := Bool.and_eq_true_iff.mp hb
    obtain ⟨hb',hw⟩ := Bool.and_eq_true_iff.mp ht
    have hterm := mon_at hκ h N t.2 (of_decide_eq_true hb')
    have hi : At κ (t.1 : LaurentSeries K) 0 (t.1 : K) := by
      rw [← map_intCast (C : K →+* LaurentSeries K)]
      exact At.constant _ _
    have hp := hi.mul hterm hκ
    rw [zero_add] at hp
    have hcmp := s.index_cmp hc hw
    by_cases he : s.ties v (monDegree w N t.2) = true
    · rw [if_pos he] at hcmp
      simp only [List.filter_cons,he,if_true,eval_cons]
      exact (hcmp ▸ hp).add (ih hr)
    · rw [if_neg he] at hcmp
      simp only [List.filter_cons,he,if_false,eval_cons]
      simpa using (hp.lower hcmp).add (ih hr)

end
end QS.LaurentBoundary
