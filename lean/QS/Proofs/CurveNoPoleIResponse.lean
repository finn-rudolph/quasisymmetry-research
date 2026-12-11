module

public import QS.Proofs.CurveNoPoleIFirstData
public import QS.Proofs.CurveNoPoleISparse
public import QS.Lib.QuadraticSeriesJet
import Mathlib.Tactic

/-! Specialization of the first formal coefficient at the residue and its
Euler-jet variations. Both components are evaluated over the complex numbers. -/

@[expose] public section
namespace QS.CurveNoPoleIProof.Response
open Cert ChartCalc ChartCalc.QuadraticJet
noncomputable section

structure Pair where
  base : Expr
  tangent : Expr

def Pair.constant (e : Expr) : Pair := ⟨e,.rat 0⟩
def Pair.plus (u v : Pair) : Pair := ⟨QuadraticJet.plus u.base v.base,QuadraticJet.plus u.tangent v.tangent⟩
def Pair.times (u v : Pair) : Pair :=
  ⟨QuadraticJet.times u.base v.base,
   QuadraticJet.plus (QuadraticJet.times u.base v.tangent) (QuadraticJet.times u.tangent v.base)⟩
def Pair.pow (u : Pair) : ℕ → Pair
  | 0 => .constant (.rat 1)
  | n+1 => (u.pow n).times u

def Pair.dual (x : ℕ → ℂ) (p : Pair) : DualNumber ℂ := tangentPair (p.base.value x) (p.tangent.value x)

theorem Pair.dual_plus (x : ℕ → ℂ) (a b : Pair) : (a.plus b).dual x = a.dual x + b.dual x := by
  simp only [dual,Pair.plus,plus_value]
  rfl

theorem Pair.dual_times (x : ℕ → ℂ) (a b : Pair) : (a.times b).dual x = a.dual x * b.dual x := by
  simp only [dual,Pair.times,plus_value,times_value]
  rfl

theorem Pair.dual_pow (x : ℕ → ℂ) (a : Pair) (n : ℕ) : (a.pow n).dual x = (a.dual x)^n := by
  induction n with
  | zero => simp [pow,dual,constant,Expr.value]; rfl
  | succ _ ih => rw [pow,dual_times,ih,pow_succ]

def mon (z : ℕ → Pair) : ℕ → ℕ → Pair
  | 0,_ => .constant (.rat 1)
  | n+1,m => if m = 0 then .constant (.rat 1) else
    let b := mon (fun j => z (j+1)) n (m/256)
    if m%256 = 0 then b else ((z 0).pow (m%256)).times b

theorem mon_dual (x : ℕ → ℂ) (z : ℕ → Pair) (n m : ℕ) (hm : m < 256^n) :
    (mon z n m).dual x = mono (fun j => (z j).dual x) m := by
  induction n generalizing m z with
  | zero => have : m = 0 := by simpa using hm
            subst m; simp [mon,mono_zero,Pair.dual,Pair.constant,Expr.value]; rfl
  | succ n ih =>
    by_cases h0 : m = 0
    · subst m; simp [mon,mono_zero,Pair.dual,Pair.constant,Expr.value]; rfl
    have hdiv := (Nat.div_lt_iff_lt_mul (by decide : 0<256)).mpr (show m < 256^n*256 by simpa [pow_succ] using hm)
    rw [Expr.mono_uncons,mon,if_neg h0]
    split
    next hz => simp [hz,ih _ _ hdiv]
    next _ => rw [Pair.dual_times,Pair.dual_pow,ih _ _ hdiv]

def poly (z : ℕ → Pair) : CPoly → Pair
  | [] => .constant (.rat 0)
  | (c,m)::ts => ((Pair.constant (.rat c)).times (mon z 43 m)).plus (poly z ts)

theorem poly_dual (x : ℕ → ℂ) (z : ℕ → Pair) (p : CPoly) (hp : p.all (fun t => t.2 < 256^43) = true) :
    (poly z p).dual x = eval (fun j => (z j).dual x) p := by
  induction p with
  | nil => simp [poly,Pair.dual,Pair.constant,Expr.value]; rfl
  | cons t ts ih =>
    obtain ⟨c,m⟩ := t
    obtain ⟨ht,hp⟩ := Bool.and_eq_true_iff.mp hp
    rw [poly,Pair.dual_plus,Pair.dual_times,mon_dual _ _ _ _ (of_decide_eq_true ht),ih hp,eval_cons]
    congr 2
    simp only [Pair.dual,Pair.constant,Expr.value,Rat.cast_intCast,Rat.cast_zero]
    exact (map_intCast (TrivSqZeroExt.inlAlgHom ℂ ℂ ℂ) c)

