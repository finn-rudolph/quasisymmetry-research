module

public import QS.Proofs.GermCellFieldChecks
public import QS.Proofs.GermCellRowChecks
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Algebraic elimination of the two velocities and η. All three residuals vanish
at the ordinary Euler jets in their respective charts. -/

@[expose] public section
namespace QS.GermCell
open ChartCalc TStar
noncomputable section

structure State (F : Type*) [Field F] where
  t : F
  c : F
  d : F
  a : F
  u : F
  v : F
  eta : F
  x : F
  l : F
  z : F
  param : ℕ → F
  theta : Derivation ℤ F F

namespace State
variable {F : Type*} [Field F] [CharZero F] (s : State F)

def δ := (-s.l/2) • s.theta

theorem δ_apply (f : F) : s.δ f = (-s.l/2)*s.theta f := rfl

def sig := s.param 0 * s.t + 2*(s.c-s.d)

def coordinates : ℕ → F
  | 0 => s.t | 1 => s.c | 2 => s.d | 3 => s.a | 4 => s.c*s.u | 5 => s.d*s.v | 6 => s.c*s.d*s.eta
  | j => s.param (j-10)

def field (i : Coord) : F := (fieldTable i).eval (fun j => (sourceLetter j).value s.coordinates)

structure Solves : Prop where
  tn : s.t ≠ 0
  cn : s.c ≠ 0
  dn : s.d ≠ 0
  theta_t : s.theta s.t = 2*s.t
  theta_param : ∀ j, s.theta (s.param j) = 0
  sum_cd : s.c+s.d = s.x-s.l/2
  eq_a : s.a = s.x-s.param 0*s.t/2
  eq_z : s.z = 2*(s.c-s.d)+s.param 0*s.t/2
  dx : s.δ s.x = s.param 1 - s.x^2 - s.param 0*s.t*s.z/2
  dc : s.δ s.c = s.c*(s.u+s.sig)
  dd : s.δ s.d = s.d*(s.v-s.sig)
  du : s.δ s.u = s.field .u
  dv : s.δ s.v = s.field .v
  de : s.δ s.eta = s.field .eta

def primary : Chart → F
  | .Z => s.z | .C => s.c | .D => s.d

/-- A total valuation of all letters, including arbitrarily high Euler jets. -/
def jets (ch : Chart) (i : ℕ) : F :=
  if i = 0 then s.t else
  match i % 4 with
  | 0 => s.param (i/4-1)
  | 1 => s.theta^[i/4] s.x
  | 2 => s.theta^[i/4] s.l
  | _ => s.theta^[i/4] (s.primary ch)

