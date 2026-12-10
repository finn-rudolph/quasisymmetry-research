module

public import QS.Proofs.ChartRowModel
import QS.Proofs.Bridge_example
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Along a solution of the chart field the normalized jets are the recursively differentiated
chart polynomials. The two barred and unbarred recursions require only the logarithmic derivative. -/

public section

namespace QS.ChartRows

open ChartCalc TStar

private theorem eval_fieldExpr (v : ℕ → ℂ) (i : Coord) :
    (fieldExpr i).evalWith v (fun _ => 0) = (fieldTable i).eval (fun l => v l.val) := by
  have pair : ∀ as, ((Expr.pairSum as).map (Expr.evalWith v (fun _ => 0))).sum =
      (as.map (Expr.evalWith v (fun _ => 0))).sum := by
    intro as
    induction as using Expr.pairSum.induct with
    | case1 a b as ih => simp [Expr.pairSum, Expr.evalWith, ih, add_assoc]
    | case2 as h => cases as with
      | nil => rfl
      | cons a as => cases as with
        | nil => rfl
        | cons b bs => exact (h a b bs rfl).elim
  have sum (n : ℕ) (as : List Expr) : (Expr.sumAux n as).evalWith v (fun _ => 0) =
      (as.map (Expr.evalWith v (fun _ => 0))).sum := by
    induction n generalizing as with
    | zero =>
      induction as with
      | nil => simp [Expr.sumAux, Expr.evalWith]
      | cons a as ih => simpa [Expr.sumAux, Expr.evalWith] using congrArg ((a.evalWith v (fun _ => 0)) + ·) ih
    | succ n ih =>
      rcases as with _ | ⟨a, _ | ⟨b, as⟩⟩ <;> simp [Expr.sumAux, Expr.evalWith, ih, pair, add_assoc]
  have prod (as : List Expr) : (as.foldr Expr.mul (.rat 1)).evalWith v (fun _ => 0) =
      (as.map (Expr.evalWith v (fun _ => 0))).prod := by
    induction as with
    | nil => simp [Expr.evalWith]
    | cons a as ih => simp [Expr.evalWith, ih]
  simp [fieldExpr, Expr.chart, Expr.chartMon, Expr.evalWith, Expr.sum, sum, prod, List.map_map,
    Function.comp_def, TermTable.eval, TermTable.numerator]

/-- Values for the ten moving letters, followed by the constant parameters in frozen order. -/
@[expose] noncomputable def alphabet (p : Coord → ℂ) (k : Constants ℂ) : ℕ → ℂ
  | 0 => p .t
  | 1 => p .c
  | 2 => p .d
  | 3 => p .a
  | 4 => p .u
  | 5 => p .v
  | 6 => p .eta
  | 7 => (p .t)⁻¹
  | 8 => (p .c)⁻¹
  | 9 => (p .d)⁻¹
  | j + 10 => [k.dl, k.hF, k.hFF, k.hFFF, k.hFFFF, k.omF, k.omG, k.lFF, k.lFG, k.lGG,
      k.mFFF, k.mFFG, k.mFGG, k.mGGG][j]?.getD 0

theorem alphabet_symbols (p : Coord → ℂ) (k : Constants ℂ) :
    (fun l : Fin 24 => alphabet p k l.val) =
    symbols (p .t) (p .c) (p .d) (p .a) (p .u) (p .v) (p .eta) (p .t)⁻¹ (p .c)⁻¹ (p .d)⁻¹ id k := by
  funext l; fin_cases l <;> rfl

theorem eval_fieldExpr_at_point {p : Coord → ℂ} {φ : ChartRing →ₐ[ℂ] ℂ} (hφ : IsChartPoint φ p)
    (k : Constants ℂ) (i : Coord) :
    (fieldExpr i).evalWith (alphabet p k) (fun _ => 0) = φ (D k (coord i)) := by
  rw [eval_fieldExpr, alphabet_symbols, hφ.map_D_coord]; rfl

