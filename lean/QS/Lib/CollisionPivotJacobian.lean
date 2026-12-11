module

public import QS.Lib.CollisionPivotSystem
public import QS.Data.CollisionPivotMatrix
public import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import QS.Lib.CertElimUniversal
import QS.Lib.VelocityFaceChecks
import Mathlib.RingTheory.PowerSeries.Inverse
import Mathlib.Tactic.FinCases

/-! The six directions of the double-root algebra, reduced on the actual seed
polynomials. These computations take place over the integers. -/

public section
namespace QS.TStar.Grading
open MvPolynomial Cert Cert.Place

private def baseInt : Fin 7 → ℤ := ![0,-1,0,1,0,0,0]
private def column {R : Type} [CommRing R] (j : Fin 6) (l : Fin 7) : DualNumber R :=
  tangentPair (baseInt l : R) (if l = j.castSucc then 1 else 0)

private abbrev ColumnAlg (R : Type) [CommRing R] (j : Fin 6) :=
  QuadraticAlgebra (DualNumber R) (column j 4) (column j 5)

private def alphabet {R : Type} [CommRing R] (j : Fin 6) (i : ℕ) : ColumnAlg R j :=
  match i with
  | 0 => ⟨0,1⟩
  | 1 => ⟨column j 0,column j 1⟩
  | 2 => ⟨column j 2,column j 3⟩
  | _ => 0

private def evalFour {A : Type} [CommRing A] (x : ℕ → A) (p : CPoly) : A :=
  (p.map fun t => (t.1 : A) * ∏ i : Fin 4, x i ^ digit t.2 i).sum

private theorem eval_eq_four {A : Type} [CommRing A] (x : ℕ → A) (p : CPoly)
    (h : ∀ t ∈ p, t.2 < 256^4) : Cert.eval x p = evalFour x p := by
  unfold Cert.eval evalFour
  congr 1
  exact List.map_congr_left fun t ht => congrArg ((t.1 : A) * ·) (mono_fin x (h t ht))

private def integerEntry (n j : Fin 6) : ℤ :=
  let a := evalFour (alphabet (R := ℤ) j) (faceOneNum (pivotNine n))
  (if pivotImag n then a.im else a.re).snd

-- Each entry checks at most 48 sparse monomials in a quadratic algebra over integral dual numbers.
set_option maxHeartbeats 1400000 in
private theorem checkEntry (n j : Fin 6) : integerEntry n j = collisionPivotMatrix n j := by
  fin_cases n <;> fin_cases j <;> as_aux_lemma => decide +kernel

private def laplace : (n : ℕ) → Matrix (Fin n) (Fin n) ℤ → ℤ
  | 0, _ => 1
  | n+1, A => ∑ j : Fin (n+1), (-1)^j.val * A 0 j * laplace n (A.submatrix Fin.succ j.succAbove)

private theorem laplace_det (n : ℕ) (A : Matrix (Fin n) (Fin n) ℤ) : laplace n A = A.det := by
  induction n with
  | zero => simp [laplace,Matrix.det_isEmpty]
  | succ n ih => rw [laplace,Matrix.det_succ_row_zero]; simp only [ih]

theorem collisionPivot_det : collisionPivotMatrix.det = 8230118400 := by
  rw [← laplace_det]; decide +kernel

private def jetIntCast {R : Type} [CommRing R] : DualNumber ℤ →+* DualNumber R where
  toFun x := tangentPair (x.fst : R) (x.snd : R)
  map_one' := by apply TrivSqZeroExt.ext <;> simp [tangentPair]
  map_zero' := by apply TrivSqZeroExt.ext <;> simp [tangentPair]
  map_add' x y := by
    apply TrivSqZeroExt.ext
    · exact Int.cast_add _ _
    · exact Int.cast_add _ _
  map_mul' x y := by
    apply TrivSqZeroExt.ext
    · exact Int.cast_mul _ _
    · change ((x.fst*y.snd+x.snd*y.fst : ℤ) : R) = (x.fst:R)*y.snd+(x.snd:R)*y.fst
      push_cast; rfl