def jets (ch : FiniteChart) (i : ℕ) : Pair :=
  if i = 0 then .constant (.rat 0) else if i ≤ 24 then
    let k := (i-1)/8
    let j := (i-1)%8
    let a : Expr := if k = 0 then .rat 1 else if k = 1 then .rat ch.ratio else .var 24
    ⟨if j = 0 then a else .rat 0, times ((Expr.var 28).pow j) (.var (25+k))⟩
  else if 29 ≤ i ∧ i < 43 then .constant (.var i) else .constant (.rat 0)

def gradient (r : Indicial.Row) : Expr :=
  Expr.sum ((List.range 3).map fun j =>
    .mul (.raw .var 43 (r.grad ⟨j%3,by omega⟩) 1) (.var (25+j)))

def equalScaled (p : Expr) (a : ℕ) (q : Expr) (b : ℕ) : Bool :=
  ((p.mul (.rat a)).add ((q.mul (.rat b)).neg)).zeroCheck 0

theorem equalScaled_spec (x : ℕ → ℂ) {p q : Expr} {a b : ℕ} (h : equalScaled p a q b = true) :
    p.value x*a = q.value x*b := by
  have H := Expr.value_zero_of_check x (B := 0) (by simp [mono_zero]) _ h
  exact sub_eq_zero.mp (by simpa [Expr.value,← sub_eq_add_neg] using H)

def check (ch : FiniteChart) (f : CPoly) (fd : ℕ) (r : Indicial.Row) : Bool :=
  let u := poly (jets ch) f
  0 < fd && f.all (fun t => t.2 < 256^43) && r.lead.num.all (fun t => t.2 < 256^43) &&
    (List.range 3).all (fun j => (r.grad ⟨j%3,by omega⟩).all fun t => t.2 < 256^43) &&
    (r.lead.num.isEmpty || equalScaled u.base r.lead.den (.raw .var 43 r.lead.num 1) fd) &&
    ((List.range 3).all (fun j => (r.grad ⟨j%3,by omega⟩).isEmpty) || equalScaled u.tangent r.den (gradient r) fd)

theorem spec {ch : FiniteChart} {f : CPoly} {fd : ℕ} {r : Indicial.Row} (x : ℕ → ℂ)
    (hc : check ch f fd r = true) (hf : eval (fun j => (jets ch j).dual x) f = 0) :
    eval x r.lead.num = 0 ∧
    eval x (r.grad 0)*x 25 + eval x (r.grad 1)*x 26 + eval x (r.grad 2)*x 27 = 0 := by
  simp only [check,Bool.and_eq_true,decide_eq_true_eq,Bool.or_eq_true] at hc
  obtain ⟨⟨⟨⟨⟨hfd,hf0⟩,hr0⟩,hrg⟩,hb⟩,ht⟩ := hc
  let u := poly (jets ch) f
  have he : u.dual x = 0 := (poly_dual x _ f hf0).trans hf
  have base : u.base.value x = 0 := congrArg TrivSqZeroExt.fst he
  have tangent : u.tangent.value x = 0 := congrArg TrivSqZeroExt.snd he
  have hn : (fd:ℂ) ≠ 0 := by exact_mod_cast hfd.ne'
  have raw (p : CPoly) (h : p.all (fun t => t.2 < 256^43) = true) :
      (Expr.raw .var 43 p 1).value x = eval x p := by simpa [Expr.value] using Expr.raw_value x .var 43 p 1 h
  constructor
  · rcases hb with h | h
    · simp [List.isEmpty_iff.mp h]
    · have ee := equalScaled_spec x h
      change u.base.value x*_ = _ at ee
      rw [base,zero_mul,raw _ hr0] at ee
      exact (mul_eq_zero.mp ee.symm).resolve_right hn
  · have gr (i : Fin 3) : (r.grad i).all (fun t => t.2 < 256^43) = true := by
      simpa [Nat.mod_eq_of_lt i.isLt] using List.all_eq_true.mp hrg i.val (List.mem_range.mpr i.isLt)
    rcases ht with h | h
    · have z (i : Fin 3) := List.isEmpty_iff.mp (List.all_eq_true.mp h i.val (List.mem_range.mpr i.isLt))
      simp [show r.grad 0 = [] from z 0,show r.grad 1 = [] from z 1,show r.grad 2 = [] from z 2]
    · have ee := equalScaled_spec x h
      change u.tangent.value x*_ = _ at ee
      rw [tangent,zero_mul] at ee
      have hz := (mul_eq_zero.mp ee.symm).resolve_right hn
      rw [gradient,Expr.sum_value] at hz
      change (Expr.raw .var 43 (r.grad 0) 1).value x*x 25 +
        ((Expr.raw .var 43 (r.grad 1) 1).value x*x 26 +
        ((Expr.raw .var 43 (r.grad 2) 1).value x*x 27 + 0)) = 0 at hz
      rw [raw _ (gr 0),raw _ (gr 1),raw _ (gr 2)] at hz
      linear_combination hz

end
end QS.CurveNoPoleIProof.Response
