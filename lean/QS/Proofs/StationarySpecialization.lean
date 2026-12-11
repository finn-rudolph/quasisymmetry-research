module

public import QS.Proofs.StationaryRowParameters
import QS.Proofs.PlaceInduced
import QS.Proofs.SurfaceCoordinates
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic

public section
namespace QS.TStar.StationaryRows

open Polynomial ChartWords

private noncomputable def polynomials {S : Type*} [CommRing S] [Algebra ℚ S]
    (b : Bool) (p : Parameters S) := (p.map (Polynomial.C : S →+* Polynomial S)).rows b Polynomial.X

private theorem eval_polynomials {S T : Type*} [CommRing S] [CommRing T] [Algebra ℚ S] [Algebra ℚ T]
    (b : Bool) (p : Parameters S) (f : S →+* T) (z : T) :
    (polynomials b p).map (eval₂RingHom f z) (eval₂RingHom f z) = (p.map f).rows b z := by
  rw [polynomials,Parameters.rows_map]
  simp only [coe_eval₂RingHom,eval₂_X]
  congr 1
  cases p
  simp [Parameters.map,Function.comp_def,eval₂_C]

theorem chart_rows (k : Constants ℂ) (I : Ideal ChartRing) [hI : I.IsPrime]
    (hJ : J k ≤ I) (hD : IsDStable k I) (b : Bool) (h : StationaryCoordinates k I b) :
    let B := MvPolynomial (Fin 2) ℂ
    let ev := MvPolynomial.aeval ![toFF I (coord .t), toFF I (D k (coord .t))]
    ∃ (p q : Polynomial B) (z : FunctionField I) (σ : B →+* ℂ) (a c : ℂ),
      p.eval₂ ev.toRingHom z = 0 ∧ q.eval₂ ev.toRingHom z = 0 ∧ p.natDegree ≤ 2 ∧
      a ≠ 0 ∧ c ≠ 0 ∧
      p.map σ = Polynomial.C a * ((X - Polynomial.C 12) * (X - Polynomial.C 8)) ∧
      q.map σ = Polynomial.C c * (X - Polynomial.C 4) *
        (X ^ 2 + Polynomial.C 2 * X - Polynomial.C 64) := by
  let F := FunctionField I
  let φ := IsScalarTower.toAlgHom ℂ ChartRing F
  let ι := algebraMap ℂ F
  let : CharZero F := charZero_of_injective_algebraMap ι.injective
  let B := MvPolynomial (Fin 2) ℂ
  obtain ⟨A,C,hc,ha,hp,hv⟩ := h
  have hp' : φ (coord .t * coord (pos b)) = ι C := by cases b <;> exact hp
  have hv' : φ (coord (vel b)) = 2*ι A-4*φ (coord (pos b)) := by cases b <;> exact hv
  let u := parameters (MvPolynomial.C : ℂ →+* B) k b A C (.X 0) (.X 1)
  let ev : B →+* F := (MvPolynomial.aeval ![φ (coord .t), φ (D k (coord .t))]).toRingHom
  let σ : B →+* ℂ := (MvPolynomial.aeval ![(0 : ℂ), 4*C]).toRingHom
  let actual := parameters ι k b A C (φ (coord .t)) (φ (D k (coord .t)))
  let z := actual.scale * φ (coord (if b then .u else .v))
  have maps {T : Type} [CommRing T] [Algebra ℂ T] (t d : T) :
      u.map ((MvPolynomial.aeval ![t,d]).toRingHom : B →+* T) = parameters (algebraMap ℂ T) k b A C t d := by
    dsimp only [u]
    rw [parameters_map]
    simp only [AlgHom.toRingHom_eq_coe, RingHom.coe_coe, MvPolynomial.aeval_X,
      Matrix.cons_val_zero,Matrix.cons_val_one]
    congr 1
    ext c
    exact MvPolynomial.aeval_C _ _
  have hActual : (polynomials b u).map (eval₂RingHom ev z) (eval₂RingHom ev z) = (0,0) := by
    rw [eval_polynomials,maps]
    obtain ⟨hs,hr,hx⟩ := parameters_at k φ b A C hc ha hp' hv'
    obtain ⟨δ,hi,_⟩ := PlaceInduced.proof k I hI hD F
    obtain ⟨h₁,h₂⟩ := stationary_vanish k φ δ (fun f => hi f) b A hv'
    apply pair_at _ _ _ _ _ _ _ hs hr hx h₁ h₂
    rw [fourthRow,words_at]
    change toFF I (row k 0) = 0
    exact (toExt_eq_zero_iff I F _).mpr (hJ (Ideal.subset_span ⟨(0,0), rfl⟩))
  have hSpec (y : ℂ) : (polynomials b u).map (eval₂RingHom σ y) (eval₂RingHom σ y) =
      (2*((y-12)*(y-8)),16*C^2*(y-4)*(y^2+2*y-64)) := by
    rw [eval_polynomials,maps]
    exact parameters_diagonal k b A C hc y
  refine ⟨(polynomials b u).1,(polynomials b u).2,z,σ,2,16*C^2,
    congrArg Prod.fst hActual,congrArg Prod.snd hActual,degree_first _ _ _ _ _,by norm_num,
    mul_ne_zero (by norm_num) (pow_ne_zero _ hc),?_,?_⟩
  · apply Polynomial.funext
    intro y
    simpa only [Prod.map,coe_eval₂RingHom,eval_map,eval_mul,eval_sub,eval_C,eval_X] using congrArg Prod.fst (hSpec y)
  · apply Polynomial.funext
    intro y
    simpa only [Prod.map,coe_eval₂RingHom,eval_map,eval_mul,eval_sub,eval_add,eval_pow,eval_C,eval_X] using congrArg Prod.snd (hSpec y)

end QS.TStar.StationaryRows
