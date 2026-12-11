module

public import QS.Proofs.CurveNoPoleIGerm
public import QS.Lib.CertTwistedLetters
import QS.Lib.CertBranchEval

/-! The letters in the stored finite charts evaluate to the actual chart coordinates,
their derivatives and their Bishop jets wherever the cleared polynomials use them. -/

@[expose] public section
namespace QS.CurveNoPoleIProof
open Cert Cert.Place Cert.Data TStar HahnSeries LaurentSeries
noncomputable section
namespace FiniteChart

def tExpr : FiniteChart → Expr
  | .boundedOne => M155Alt1R1FiniteSeries.chart_t
  | .boundedTwo => M155Alt1R2FiniteSeries.chart_t
  | .wallFourThirds => M155Alt1R43SqrtFiniteSeries.chart_t
  | .wallTwo => M155Alt1R2SqrtFiniteW2ne1Series.chart_t
  | .wallPlus => M155Alt1R2SqrtFiniteW0p1Series.chart_t
  | .wallMinus => M155Alt1R2SqrtFiniteW0m1Series.chart_t

def wExpr : FiniteChart → Expr
  | .boundedOne | .boundedTwo => .input 2
  | .wallFourThirds => M155Alt1R43SqrtFiniteSeries.chart_w
  | .wallTwo => M155Alt1R2SqrtFiniteW2ne1Series.chart_w
  | .wallPlus => M155Alt1R2SqrtFiniteW0p1Series.chart_w
  | .wallMinus => M155Alt1R2SqrtFiniteW0m1Series.chart_w

def half : Expr := .coeff ⟨[(1,0)],2⟩
def two : Expr := .coeff ⟨[(2,0)],1⟩
def profile (ch : FiniteChart) (i : ℕ) : Expr := .coeff ⟨Branch.coord (ch.deltaSlot+i),1⟩
def sumCD : Expr := .add (.input 0) (.neg (.mul (.input 1) half))
def cExpr (ch : FiniteChart) : Expr := .mul (.add sumCD ch.wExpr) half
def dExpr (ch : FiniteChart) : Expr := .mul (.add sumCD (.neg ch.wExpr)) half
def aExpr (ch : FiniteChart) : Expr := .add (.input 0) (.neg (.mul (.mul (ch.profile 0) ch.tExpr) half))
def sigmaExpr (ch : FiniteChart) : Expr :=
  .add (.mul (ch.profile 0) ch.tExpr) (.mul two (.add ch.cExpr (.neg ch.dExpr)))

def image (ch : FiniteChart) (i : ℕ) : Expr :=
  if i = 0 then ch.tExpr else if i = 1 then ch.cExpr else if i = 2 then ch.dExpr else
  if i = 3 then ch.aExpr else if i < 10 then .coeff .zero else if i < 24 then ch.profile (i-10)
  else if i = 24 then .deriv ch.tExpr else if i = 25 then .deriv ch.aExpr
  else if (i-26)%2 = 0 then .twist true ((i-26)/2+1) ch.sigmaExpr ch.cExpr
  else .twist false ((i-26)/2+1) ch.sigmaExpr ch.dExpr

theorem images_length (ch : FiniteChart) : ch.images.length = 38 := by cases ch <;> rfl

theorem get_image (ch : FiniteChart) (i : ℕ) (hi : i < ch.images.length) :
    ch.images[i] = ch.image i := by
  have hn : i < 38 := ch.images_length ▸ hi
  cases ch <;> interval_cases i <;> rfl

end FiniteChart

variable {ch : FiniteChart} {k : Constants ℂ} {ψ : ChartRing →ₐ[ℂ] Series} {V : Series}

def SeriesPoint.eval (p : SeriesPoint) := curveValue p.letters p.inputs p.speed

private theorem coeff_half (p : SeriesPoint) : p.eval FiniteChart.half = 1/2 := by
  change eval _ [(1,0)] / (2:Series) = _
  rw [Branch.eval_intTerm]; norm_num

private theorem coeff_two (p : SeriesPoint) : p.eval FiniteChart.two = 2 := by
  simp only [SeriesPoint.eval, curveValue, FiniteChart.two, Expr.value, Place.Poly.value,
    Branch.eval_intTerm, Nat.cast_one, div_one, Int.cast_ofNat]

private theorem eval_profile (i : ℕ) : (seriesPoint ch k ψ V).eval (ch.profile i) =
    C (GermCell.parameter k i) := by
  simp only [SeriesPoint.eval, curveValue, FiniteChart.profile, Expr.value, Place.Poly.value,
    Branch.eval_coord, Nat.cast_one, div_one]
  exact congrArg C (ch.letters_param _ _ _)

