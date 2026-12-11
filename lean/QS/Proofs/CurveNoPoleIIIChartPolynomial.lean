module

public import QS.Proofs.CurveNoPoleIIIChart
import QS.Lib.CertChart
import Mathlib.Algebra.BigOperators.Ring.List
import Mathlib.Tactic

public section
namespace QS.CurveNoPoleIIIProof
open HahnSeries Cert Cert.Place
noncomputable section

/-- Interpretation of the stored polynomial expression. Letters with exponent
zero may have a dummy image, as in the six cleared inverse and velocity slots. -/
theorem chartPolynomial_value (x : ℕ → ℂ) (a : ℕ → L) (v : L) (imgs : List Expr)
    (u : ℕ → L) (f : Place.Poly)
    (bound : ∀ t ∈ f.num, t.2 < 256^imgs.length)
    (image : ∀ t ∈ f.num, ∀ i e, imgs[i]? = some e → digit t.2 i ≠ 0 →
      curveValue x a v e = u i) :
    curveValue x a v (chartPolynomial imgs f) = f.value u := by
  let val := curveValue x a v
  let factor := fun (m : ℕ) (b : Expr) (ij : Expr × ℕ) =>
    if digit m ij.2 = 0 then b else b.mul (ij.1.pow (digit m ij.2))
  have product (m : ℕ) (ys : List (Expr × ℕ)) (b : Expr) :
      val (ys.foldl (factor m) b) =
        val b * (ys.map fun ij => val ij.1 ^ digit m ij.2).prod := by
    induction ys generalizing b with
    | nil => simp
    | cons z ys ih =>
      simp only [List.foldl_cons,List.map_cons,List.prod_cons,ih]
      by_cases h : digit m z.2 = 0
      · simp [factor,h]
      · simp only [factor,ite_eq_right h]
        change val b * (val z.1)^digit m z.2 * _ = _
        ring
  have term (t : ℤ × ℕ) (ht : t ∈ f.num) :
      val (imgs.zipIdx.foldl (factor t.2) (.coeff ⟨[(t.1,0)],f.den⟩)) =
        (t.1 * mono u t.2) / f.den := by
    rw [product]
    have he : (imgs.zipIdx.map fun ij => val ij.1 ^ digit t.2 ij.2) =
        (imgs.zipIdx.map fun ij => u ij.2 ^ digit t.2 ij.2) := by
      apply List.map_congr_left
      intro ij hi
      by_cases h : digit t.2 ij.2 = 0
      · simp [h]
      · exact congrArg (· ^ digit t.2 ij.2) (image t ht _ _ (List.mem_zipIdx_iff_getElem?.mp hi) h)
    rw [he,show (imgs.zipIdx.map fun ij => u ij.2 ^ digit t.2 ij.2) =
      ((List.range imgs.length).map fun i => u i ^ digit t.2 i) by
        rw [List.range_eq_range', ← List.zipIdx_map_snd 0 imgs,List.map_map]; rfl]
    rw [mono_eq_prod_of_lt u (bound t ht),← List.prod_toFinset _ List.nodup_range]
    have hfin : (List.range imgs.length).toFinset = Finset.range imgs.length := by ext; simp
    rw [hfin]
    change (Place.Poly.value _ ⟨[(t.1,0)],f.den⟩) * _ = _
    simp [Place.Poly.value,mono_zero,div_eq_mul_inv,mul_right_comm]
  let row := fun t : ℤ × ℕ => imgs.zipIdx.foldl (factor t.2) (.coeff ⟨[(t.1,0)],f.den⟩)
  have accumulate (ts : CPoly) (b : Expr) :
      val (ts.foldl (fun acc t => acc.add (row t)) b) =
        val b + (ts.map fun t => val (row t)).sum := by
    induction ts generalizing b with
    | nil => simp
    | cons t ts ih =>
      simp only [List.foldl_cons,ih,List.map_cons,List.sum_cons]
      change val b + val (row t) + _ = _
      ring
  change val (f.num.foldl (fun acc t => acc.add (row t)) (.coeff .zero)) = _
  rw [accumulate,List.map_congr_left term]
  change Place.Poly.value _ .zero + _ = _
  simp [Place.Poly.value, Place.Poly.zero, Cert.eval,div_eq_mul_inv,List.sum_map_mul_right]

end
end QS.CurveNoPoleIIIProof