private theorem mapColumn {R : Type} [CommRing R] (j : Fin 6) (l : Fin 7) :
    jetIntCast (R := R) (column j l) = column j l := by
  apply TrivSqZeroExt.ext
  · change ((baseInt l : ℤ) : R) = _; simp [column,tangentPair]
  · change (Int.cast (R := R) (if l = j.castSucc then (1:ℤ) else 0)) = if l = j.castSucc then 1 else 0
    split <;> simp

private theorem entry_complex (n j : Fin 6) :
    let x := alphabet (R := ℂ) j
    let a := aeval ![1,x 0,x 1,x 2,x 3] (boundaryForm (pivotNine n))
    (if pivotImag n then a.im else a.re).snd = (collisionPivotMatrix n j : ℂ) := by
  let x := alphabet (R := ℂ) j
  let φ : ColumnAlg ℤ j →+* ColumnAlg ℂ j := mapQuadratic jetIntCast (mapColumn j 4) (mapColumn j 5)
  have hx (i : ℕ) : φ (alphabet (R := ℤ) j i) = x i := by
    match i with
    | 0 => exact QuadraticAlgebra.ext (map_zero _) (map_one _)
    | 1 | 2 => exact QuadraticAlgebra.ext (mapColumn _ _) (mapColumn _ _)
    | _ + 3 => exact map_zero _
  have hmap (p : CPoly) : φ (evalFour (alphabet (R := ℤ) j) p) = evalFour x p := by
    induction p with
    | nil => exact map_zero _
    | cons t p ih =>
      simp only [evalFour,List.map_cons,List.sum_cons,map_add,map_mul,map_intCast,map_prod,map_pow,hx] at ih ⊢
      rw [ih]
  have ha := matchesPoly_sound x (faceOneValue_sound x (pivotNine n)) (faceOneValue_matches _)
  change aeval _ _ = algebraMap ℚ _ (1/(faceOneDen (pivotNine n) : ℚ)) * Cert.eval x (faceOneNum (pivotNine n)) at ha
  have hd (l : Fin 6) : faceOneDen (pivotNine l) = 1 := by revert l; decide +kernel
  have hb (l : Fin 6) : ∀ t ∈ faceOneNum (pivotNine l), t.2 < 256^4 := by revert l; decide +kernel
  rw [hd,Nat.cast_one,div_one,map_one,one_mul,eval_eq_four _ _ (hb n),← hmap] at ha
  dsimp only
  rw [ha,← checkEntry n j]
  unfold integerEntry
  cases pivotImag n <;> rfl

