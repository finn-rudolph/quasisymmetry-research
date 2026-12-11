module

public import QS.Proofs.CurveNoPoleIIChart
import QS.Lib.CertChart
import Mathlib.Tactic

public section
namespace QS.CurveNoPoleIIProof

open TStar Cert Cert.Place

noncomputable section
variable {k : Constants ℂ} (c : Canonical k)

private theorem factors_value (m : ℕ) (xs : List (Expr × ℕ)) (a : Expr) :
    value c (xs.foldl (fun b ij =>
      let e := digit m ij.2
      if e = 0 then b else Expr.mul b (.pow ij.1 e)) a) =
    value c a * (xs.map (fun ij => (value c ij.1) ^ digit m ij.2)).prod := by
  induction xs generalizing a with
  | nil => simp
  | cons h t ih =>
    simp only [List.foldl_cons, List.map_cons, List.prod_cons]
    rw [ih]
    split <;> rename_i he
    · simp [he]
    · exact mul_assoc _ _ _

private theorem one_term (l : List Expr) (x : ℕ → LaurentSeries ℂ)
    (hx : ∀ i : Fin l.length, value c l[i] = x i)
    (d : ℕ) (t : ℤ × ℕ) (ht : t.2 < 256^l.length) :
    value c (l.zipIdx.foldl (fun a ij =>
      let e := digit t.2 ij.2
      if e = 0 then a else Expr.mul a (.pow ij.1 e))
      (.coeff ⟨[(t.1,0)],d⟩)) =
    (t.1 : LaurentSeries ℂ) * mono x t.2 / d := by
  rw [factors_value,integer]
  have he : l.zipIdx.map (fun ij => value c ij.1 ^ digit t.2 ij.2) =
      List.ofFn (fun i : Fin l.length => x i ^ digit t.2 i) := by
    apply List.ext_getElem
    · simp
    · intro i h₁ h₂
      simp only [List.getElem_map,List.getElem_zipIdx,List.getElem_ofFn,Nat.zero_add]
      exact congrArg (· ^ digit t.2 i) (hx ⟨i,by simpa using h₁⟩)
  rw [he,Fin.prod_ofFn, Fin.prod_univ_eq_prod_range (fun i => x i ^ digit t.2 i) l.length,
    mono_eq_prod_of_lt x ht]
  ring

theorem polynomial_value (l : List Expr) (x : ℕ → LaurentSeries ℂ)
    (hx : ∀ i : Fin l.length, value c l[i] = x i)
    (p : Cert.Place.Poly) (hp : ∀ t ∈ p.num, t.2 < 256^l.length) :
    value c (chartPolynomial l p) = p.value x := by
  let step (a : Expr) (t : ℤ × ℕ) := Expr.add a
    (l.zipIdx.foldl (fun b ij =>
      let e := digit t.2 ij.2
      if e = 0 then b else Expr.mul b (.pow ij.1 e)) (.coeff ⟨[(t.1,0)],p.den⟩))
  have sum (ts : CPoly) (ht : ∀ t ∈ ts, t.2 < 256^l.length) (a : Expr) :
      value c (ts.foldl step a) = value c a + eval x ts / p.den := by
    induction ts generalizing a with
    | nil => simp [eval]
    | cons t ts ih =>
      rw [List.foldl_cons,ih (fun s hs => ht s (.tail t hs)),eval_cons]
      change (value c a + value c _) + _ = _
      rw [one_term c l x hx p.den t (ht t List.mem_cons_self)]
      ring
  change value c (p.num.foldl step (.coeff .zero)) = _
  rw [sum _ hp]
  have hzero : value c (.coeff .zero) = 0 := by
    simp [value,curveValue,Expr.value,Cert.Place.Poly.value,Cert.Place.Poly.zero,eval]
  rw [hzero,zero_add]
  rfl

end
end QS.CurveNoPoleIIProof