theorem velocity_value (h : s.Solves) (ch : Chart) (i : ℕ) :
    (velocity i).value (s.jets ch) = s.theta (s.jets ch i) := by
  by_cases hi : i = 0
  · subst i
    simpa [velocity, times, T, jets, Expr.value] using h.theta_t.symm
  by_cases hz : i % 4 = 0
  · simp [velocity, hi, hz, jets, Expr.value, h.theta_param]
  · have hn : i+4 ≠ 0 := by omega
    have hm : (i+4)%4 = i%4 := by omega
    have he : (i+4)/4 = i/4+1 := by omega
    rcases (show i%4 = 1 ∨ i%4 = 2 ∨ i%4 = 3 by omega) with h1 | h1 | h1 <;>
      simp [velocity, hi, hz, jets, hm, he, h1, Expr.value, Function.iterate_succ_apply']

theorem D_value (h : s.Solves) (ch : Chart) (e : Expr) :
    (GermCell.D e).value (s.jets ch) = s.δ (e.value (s.jets ch)) := by
  simp [GermCell.D, times, L, Expr.value, Expr.diff_value s.theta _ _ (s.velocity_value h ch),
    jets, δ_apply] <;> ring <;> simp

theorem base_values (h : s.Solves) (ch : Chart) :
    (GermCell.c ch).value (s.jets ch) = s.c ∧ (GermCell.d ch).value (s.jets ch) = s.d ∧
      GermCell.a.value (s.jets ch) = s.a ∧ (sigma ch).value (s.jets ch) = s.sig := by
  have hc : (GermCell.c ch).value (s.jets ch) = s.c := by
    cases ch <;> norm_num [GermCell.c, sub, times, X, L, P, dl, T, jets, primary, Expr.value]
    · linear_combination (1/4)*h.eq_z - (1/2)*h.sum_cd
    · linear_combination -h.sum_cd
  have hd : (GermCell.d ch).value (s.jets ch) = s.d := by
    simp only [GermCell.d, sub, Expr.value, hc]
    norm_num [times, X, L, jets, Expr.value]
    linear_combination -h.sum_cd
  refine ⟨hc, hd, ?_, ?_⟩
  · norm_num [GermCell.a, sub, X, times, dl, T, jets, Expr.value]
    linear_combination -h.eq_a
  · simp only [sigma, times, sub, Expr.value, hc, hd]
    norm_num [dl, T, jets, sig, sub_eq_add_neg, Expr.value]

theorem cleared_field (h : s.Solves) :
    s.t*s.c*s.d*(s.δ s.u-s.eta+s.u^2) = termsValue s.coordinates Data.clearA ∧
    s.t*s.c*s.d*(s.δ s.v+s.eta+s.v^2) = termsValue s.coordinates Data.clearA ∧
    (s.t*s.c*s.d)^2*s.δ s.eta = termsValue s.coordinates Data.clearE := by
  have hb : Cert.mono s.coordinates bias ≠ 0 := by
    rw [bias_value]; exact mul_ne_zero (mul_ne_zero h.tn h.cn) h.dn
  have hu := Expr.value_zero_of_check s.coordinates hb _ (field_check .u)
  have hv := Expr.value_zero_of_check s.coordinates hb _ (field_check .v)
  have he := Expr.value_zero_of_check s.coordinates hb _ (field_check .eta)
  have hs4 : (sourceLetter 4).value s.coordinates = s.u := by
    change (s.c*s.u)*s.c⁻¹ = _; field_simp [h.cn]
  have hs5 : (sourceLetter 5).value s.coordinates = s.v := by
    change (s.d*s.v)*s.d⁻¹ = _; field_simp [h.dn]
  have hs6 : (sourceLetter 6).value s.coordinates = s.eta := by
    change (s.c*s.d*s.eta)*s.c⁻¹*s.d⁻¹ = _; field_simp [h.cn, h.dn]
  have ht : tcd.value s.coordinates = s.t*s.c*s.d := rfl
  simp only [fieldError, sub, Expr.value, ht, hs4, hs5, hs6, Expr.chart_value, termsExpr_value,
    add_neg_eq_zero] at hu hv he
  rw [h.du, h.dv, h.de]
  exact ⟨by simpa only [field, sub_eq_add_neg] using hu, hv, he⟩

theorem eliminated (h : s.Solves) (ch : Chart) :
    (U ch).value (s.jets ch) = s.c*s.u ∧ (W ch).value (s.jets ch) = s.d*s.v ∧
    (R ch).value (s.jets ch) = s.c*(s.δ s.u+s.u^2) ∧ (H ch).value (s.jets ch) = s.d*(s.δ s.v+s.v^2) ∧
    (N ch).value (s.jets ch) = s.c*s.d*s.eta := by
  obtain ⟨hc,hd,_,hs⟩ := s.base_values h ch
  have hu : (U ch).value (s.jets ch) = s.c*s.u := by
    simp only [U, sub, Expr.value, s.D_value h, hc, hs, h.dc]; ring
  have hw : (W ch).value (s.jets ch) = s.d*s.v := by
    simp only [W, Expr.value, s.D_value h, hd, hs, h.dd]; ring
  have hr : (R ch).value (s.jets ch) = s.c*(s.δ s.u+s.u^2) := by
    simp only [R, sub, Expr.value, s.D_value h, hu, hs, Derivation.leibniz, smul_eq_mul, h.dc]; ring
  have hh : (H ch).value (s.jets ch) = s.d*(s.δ s.v+s.v^2) := by
    simp only [H, Expr.value, s.D_value h, hw, hs, Derivation.leibniz, smul_eq_mul, h.dd]; ring
  refine ⟨hu,hw,hr,hh,?_⟩
  obtain ⟨hf,hg,_⟩ := s.cleared_field h
  have he := mul_left_cancel₀ (mul_ne_zero (mul_ne_zero h.tn h.cn) h.dn) (hf.trans hg.symm)
  norm_num [N, times, sub, Expr.value, hc, hd, hr, hh]
  linear_combination s.c*s.d/2 * he

theorem pieces_value (h : s.Solves) (ch : Chart) (i : ℕ) :
    (pieces ch i).value (s.jets ch) = s.coordinates i := by
  obtain ⟨hc,hd,ha,_⟩ := s.base_values h ch
  obtain ⟨hu,hw,_,_,hn⟩ := s.eliminated h ch
  match i with
  | 0 => rfl | 1 => exact hc | 2 => exact hd | 3 => exact ha
  | 4 => exact hu | 5 => exact hw | 6 => exact hn
  | n+7 =>
    change s.jets ch (4*(n+7-10+1)) = s.param (n+7-10)
    simp [jets, Nat.mul_comm 4]

theorem row_zero (h : s.Solves) (ch : Chart) (eq : Equation) (used : Used ch eq) :
    rowValue (s.jets ch) (row ch eq) = 0 := by
  rw [← row_identity _ ch eq used]
  obtain ⟨hc,hd,_,_⟩ := s.base_values h ch
  obtain ⟨_,_,hr,hh,hn⟩ := s.eliminated h ch
  obtain ⟨hu,hv,he⟩ := s.cleared_field h
  have hp := funext (s.pieces_value h ch)
  cases eq with
  | S =>
    have : ch = .Z := used.resolve_left (by simp)
    subst ch
    simp only [residual, Expr.value, s.D_value h, times, X, dl, T, P]
    change s.δ s.x + -s.param 1 + (s.x^2 + ((1/2 : ℚ) : F)*(s.param 0*s.t*s.z)) = 0
    push_cast
    linear_combination h.dx
  | F =>
    simp only [residual, sub, times, Expr.value, hc, hd, hr, hh, termsExpr_value, hp]
    change ((1/2 : ℚ) : F)*(s.t*(s.d*(s.c*(s.δ s.u+s.u^2))+s.c*(s.d*(s.δ s.v+s.v^2)))) + _ = 0
    push_cast
    linear_combination hu/2 + hv/2
  | G =>
    simp only [residual, sub, Expr.value, s.D_value h, hc, hd, hn, termsExpr_value, hp,
      Derivation.leibniz, smul_eq_mul]
    change s.t^2 * _ + _ = 0
    linear_combination he

end State
end
end QS.GermCell
