module

public import QS.Lib.CertSeriesOperations
import QS.Lib.CertDeriv
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Ring

/-! The coefficient derivative uses only the supplied letters. Setting all other
letters to zero gives their derivative zero, including for intermediate polynomials. -/

public section
namespace QS.Cert.Place

variable {F : Type} [Field F] [Algebra ℂ F] [CharZero F]

private abbrev partialNum (p : CPoly) (j : ℕ) := derivP (256^j) 0 (256^j) p

private theorem partial_cons (x : ℕ → F) (t : ℤ × ℕ) (ts : CPoly) (j : ℕ) :
    eval x (partialNum (t::ts) j) =
      (t.1 : F) * digit t.2 j * mono x (dropVar t.2 j) + eval x (partialNum ts j) := by
  simp only [partialNum, eval_derivP, List.map_cons, List.sum_cons, Nat.cast_zero, sub_zero]
  change _ * (digit t.2 j : F) * _ + _ = _
  by_cases h : digit t.2 j = 0 <;> simp [dropVar,h]

private theorem coeff_chain (δ : Derivation ℂ F F) (x : ℕ → F) (n : ℕ)
    (hx : ∀ j ≥ n, δ (x j) = 0) (p : CPoly) :
    δ (eval x p) = ∑ j ∈ Finset.range n, eval x (partialNum p j) * δ (x j) := by
  induction p with
  | nil => simp [partialNum, derivP]
  | cons t ts ih =>
    have hm := deriv_mono_of_le (δ.restrictScalars ℤ) x
      (m := t.2) (Finset.range_subset_range.mpr (le_max_left t.2 n))
    have hsum : δ (mono x t.2) = ∑ j ∈ Finset.range n,
        (digit t.2 j : F) * mono x (dropVar t.2 j) * δ (x j) := by
      apply hm.trans
      symm
      apply Finset.sum_subset (Finset.range_subset_range.mpr (le_max_right t.2 n))
      intro j hj h
      simp [hx j (by simpa using h)]
    simp_rw [partial_cons, add_mul, Finset.sum_add_distrib]
    rw [eval_cons, map_add, δ.leibniz, δ.map_intCast, smul_zero, add_zero, smul_eq_mul, hsum, ih,
      Finset.mul_sum]
    congr 1
    apply Finset.sum_congr rfl
    intro j _
    ring

private abbrev part (p : Poly) (j : ℕ) : Poly := ⟨partialNum p.num j, p.den⟩

private theorem poly_chain (δ : Derivation ℂ F F) (x : ℕ → F) (n : ℕ)
    (hx : ∀ j ≥ n, δ (x j) = 0) (p : Poly) :
    (List.range n |>.map (fun j => (part p j).value x * δ (x j))).sum = δ (p.value x) := by
  unfold Poly.value
  rw [δ.leibniz_div_const _ _ (δ.map_natCast _), smul_eq_mul, coeff_chain δ x n hx, Finset.mul_sum]
  rw [← List.sum_toFinset _ List.nodup_range, show (List.range n).toFinset = Finset.range n by ext; simp]
  apply Finset.sum_congr rfl
  intro j _
  simp [part, div_eq_mul_inv, mul_comm, mul_left_comm, mul_assoc]

private noncomputable def updatePartial (ps : Pairs) (p a : Poly) (t : Option Poly × ℕ) : Option Poly := do
  if !(part p t.2).num.isEmpty then
    let u ← t.1
    return a.add (← (part p t.2).mul ps u)
  else return a

private theorem forIn_fold {α β : Type} (step : β → α → Option β) (ts : List α) (a : β) :
    forIn ts a (fun t b => ForInStep.yield <$> step b t) = ts.foldlM step a := by
  induction ts generalizing a with
  | nil => rfl
  | cons t ts ih =>
    simp only [List.forIn_cons, List.foldlM_cons]
    cases he : step a t <;> simp
    exact ih _

private theorem coeffDerivative_fold (ps : Pairs) (ds : List (Option Poly)) (p : Poly) :
    coeffDerivative ps ds p = ds.zipIdx.foldlM (updatePartial ps p) Poly.zero := by
  unfold coeffDerivative
  simp only [bind_pure]
  rw [← forIn_fold]
  congr 1
  funext t a
  obtain ⟨u,j⟩ := t
  unfold updatePartial
  dsimp only [part, partialNum]
  split
  · cases u <;> simp
  · rfl

theorem coeffDerivative_spec (δ : Derivation ℂ F F) (x : ℕ → F)
    {ps : Pairs} (hd : ∀ ij ∈ ps, ij.1 ≠ ij.2) (hy : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1)
    {ds : List (Option Poly)}
    (hdx : ∀ j ≥ ds.length, δ (x j) = 0)
    (hds : ∀ j u, ds[j]? = some (some u) → 0 < u.den ∧ δ (x j) = u.value x)
    {p q : Poly} (hp : 0 < p.den) (h : coeffDerivative ps ds p = some q) :
    0 < q.den ∧ q.value x = δ (p.value x) := by
  rw [coeffDerivative_fold] at h
  let term := fun j => (part p j).value x * δ (x j)
  have hf := foldlM_sum (P := fun p : Poly => 0 < p.den) (v := Poly.value x)
    (term := fun t : Option Poly × ℕ => term t.2) (by decide : 0 < Poly.zero.den) h
  have hs : (ds.zipIdx.map fun t => term t.2).sum = δ (p.value x) := by
    rw [show (ds.zipIdx.map fun t => term t.2) = (ds.zipIdx.map Prod.snd).map term by rw [List.map_map]; rfl, List.zipIdx_map_snd, ← List.range_eq_range']
    exact poly_chain δ x _ hdx p 
  rw [value_zero, zero_add, hs] at hf
  apply hf
  rintro ⟨im,j⟩ hj a b ha hb
  have hc := List.mem_zipIdx_iff_getElem?.mp hj
  unfold updatePartial at hb
  split at hb
  · simp only [Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def, Option.some.injEq] at hb
    obtain ⟨u,rfl,r,hr,rfl⟩ := hb
    obtain ⟨hdu,edu⟩ := hds j u hc
    obtain ⟨hdr,er⟩ := mul_spec x hd hy (p := part p j) hp hdu hr
    simp only [qeval_eq_value] at er
    exact ⟨add_den ha hdr, by rw [add_value ha hdr,er]; simp [term,edu]⟩
  next he =>
    have he' : (part p j).num.isEmpty = true := by simpa using he
    have eb : a = b := Option.some.inj hb
    subst b
    simp [term, empty_value he', ha]

end QS.Cert.Place