private theorem alphabet_flow {P : ℝ → Coord → ℂ} {k : Constants ℂ} {s : ℝ}
    (hP : ∀ i, HasDerivAt (fun r => P r i) ((fieldExpr i).evalWith (alphabet (P s) k) (fun _ => 0)) s)
    (hpos : ∀ j, P s (position j) ≠ 0) (j : ℕ) :
    HasDerivAt (fun r => alphabet (P r) k j) (Expr.slope (alphabet (P s) k) (fun _ => 0) (flow j)) s := by
  match j with
  | 0 => exact hP .t
  | 1 => exact hP .c
  | 2 => exact hP .d
  | 3 => exact hP .a
  | 4 => exact hP .u
  | 5 => exact hP .v
  | 6 => exact hP .eta
  | 7 =>
    convert (hP .t).inv (hpos 0) using 1 <;> first | rfl | (simp [flow, Expr.slope, invSlope, Expr.evalWith, alphabet, div_eq_mul_inv]; ring)
  | 8 =>
    convert (hP .c).inv (hpos 1) using 1 <;> first | rfl | (simp [flow, Expr.slope, invSlope, Expr.evalWith, alphabet, div_eq_mul_inv]; ring)
  | 9 =>
    convert (hP .d).inv (hpos 2) using 1 <;> first | rfl | (simp [flow, Expr.slope, invSlope, Expr.evalWith, alphabet, div_eq_mul_inv]; ring)
  | j + 10 => exact hasDerivAt_const _ _

/-- The j-th ordinary derivative of q is q times the normalized expression obtained by
applying (D + q'/q) j times to 1. Equality on an open interval is used in the induction. -/
theorem iteratedDeriv_eq_jetExpr {P : ℝ → Coord → ℂ} {I : Set ℝ} (hI : IsOpen I) (k : Constants ℂ)
    (hP : ∀ s ∈ I, ∀ i, HasDerivAt (fun r => P r i)
      ((fieldExpr i).evalWith (alphabet (P s) k) (fun _ => 0)) s)
    (hpos : ∀ s ∈ I, ∀ j, P s (position j) ≠ 0) (barred : Bool) {q : ℝ → ℂ}
    (hq : ∀ s ∈ I, HasDerivAt q (q s * alphabet (P s) k (if barred then 5 else 4)) s)
    (n : ℕ) : ∀ s ∈ I, iteratedDeriv n q s = q s * (jetExpr barred n).evalWith (alphabet (P s) k) (fun _ => 0) := by
  induction n with
  | zero => intro s hs; simp [iteratedDeriv_zero, jetExpr, Expr.evalWith]
  | succ n ih =>
    intro s hs
    let v r := alphabet (P r) k
    let e := jetExpr barred n
    have h := (hq s hs).mul (Expr.hasDerivAt_evalWith v (fun _ _ => 0) s flow (fun _ => none)
      (alphabet_flow (hP s hs) (hpos s hs)) (fun _ => hasDerivAt_const _ _) e)
    have he : (iteratedDeriv n q) =ᶠ[nhds s] (q * fun r => e.evalWith (v r) (fun _ => 0)) :=
      Filter.eventuallyEq_of_mem (hI.mem_nhds hs) ih
    rw [iteratedDeriv_succ, he.deriv_eq, h.deriv]
    cases n with
    | zero => simp [e, jetExpr, Expr.evalWith, Expr.differentiate, Expr.slope, v]
    | succ n =>
      change _ = q s * (jetExpr barred (n+2)).evalWith (v s) (fun _ => 0)
      rw [jetExpr]
      change _ = q s * (match e.differentiate flow (fun _ => none) with
        | none => (Expr.var (if barred then 5 else 4)).mul e
        | some f => f.add ((Expr.var (if barred then 5 else 4)).mul e)).evalWith _ _
      cases hd : e.differentiate flow (fun _ => none) <;> simp [hd, Expr.slope, Expr.evalWith, v] <;> ring

end QS.ChartRows