/-- Both the radial origin and the collision axis send U and G to zero.
The first variation with h fixed specializes to the integral matrix. -/
theorem pivotMatrix_specialization {R : Type} [CommRing R] (f : R →+* ℂ) (c : ℂ →+* R)
    (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) (hv : QS.VelocityBoundary)
    (hk : k.dl*k.hF ≠ 0) (hq : ∀ j, q j ≠ 0) (hu : f (splitRoot c k q z) = 0)
    (hg : f (c (profileG k/(16*q 0*q 1*q 2)) * z^3) = 0) (n j : Fin 6) :
    f (pivotMatrix c k q z n j) = (collisionPivotMatrix n j : ℂ) := by
  let U := splitRoot c k q z
  let v := pivotBase c U
  let d (l : Fin 7) : ℂ := if l = j.castSucc then 1 else 0
  let P := rowComponent c k q z (nineIndex (pivotNine n)) (pivotImag n)
  let inc := (TrivSqZeroExt.inlAlgHom ℂ ℂ ℂ).toRingHom
  let ψ := inc.comp f
  let t := column (R := ℂ) j
  have ht (l : Fin 7) : tangentPair (f (v l)) (d l) = t l := by
    apply TrivSqZeroExt.ext
    · change f (v l) = (baseInt l : ℂ)
      fin_cases l <;> simp [v,pivotBase,baseInt,Matrix.cons_val,U,hu]
    · rfl
  have hj := eval₂_dual_jet f (f ∘ v) d P
  simp only [Function.comp_apply,ht] at hj
  have hd (a : Fin 7 → ℂ) : (∑ l, a l * d l) = a j.castSucc := by
    simp [d,mul_ite]
  rw [hd] at hj
  have hcoeff : eval₂ f (f ∘ v) (pderiv j.castSucc P) = f (pivotMatrix c k q z n j) := by
    change _ = f (eval v (pderiv j.castSucc P))
    rw [← eval₂_id,hom_eval₂]; rfl
  rw [hcoeff] at hj
  have he := eval_rowComponent ψ c k q z (nineIndex (pivotNine n)) (pivotImag n) t
  change eval₂ ψ t P = _ at he
  have h6 : t 6 = 0 := by
    have hn : (6 : Fin 7) ≠ j.castSucc := by fin_cases j <;> decide
    apply TrivSqZeroExt.ext <;> simp [t,column,baseInt,tangentPair,hn,Matrix.cons_val]
  have zeroG : (ψ.comp c) (profileG k/(16*q 0*q 1*q 2)) * ψ z^3 = 0 := by
    change inc (f _) * inc (f z)^3 = 0
    rw [← map_pow,← map_mul,← map_pow,← map_mul,hg,map_zero]
  have hr := rowFamily_top (ψ.comp c) k q (ψ z) hv hk hq (pivotNine n) t h6
  dsimp only at hr
  rw [zeroG,map_zero] at hr
  let x := alphabet (R := ℂ) j
  change rowFamily (ψ.comp c) k q (ψ z) t _ =
    aeval ![1,x 0,x 1,x 2,x 3] (boundaryForm (pivotNine n)) at hr
  rw [hr] at he
  have hs := congrArg TrivSqZeroExt.snd (hj.symm.trans he)
  exact hs.trans (entry_complex n j)

theorem pivot_det_specialization {R : Type} [CommRing R] (f : R →+* ℂ) (c : ℂ →+* R)
    (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) (hv : QS.VelocityBoundary)
    (hk : k.dl*k.hF ≠ 0) (hq : ∀ j, q j ≠ 0) (hu : f (splitRoot c k q z) = 0)
    (hg : f (c (profileG k/(16*q 0*q 1*q 2)) * z^3) = 0) :
    f (pivotMatrix c k q z).det = 8230118400 := by
  have H : (pivotMatrix c k q z).map f = collisionPivotMatrix.map (Int.castRingHom ℂ) :=
    Matrix.ext (pivotMatrix_specialization f c k q z hv hk hq hu hg)
  rw [f.map_det]
  change ((pivotMatrix c k q z).map f).det = _
  rw [H]
  change ((Int.castRingHom ℂ).mapMatrix collisionPivotMatrix).det = _
  rw [← RingHom.map_det,collisionPivot_det,map_ofNat]

theorem formalPivot_unique (hv : QS.VelocityBoundary) (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) :
    ∃! p, IsPivotCorrection PowerSeries.C k q PowerSeries.X p := by
  apply existsUnique_of_pivot_unit _ _ _ _ hv hk hq
  rw [Matrix.isUnit_iff_isUnit_det,PowerSeries.isUnit_iff_constantCoeff]
  rw [pivot_det_specialization _ _ _ _ _ hv hk hq (by simp [splitRoot]) (by simp)]
  norm_num

theorem axisPivot_unique (hv : QS.VelocityBoundary) (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (hg : profileG k = 0) :
    ∃! p, IsPivotCorrection (RingHom.id ℂ) k q 1 p := by
  apply existsUnique_of_pivot_unit _ _ _ _ hv hk hq
  rw [Matrix.isUnit_iff_isUnit_det]
  have hd := pivot_det_specialization (.id ℂ) (.id ℂ) k q 1 hv hk hq (by simp [splitRoot,hg]) (by simp [hg])
  change (pivotMatrix _ _ _ _).det = _ at hd
  rw [hd]; norm_num

end QS.TStar.Grading