private theorem Canonical.coords (h : Canonical ch k ψ V) :
    let p := seriesPoint ch k ψ V
    p.eval ch.tExpr = ψ (coord .t) ∧ p.eval ch.cExpr = ψ (coord .c) ∧
    p.eval ch.dExpr = ψ (coord .d) ∧ p.eval ch.aExpr = ψ (coord .a) ∧
    p.eval ch.sigmaExpr = ψ (sigma k) := by
  let p := seriesPoint ch k ψ V
  have ht : p.eval ch.tExpr = ψ (coord .t) := by
    rw [h.t_eq]
    cases ch <;> first | rfl | exact (pow_one _).symm
  have hw : p.eval ch.wExpr = ψ (coord .c - coord .d) := by
    cases ch with
    | boundedOne | boundedTwo =>
      change parameter ^ 0 * ψ (coord .c - coord .d) = _
      rw [pow_zero, one_mul]
    | wallFourThirds | wallTwo =>
      change parameter ^ 1 * ψ (coord .c - coord .d) * (parameter ^ 1)⁻¹ = _
      rw [mul_right_comm, mul_inv_cancel₀ (pow_ne_zero _ parameter_ne), one_mul]
    | wallPlus | wallMinus =>
      change parameter ^ 5 * ψ (coord .c - coord .d) * (parameter ^ 5)⁻¹ = _
      rw [mul_right_comm, mul_inv_cancel₀ (pow_ne_zero _ parameter_ne), one_mul]
  letI := charZero_of_injective_ringHom (C : ℂ →+* Series).injective
  have hs := GermCell.ofChart_solves k ψ h.germ.2.1 h.germ.2.2.2
  have sum := hs.sum_cd
  change ψ (coord .c) + ψ (coord .d) = ψ (xMean k) - ψ (ell k) / 2 at sum
  have hc : p.eval ch.cExpr = ψ (coord .c) := by
    change (ψ (xMean k) + -(ψ (ell k) * p.eval FiniteChart.half) + p.eval ch.wExpr) *
      p.eval FiniteChart.half = _
    rw [hw, map_sub, coeff_half]
    linear_combination -sum/2
  have hd : p.eval ch.dExpr = ψ (coord .d) := by
    change (ψ (xMean k) + -(ψ (ell k) * p.eval FiniteChart.half) + -p.eval ch.wExpr) *
      p.eval FiniteChart.half = _
    rw [hw, map_sub, coeff_half]
    linear_combination -sum/2
  have hdl : p.eval (ch.profile 0) = ψ (algebraMap ℂ ChartRing k.dl) := by
    rw [show p.eval (ch.profile 0) = _ from eval_profile 0,GermCell.constant_value]; rfl
  refine ⟨ht,hc,hd,?_,?_⟩
  · change ψ (xMean k) + -(p.eval (ch.profile 0) * p.eval ch.tExpr * p.eval FiniteChart.half) = _
    rw [ht,hdl,coeff_half]
    simp only [xMean,map_add,map_mul, GermCell.constant_value, map_div₀, map_ofNat]
    ring
  · change p.eval (ch.profile 0) * p.eval ch.tExpr + p.eval FiniteChart.two *
      (p.eval ch.cExpr + -p.eval ch.dExpr) = _
    rw [ht,hdl,hc,hd,coeff_two]
    simp only [sigma,map_add,map_neg,map_mul,map_ofNat,sub_eq_add_neg]

theorem Canonical.speed_expr (h : Canonical ch k ψ V) : (seriesPoint ch k ψ V).eval ch.speed = V := by
  rw [h.speed]
  have hn (n : ℕ) (x : ℕ → Series) : (Place.Poly.mk [(1,0)] n).value x = 1/(n : Series) := by
    rw [Place.Poly.value, Branch.eval_intTerm]; norm_num
  cases ch <;> simp [SeriesPoint.eval, curveValue, FiniteChart.speed, FiniteChart.degree,
    M155Alt1R1FiniteSeries.speed,
    M155Alt1R2FiniteSeries.speed,
    M155Alt1R43SqrtFiniteSeries.speed,
    M155Alt1R2SqrtFiniteW2ne1Series.speed,
    M155Alt1R2SqrtFiniteW0p1Series.speed,
    M155Alt1R2SqrtFiniteW0m1Series.speed,
    Expr.value, hn, seriesPoint, coefficients, parameter, div_eq_mul_inv]

private theorem twist_iterate (h : Canonical ch k ψ V) (n : ℕ) (minus : Bool) :
    let j := if minus then twistC k else twistD k
    (fun f => V * derivative ℂ f + (if minus then -ψ (sigma k) else ψ (sigma k))*f)^[n]
      (ψ (j 0)) = ψ (j n) := by
  cases minus <;> induction n with
  | zero => rfl
  | succ n ih =>
    dsimp only [Bool.false_eq_true, ite_true, ite_false] at ih ⊢
    rw [Function.iterate_succ_apply', ih, ← h.germ.2.1]
    simp [twistC,twistD,map_sub,map_mul,map_add,sub_eq_add_neg] <;> ring

theorem Canonical.image_eq (h : Canonical ch k ψ V) (i : ℕ) (hi : i < ch.images.length)
    (used : i < 4 ∨ 10 ≤ i) :
    (seriesPoint ch k ψ V).eval ch.images[i] = ψ (clearingLetters k true i) := by
  rw [ch.get_image]
  dsimp only [FiniteChart.image]
  obtain ⟨ht,hc,hd,ha,hs⟩ := h.coords
  let p := seriesPoint ch k ψ V
  split_ifs with h0 h1 h2 h3 h10 h24 he24 he25 hside
  · subst i; exact ht
  · subst i; exact hc
  · subst i; exact hd
  · subst i; exact ha
  · omega
  · rw [eval_profile]
    interval_cases i <;> first | omega | exact (GermCell.constant_value ψ _).symm
  · subst i; change V * derivative ℂ (p.eval ch.tExpr) = _
    rw [ht,← h.germ.2.1]; rfl
  · subst i; change V * derivative ℂ (p.eval ch.aExpr) = _
    rw [ha,← h.germ.2.1]; rfl
  · change (fun f => V * derivative ℂ f + -(p.eval ch.sigmaExpr) * f)^[(i-26)/2+1] (p.eval ch.cExpr) = _
    rw [hs,hc]
    exact (twist_iterate h ((i-26)/2+1) true).trans (by simp [clearingLetters,h24,he24,he25,hside])
  · change (fun f => V * derivative ℂ f + p.eval ch.sigmaExpr * f)^[(i-26)/2+1] (p.eval ch.dExpr) = _
    rw [hs,hd]
    exact (twist_iterate h ((i-26)/2+1) false).trans (by simp [clearingLetters,h24,he24,he25,hside])

end
end QS.CurveNoPoleIProof
