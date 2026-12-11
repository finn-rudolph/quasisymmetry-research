module

public import QS.Proofs.HierarchyResidualSeries
public import QS.Lib.HierarchyPolynomial
import QS.Lib.CertSum

/-! Evaluation of sparse Laurent jets on the axis, including arclength
differentiation and decoding the frozen base-256 row format. -/

@[expose] public section

namespace QS.Hierarchy.Laurent
open DirectionalJets

def letter : ℕ → Poly ℕ
  | 0 => imaginary
  | 1 => curvature false 1
  | 2 => curvature true 1
  | 3 => curvature false (-1)
  | 4 => curvature true (-1)
  | n+5 => indet (n+5)

structure AxisUnits (v : ℕ → ℂ) : Prop where
  imag : v 0 = Complex.I
  k : v 1 ≠ 0
  kb : v 2 ≠ 0
  ki : v 3 = (v 1)⁻¹
  kbi : v 4 = (v 2)⁻¹

theorem unitsAt {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) : AxisUnits (x s) := by
  obtain ⟨a,b,c,e⟩ := d.axis.curvature s hs
  exact ⟨d.normalized.imaginary s hs,a,b,c,e⟩

noncomputable def axisEval (v : ℕ → ℂ) := eval (v 1) (v 2) v

theorem eval_letter {v : ℕ → ℂ} (u : AxisUnits v) (i : ℕ) : axisEval v (letter i) = v i := by
  match i with
  | 0 | 1 | 2 | 3 | 4 | n+5 => simp [axisEval,letter,u.imag,u.ki,u.kbi]

def sqPower (v : Quadratic.P) : ℕ → Quadratic.P
  | 0 => 1
  | n+1 => v * sqPower v n

theorem value_sqPower (x : ℕ → ℂ) (v : Quadratic.P) (n : ℕ) : (sqPower v n).value x = v.value x ^ n := by
  induction n <;> simp [sqPower, *, pow_succ', JetPoly.value]

def curvPower (p inv : ℕ) : ℤ → Quadratic.P
  | .ofNat n => sqPower (.atom p) n
  | .negSucc n => sqPower (.atom inv) (n+1)

theorem value_curvPower (x : ℕ → ℂ) (p inv : ℕ) (h : x inv = (x p)⁻¹) (z : ℤ) :
    (curvPower p inv z).value x = x p ^ z := by
  cases z <;> simp [curvPower,value_sqPower,JetPoly.value,h,zpow_negSucc,inv_pow]

def factorProduct : List ℕ → Quadratic.P
  | [] => 1
  | i :: is => .atom i * factorProduct is

theorem value_factorProduct (x : ℕ → ℂ) (is : List ℕ) :
    (factorProduct is).value x = (is.map x).prod := by
  induction is <;> simp [factorProduct, *, JetPoly.value]

def termJet (t : Term ℕ) : Quadratic.P :=
  .coeff t.2 * (curvPower 1 3 t.1.k * curvPower 2 4 t.1.kb *
    (if t.1.im then .atom 0 else 1) * factorProduct t.1.factors)

theorem value_termJet {x : ℕ → ℂ} (u : AxisUnits x) (t : Term ℕ) :
    (termJet t).value x = tval (x 1) (x 2) x t := by
  cases e : t.1.im <;>
    simp [termJet,tval,mval,e,value_curvPower _ _ _ u.ki,value_curvPower _ _ _ u.kbi,
      value_factorProduct,u.imag,JetPoly.value]

def differentiate (p : Poly ℕ) : Poly ℕ :=
  sumPolys (p.map fun t => compile letter (Quadratic.D (termJet t)))

theorem hasDerivAt_eval {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (p : Poly ℕ) :
    HasDerivAt (fun r => axisEval (x r) p) (axisEval (x s) (differentiate p)) s := by
  let u := unitsAt d hs
  have term (t : Term ℕ) :
      HasDerivAt (fun r => tval (x r 1) (x r 2) (x r) t)
        (axisEval (x s) (compile letter (Quadratic.D (termJet t)))) s := by
    have ev : (fun j => axisEval (x s) (letter j)) = x s := funext (eval_letter u)
    rw [axisEval,eval_compile _ _ u.k u.kb]
    change HasDerivAt _ ((Quadratic.D (termJet t)).value (fun j => axisEval (x s) (letter j))) s
    rw [ev]
    exact (d.axis.rate s hs (termJet t)).congr_of_eventuallyEq
      (Filter.eventuallyEq_of_mem (d.axis.isOpen.mem_nhds hs) (fun r hr => (value_termJet (unitsAt d hr) t).symm))
  simp only [axisEval,differentiate,eval_sumPolys,List.map_map,Function.comp_def]
  induction p with
  | nil => simpa using hasDerivAt_const s (0 : ℂ)
  | cons t ts ih => exact (term t).add ih

def decode {α : Type} [Ord α] [DecidableEq α] (v : ℕ → Poly α) (i : ℕ) :
    ℕ → ℕ → Poly α
  | 0,_ => scalar 1
  | n+1,m =>
    if m = 0 then scalar 1 else
      let pow := prodPolys (List.replicate (m % 256) (v i))
      mul pow (decode v (i+1) n (m/256))

theorem eval_decode {α : Type} [Ord α] [DecidableEq α] (k kb : ℂ) (hk : k ≠ 0) (hb : kb ≠ 0)
    (f : α → ℂ) (v : ℕ → Poly α) (i n m : ℕ) (h : m < 256^n) :
    eval k kb f (decode v i n m) = Cert.mono (fun j => eval k kb f (v (i+j))) m := by
  induction n generalizing i m with
  | zero =>
    have : m = 0 := by simpa using h
    simp [this,decode,Cert.mono_zero]
  | succ n ih =>
    by_cases hz : m = 0
    · simp [hz,decode,Cert.mono_zero]
    · have hd : m / 256 < 256^n := (Nat.div_lt_iff_lt_mul (by decide)).mpr (by simpa [pow_succ] using h)
      rw [decode,if_neg hz,eval_mul _ _ hk hb,eval_prodPolys _ _ hk hb,ih _ _ hd,ChartCalc.Expr.mono_uncons (fun j => eval k kb f (v (i+j))) m]
      simp [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm]

def row (p : Cert.CPoly) (den : ℕ) : Poly ℕ :=
  sumPolys (p.map fun t => mul (scalar ((t.1 : ℚ)/den)) (decode letter 0 34 t.2))

theorem eval_row {x : ℕ → ℂ} (u : AxisUnits x) (p : Cert.CPoly) (den : ℕ)
    (h : p.all (fun t => t.2 < 256^34) = true) :
    axisEval x (row p den) = jetValue p den x := by
  simp only [axisEval,row,eval_sumPolys,List.map_map,Function.comp_def,jetValue,Cert.eval]
  rw [div_eq_mul_inv,← List.sum_map_mul_right]
  apply congrArg List.sum
  apply List.map_congr_left
  intro t ht
  rw [eval_mul _ _ u.k u.kb,eval_scalar,eval_decode _ _ u.k u.kb _ _ _ _ _
    (of_decide_eq_true (List.all_eq_true.mp h t ht))]
  have e : (fun j => eval (x 1) (x 2) x (letter (0+j))) = x := by
    funext j; rw [Nat.zero_add]; exact eval_letter u j
  rw [e]
  push_cast
  ring

end QS.Hierarchy.Laurent
