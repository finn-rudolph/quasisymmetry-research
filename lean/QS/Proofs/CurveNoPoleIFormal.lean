module

public import QS.Proofs.CurveNoPoleISparse
public import QS.Lib.ChartExpressions
public import QS.Lib.CertRegularDerivative
import Mathlib.Tactic

/-! Verification of the normalized twisted jet letters as Laurent fractions
in q and independent Euler jet letters. Only q is inverted. -/

@[expose] public section
namespace QS.CurveNoPoleIProof.Formal
open Cert Cert.Place ChartCalc
noncomputable section

def degree (wall : Bool) : ℕ := if wall then 2 else 1
def tExpr (wall : Bool) := (ChartCalc.Expr.var 0).pow (degree wall)
def spin (wall : Bool) : ChartCalc.Expr := if wall then .mul (.var 17) (.invVar 0) else .var 17
def half : ChartCalc.Expr := .rat (1/2)
def mid : ChartCalc.Expr := .add (.var 1) ((.mul (.var 9) half : ChartCalc.Expr).neg)
def coordExpr (wall : Bool) (j : ℕ) : ChartCalc.Expr :=
  if j=0 then tExpr wall else if j=1 then .mul (.add mid (spin wall)) half
  else if j=2 then .mul (.add mid (spin wall).neg) half
  else if j=3 then .add (.var 1) ((.mul (.mul (.var 29) (tExpr wall)) half : ChartCalc.Expr).neg)
  else if 10 ≤ j ∧ j < 24 then .var (29+(j-10)) else .rat 0

def sigmaExpr (wall : Bool) : ChartCalc.Expr := .add (.mul (.var 29) (tExpr wall)) (.mul (.rat 2) (spin wall))

def velocity (j : ℕ) : Option Place.Poly :=
  if j = 0 then some (.variable 0) else if j ≤ 24 then
    if j%8 = 0 then none else some (.variable (j+1)) else some .zero

def velocities := (List.range 43).map velocity

def top (p : Frac) : Place.Poly := ⟨p.num,p.den⟩

def flow (wall : Bool) (p : Frac) : Option Frac := do
  let dp ← coeffDerivative [] velocities (top p)
  let v := dp.add ((top p).scale (-(p.depth:ℤ)))
  Frac.mul ⟨[(-1,256^9)],degree wall,0⟩ ⟨v.num,v.den,p.depth⟩

def prev (j : ℕ) := if j < 2 then 1+j else 24+j

def expected (wall : Bool) (v : ℕ → Frac) (j : ℕ) : Option Frac :=
  if j < 24 then (coordExpr wall j).compile 1
  else if j = 24 then flow wall (v 0)
  else if j = 25 then flow wall (v 3)
  else do
    let a := v (prev (j-26))
    let b ← flow wall a
    let s ← (sigmaExpr wall).compile 1
    let u ← s.mul a
    b.add 1 (if (j-26)%2 = 0 then u.neg else u)

def agrees (a : Option Frac) (b : Frac) : Bool := Id.run do
  let some p := a | return false
  if !(0<b.den) then return false
  let some q := p.add 1 b.neg | return false
  return q.num.isEmpty

variable {F : Type} [Field F] [CharZero F] [Algebra ℂ F]

theorem mono_q (x : ℕ → F) : mono x 1 = x 0 := mono_unit x 0

structure Motion (θ : FieldDerivation F) (x : ℕ → F) : Prop where
  q : θ (x 0) = x 0
  tail : ∀ j ≥ 43, θ (x j) = 0
  symbol : ∀ j < 43, ∀ p, velocity j = some p → 0 < p.den ∧ θ (x j) = p.value x

def fieldFlow (wall : Bool) (θ : FieldDerivation F) (x : ℕ → F) (z : F) := -(x 9)/(degree wall:F)*θ z

private theorem eig_pow (θ : FieldDerivation F) {q : F} (hq : θ q = q) (n : ℕ) :
    θ (q^n) = (n:F)*q^n := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ,θ.leibniz,ih,hq]; simp only [smul_eq_mul,Nat.cast_succ]; ring

