module

public import QS.Defs.CertStoredChart
import QS.Lib.CertChart
import Mathlib.Tactic.Ring

namespace QS.CurveNoPoleIProof
open Cert Cert.Place

section
variable {F : Type*} [Field F] (x input : ℕ → F) (z : F) (D : F → F)

private theorem product_value (imgs : List Expr) (y : ℕ → F) (m j : ℕ) (a : Expr)
    (hi : ∀ i (h : i < imgs.length), digit m (j+i) ≠ 0 → (imgs[i]).value x input z D = y (j+i)) :
    (((imgs.zipIdx j).foldl (fun acc ep =>
      if digit m ep.2 = 0 then acc else Expr.mul acc (.pow ep.1 (digit m ep.2))) a)).value x input z D =
    a.value x input z D * ∏ i ∈ Finset.range imgs.length, y (j+i) ^ digit m (j+i) := by
  induction imgs generalizing j a with
  | nil => simp
  | cons e es ih =>
    simp only [List.zipIdx_cons, List.foldl_cons, List.length_cons, Finset.prod_range_succ']
    have hh (i) (h : i < es.length) : digit m (j+1+i) ≠ 0 →
        (es[i]).value x input z D = y (j+1+i) := by
      rw [show j+1+i = j+(i+1) by omega]
      exact hi (i+1) (by simpa using h)
    rw [ih _ _ hh]
    simp only [Nat.add_zero]
    by_cases he : digit m j = 0
    · simp [he, Nat.add_assoc, Nat.add_comm 1]
    · have h0 := hi 0 (by simp) (by simpa using he)
      simp only [Nat.add_zero, List.getElem_cons_zero] at h0
      simp only [ite_eq_right he, Expr.value, h0, Nat.add_assoc, Nat.add_comm 1]
      ring

private theorem sum_value (imgs : List Expr) (y : ℕ → F) (den : ℕ) (ts : CPoly) (a : Expr)
    (hm : ∀ t ∈ ts, t.2 < 256 ^ imgs.length)
    (hi : ∀ t ∈ ts, ∀ i (h : i < imgs.length), digit t.2 i ≠ 0 → (imgs[i]).value x input z D = y i) :
    ((ts.foldl (fun acc t =>
      let start := Expr.coeff ⟨[(t.1, 0)], den⟩
      let term := imgs.zipIdx.foldl (fun b ep =>
        if digit t.2 ep.2 = 0 then b else Expr.mul b (.pow ep.1 (digit t.2 ep.2))) start
      Expr.add acc term) a)).value x input z D = a.value x input z D + eval y ts / (den : F) := by
  induction ts generalizing a with
  | nil => simp [eval]
  | cons t ts ih =>
    rw [List.foldl_cons, ih _ (fun u hu => hm u (.tail _ hu)) (fun u hu => hi u (.tail _ hu))]
    simp only [Expr.value]
    rw [product_value x input z D imgs y t.2 0 _
      (by simpa only [Nat.zero_add] using hi t (.head _))]
    simp only [Nat.zero_add, Expr.value, Place.Poly.value, eval_cons, eval_nil, mono_zero, mul_one,
      add_zero, mono_eq_prod_of_lt y (hm t (.head _))]
    ring

/-- Interpret the stored expression as the corresponding polynomial. Image slots
omitted by clearing need agreement only when a monomial uses the slot. -/
public theorem chartPolynomial_value (imgs : List Expr) (y : ℕ → F) (p : Place.Poly)
    (hm : ∀ t ∈ p.num, t.2 < 256 ^ imgs.length)
    (hi : ∀ t ∈ p.num, ∀ i (h : i < imgs.length), digit t.2 i ≠ 0 → (imgs[i]).value x input z D = y i) :
    (chartPolynomial imgs p).value x input z D = p.value y := by
  unfold chartPolynomial
  rw [sum_value x input z D imgs y p.den p.num _ hm hi]
  simp [Expr.value, Place.Poly.zero, Place.Poly.value, eval]

end
end QS.CurveNoPoleIProof
