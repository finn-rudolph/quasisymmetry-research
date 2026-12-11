module

public import QS.Proofs.CurveNoPoleIIIDescent
public import QS.Proofs.TypeIIFractionalCoefficient
import Mathlib.Tactic

/-! Regular expressions for the normalized chart. Euler differentiation acts on
the constant and the first fractional coefficient with eigenvalues 0 and d/n. -/

@[expose] public section
namespace QS.CurveNoPoleIIIProof
open ChartCalc ChartCalc.QuadraticJet TStar TStar.TypeIIJets
noncomputable section

inductive RegularExpr where
  | input (i : Fin 3)
  | profile (i : Fin 14)
  | rat (a : ℚ)
  | parameter
  | add (u v : RegularExpr)
  | mul (u v : RegularExpr)
  | euler (u : RegularExpr)

namespace RegularExpr
variable {k : Constants ℂ}

def series (g : RamifiedChart k) : RegularExpr → PowerSeries ℂ
  | .input i => g.A i
  | .profile i => PowerSeries.C (profiles k i)
  | .rat a => PowerSeries.C (a : ℂ)
  | .parameter => PowerSeries.X^g.n
  | .add u v => series g u + series g v
  | .mul u v => series g u * series g v
  | .euler u => eulerN g.n (series g u)

def jet : RegularExpr → Jet
  | .input i => ⟨.var (24+i),.var (27+i),.rat 0⟩
  | .profile i => .constant (.var (31+i))
  | .rat a => .constant (.rat a)
  | .parameter => .constant (.rat 0)
  | .add u v => (jet u).add (jet v)
  | .mul u v => (jet u).mul (jet v)
  | .euler u => ⟨.rat 0,times (.var 30) (jet u).c1,.rat 0⟩

def env (g : RamifiedChart k) (d j : ℕ) : ℂ :=
  if h : 24 ≤ j ∧ j < 27 then PowerSeries.coeff 0 (g.A ⟨j-24,by omega⟩)
  else if h : 27 ≤ j ∧ j < 30 then PowerSeries.coeff d (g.A ⟨j-27,by omega⟩)
  else if j = 30 then (d : ℂ)/g.n
  else if h : 31 ≤ j ∧ j < 45 then profiles k ⟨j-31,by omega⟩ else 0

theorem env_head (g : RamifiedChart k) (d : ℕ) (i : Fin 3) :
    env g d (24+i) = PowerSeries.coeff 0 (g.A i) := by
  fin_cases i <;> rfl
theorem env_first (g : RamifiedChart k) (d : ℕ) (i : Fin 3) :
    env g d (27+i) = PowerSeries.coeff d (g.A i) := by
  fin_cases i <;> rfl
theorem env_profile (g : RamifiedChart k) (d : ℕ) (i : Fin 14) :
    env g d (31+i) = profiles k i := by
  fin_cases i <;> rfl
theorem env_rho (g : RamifiedChart k) (d : ℕ) : env g d 30 = (d : ℂ)/g.n := by simp [env]

theorem model (g : RamifiedChart k) {d : ℕ} (hd : ¬g.n ∣ d)
    (hA : ∀ i, PowerSeries.SparseBelow g.n d (g.A i)) (u : RegularExpr) :
    FractionalJet g.n d (env g d) u.jet (u.series g) := by
  have hd0 : d ≠ 0 := fun h => hd (h ▸ dvd_zero _)
  induction u with
  | input i => exact ⟨hA i,env_head g d i,env_first g d i⟩
  | profile i =>
    exact ⟨PowerSeries.SparseBelow.C _,by simp [jet,Jet.constant,Expr.value,series,env_profile],
      by simp [jet,Jet.constant,Expr.value,series,PowerSeries.coeff_C,hd0]⟩
  | rat a =>
    exact ⟨PowerSeries.SparseBelow.C _,by simp [jet,Jet.constant,Expr.value,series],
      by simp [jet,Jet.constant,Expr.value,series,PowerSeries.coeff_C,hd0]⟩
  | parameter =>
    exact ⟨PowerSeries.SparseBelow.X_pow,
      by simp [jet,Jet.constant,Expr.value,series,Ne.symm g.hn.ne'],
      by simp [jet,Jet.constant,Expr.value,series,PowerSeries.coeff_X_pow,show d ≠ g.n from fun h => hd (h ▸ dvd_refl _)]⟩
  | add u v hu hv =>
    exact ⟨hu.sparse.add hv.sparse,by simp [jet,Jet.add,plus_value,hu.const_eq,hv.const_eq,series],
      by simp [jet,Jet.add,plus_value,hu.coeff_eq,hv.coeff_eq,series]⟩
  | mul u v hu hv =>
    exact ⟨hu.sparse.mul hv.sparse,by simp [jet,Jet.mul,times_value,hu.const_eq,hv.const_eq,series],
      by simp only [jet,Jet.mul,plus_value,times_value,hu.const_eq,hv.const_eq,hu.coeff_eq,hv.coeff_eq,series,
        hu.sparse.coeff_mul hv.sparse hd]⟩
  | euler u hu =>
    exact ⟨(PowerSeries.SparseBelow.C _).mul hu.sparse.euler,
      by simp [jet,Expr.value,series,eulerN,PowerSeries.coeff_euler],
      by simp only [jet,times_value,Expr.value,env_rho,hu.coeff_eq,series,eulerN,
           PowerSeries.coeff_C_mul,PowerSeries.coeff_euler]; ring⟩

def pow (a : RegularExpr) : ℕ → RegularExpr
  | 0 => .rat 1
  | k+1 => .mul (pow a k) a

theorem series_pow (g : RamifiedChart k) (a : RegularExpr) (j : ℕ) :
    (a.pow j).series g = (a.series g)^j := by
  induction j with
  | zero => simp [pow,series]
  | succ j ih => simp [pow,series,ih,pow_succ]

def sub (u v : RegularExpr) := u.add ((rat (-1)).mul v)
def half (u : RegularExpr) := (rat (1/2)).mul u
def speed := (rat (-1/2)).mul (input 1)
def c := half (((input 0).sub ((input 1).half)).add (input 2))
def b := half (((input 0).sub ((input 1).half)).sub (input 2))
def a := (input 0).sub ((profile 0).mul ((parameter.pow 3).half))
def sigma := ((profile 0).mul (parameter.pow 3)).add ((rat 2).mul (input 2))
def diff (m : ℕ) (u : RegularExpr) := speed.mul (u.euler.sub ((rat m).mul u))
def twist (left : Bool) : ℕ → RegularExpr
  | 0 => if left then c else b
  | j+1 =>
    let u := twist left j
    if left then (diff (j+1) u).sub (sigma.mul u)
    else (diff (j+1) u).add (sigma.mul u)

def letter (j : ℕ) : RegularExpr :=
  match j with
  | 0 => rat 1
  | 1 => c
  | 2 => b
  | 3 => a
  | 24 => (rat (-1)).mul (input 1)
  | 25 => diff 1 a
  | j =>
    if h : 10 ≤ j ∧ j < 24 then profile ⟨j-10,by omega⟩
    else if 26 ≤ j then twist ((j-26)%2 == 0) ((j-26)/2+1) else rat 0

def weight (j : ℕ) : ℤ :=
  if j = 0 then -2 else if j < 4 then 1 else if j < 24 then 0
  else if j = 24 then -1 else if j = 25 then 2 else ((j-26)/2 : ℕ)+2

end RegularExpr
end
end QS.CurveNoPoleIIIProof