theorem flow_spec {θ : FieldDerivation F} {x : ℕ → F} (h : Motion θ x) {wall : Bool}
    {p q : Frac} {z : F} (hp : p.Represents x 1 z) (he : flow wall p = some q) :
    q.Represents x 1 (fieldFlow wall θ x z) := by
  obtain ⟨dp,hdp,hq⟩ := Option.bind_eq_some_iff.mp he
  let s := dp.add ((top p).scale (-(p.depth:ℤ)))
  have hr := coeffDerivative_spec θ x (ps := []) (by simp) (by simp)
    (ds := velocities) (fun j hj => h.tail j (by simpa [velocities] using hj))
    (fun j u hj => by
      have H := List.getElem?_eq_some_iff.mp hj
      have hj' : j < 43 := by simpa [velocities] using H.1
      apply h.symbol j hj'
      simpa [velocities,hj'] using H.2) hp.1 hdp
  have hs : 0 < s.den := add_den hr.1 (scale_den _ hp.1)
  have htop : (top p).value x = z*(x 0)^p.depth := by
    change eval x p.num / (p.den:F) = _
    rw [hp.2,mono_q]
    field_simp [Nat.cast_ne_zero.mpr hp.1.ne']
  have hs' : s.value x = θ z*(x 0)^p.depth := by
    rw [show s.value x = _ from add_value hr.1 (scale_den (p := top p) (-(p.depth:ℤ)) hp.1) x,hr.2,value_scale,htop,θ.leibniz,eig_pow θ h.q]
    simp [smul_eq_mul]; ring
  have rep : (⟨s.num,s.den,p.depth⟩ : Frac).Represents x 1 (θ z) := by
    refine ⟨hs,?_⟩
    dsimp only
    rw [mono_q]
    change eval x s.num / (s.den:F) = _ at hs'
    linear_combination (div_eq_iff (Nat.cast_ne_zero.mpr hs.ne')).mp hs'
  have dg : 0 < degree wall := by cases wall <;> decide
  have factor : (⟨[(-1,256^9)],degree wall,0⟩ : Frac).Represents x 1 (-(x 9)/(degree wall:F)) := by
    refine ⟨dg,?_⟩
    rw [eval_cons,mono_unit]; simp [Nat.cast_ne_zero.mpr dg.ne']
  exact factor.mul rep hq

theorem agrees_spec {x : ℕ → F} (hx : x 0 ≠ 0) {a : Option Frac} {b : Frac} {z : F}
    (hr : ∀ p, a = some p → p.Represents x 1 z) (hc : agrees a b = true) : b.Represents x 1 z := by
  cases ha : a with
  | none => simp [agrees,ha] at hc
  | some p =>
    have hp := hr p ha
    simp only [agrees,ha,Id.run] at hc
    split at hc
    · contradiction
    rename_i hd
    simp only [Bool.not_eq_true',Bool.not_eq_false,decide_eq_true_eq] at hd
    split at hc
    rotate_left
    · contradiction
    rename_i q hq
    let t := eval x b.num/((b.den:F)*(x 0)^b.depth)
    have hb : b.Represents x 1 t := by
      refine ⟨hd,?_⟩
      rw [mono_q]
      dsimp only [t]; field_simp [Nat.cast_ne_zero.mpr hd.ne',pow_ne_zero _ hx]
    have e := (hp.add hb.neg hq).eq_zero (by simpa only [mono_q] using hx) hc
    rw [← sub_eq_add_neg,sub_eq_zero] at e
    exact e ▸ hb

structure Letters (wall : Bool) (θ : FieldDerivation F) (x y : ℕ → F) : Prop where
  base : ∀ i < 24, (coordExpr wall i).value x = y i
  t : fieldFlow wall θ x (y 0) = y 24
  a : fieldFlow wall θ x (y 3) = y 25
  jet : ∀ j < 12, fieldFlow wall θ x (y (prev j)) +
    (if j%2=0 then -(sigmaExpr wall).value x else (sigmaExpr wall).value x)*y (prev j) = y (26+j)
  tail : ∀ j ≥ 38, y j = 0

theorem all_args {θ : FieldDerivation F} {x y : ℕ → F} {v : ℕ → Frac} {wall : Bool}
    (h : Motion θ x) (hy : Letters wall θ x y) (hx : x 0 ≠ 0)
    (hc : ∀ i < 38, agrees (expected wall v i) (v i) = true)
    (htail : ∀ i ≥ 38, v i = ⟨[],1,0⟩) (j : ℕ) : (v j).Represents x 1 (y j) := by
  have hq : mono x 1 ≠ 0 := by rwa [mono_q]
  induction j using Nat.strong_induction_on with
  | ind j ih =>
    by_cases hj : j < 38
    · apply agrees_spec hx _ (hc j hj)
      intro p hp
      unfold expected at hp
      split at hp
      next hj' => rw [← hy.base _ hj']; exact ChartCalc.Expr.compile_spec x hq _ hp
      split at hp
      next hj' => subst j; rw [← hy.t]; exact flow_spec h (ih 0 (by decide)) hp
      split at hp
      next hj' => subst j; rw [← hy.a]; exact flow_spec h (ih 3 (by decide)) hp
      rename_i h24 h25
      let k := j-26
      have he : 26+k = j := by dsimp [k]; omega
      have hk : k < 12 := by omega
      have hprev : prev k < j := by unfold prev; split <;> omega
      obtain ⟨b,hb,s,hs,u,hu,hp⟩ := (by
        simpa only [Option.bind_eq_bind,Option.bind_eq_some_iff] using hp :
        ∃ b, flow wall (v (prev k)) = some b ∧ ∃ s, (sigmaExpr wall).compile 1 = some s ∧
        ∃ u, s.mul (v (prev k)) = some u ∧ b.add 1 (if k%2=0 then u.neg else u) = some p)
      have B := flow_spec h (ih _ hprev) hb
      have U := (ChartCalc.Expr.compile_spec x hq _ hs).mul (ih _ hprev) hu
      have hh := hy.jet k hk
      rw [he] at hh
      rw [← hh]
      by_cases even : k%2=0
      · rw [if_pos even,neg_mul]
        rw [if_pos even] at hp
        exact B.add U.neg hp
      · rw [if_neg even]
        rw [if_neg even] at hp
        exact B.add U hp
    · rw [htail j (by omega),hy.tail j (by omega)]
      exact ⟨by decide,by simp⟩

end
end QS.CurveNoPoleIProof.Formal
