module

public import QS.Lib.DualNumberDerivative
public import Mathlib.Algebra.QuadraticAlgebra.Basic
public import Mathlib.RingTheory.PowerSeries.Basic
public import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.Tactic.Ring

/-! Truncation of a formal h-lift and its polynomial first variation. -/

public section
namespace QS

open MvPolynomial

/-- The constant and linear coefficients of a formal series as a ring map. -/
@[expose] noncomputable def firstJetHom (R : Type*) [CommRing R] : PowerSeries R →+* DualNumber R where
  toFun f := tangentPair (PowerSeries.constantCoeff f) (PowerSeries.coeff 1 f)
  map_zero' := by simp [tangentPair]; rfl
  map_one' := by simp [PowerSeries.coeff_one,tangentPair]; rfl
  map_add' f g := by simp [tangentPair]; rfl
  map_mul' f g := by
    ext
    · exact map_mul PowerSeries.constantCoeff f g
    · change PowerSeries.coeff 1 (f*g) = PowerSeries.constantCoeff f * PowerSeries.coeff 1 g +
          PowerSeries.coeff 1 f * PowerSeries.constantCoeff g
      rw [PowerSeries.coeff_one_mul]; ring

/-- Map a quadratic pair when the images of its two defining parameters are
propositionally equal to the target parameters. -/
@[expose] def mapQuadratic {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S)
    {a b : R} {c d : S} (ha : f a = c) (hb : f b = d) :
    QuadraticAlgebra R a b →+* QuadraticAlgebra S c d where
  toFun z := ⟨f z.re,f z.im⟩
  map_one' := QuadraticAlgebra.ext (map_one f) (map_zero f)
  map_zero' := by ext <;> simp
  map_add' x y := by ext <;> simp
  map_mul' x y := by ext <;> simp [ha,hb]

theorem eval₂_dual_jet {ι K R : Type*} [Fintype ι] [CommRing K] [CommRing R]
    (c : K →+* R) (v dv : ι → R) (f : MvPolynomial ι K) :
    eval₂ ((TrivSqZeroExt.inlAlgHom R R R).toRingHom.comp c)
      (fun i => tangentPair (v i) (dv i)) f =
    tangentPair (eval₂ c v f) (∑ i, eval₂ c v (pderiv i f) * dv i) := by
  classical
  induction f using MvPolynomial.induction_on with
  | C r => simp only [eval₂_C,pderiv_C,eval₂_zero,zero_mul,Finset.sum_const_zero]; rfl
  | add f g hf hg =>
    simp only [eval₂_add,hf,hg,map_add,add_mul,Finset.sum_add_distrib]
    rfl
  | mul_X f j hf =>
    have hX (i) : eval₂ c v (pderiv i (X j)) = if i = j then 1 else 0 := by
      by_cases hij : i = j
      · subst i; simp
      · rw [pderiv_X_of_ne (Ne.symm hij), eval₂_zero, if_neg hij]
    simp only [eval₂_mul,hf,eval₂_X,pderiv_mul,eval₂_add,hX]
    apply TrivSqZeroExt.ext
    · rfl
    · change eval₂ c v f * dv j + _ = _
      simp only [add_mul,Finset.sum_add_distrib,mul_ite,mul_one,mul_zero,ite_mul,zero_mul,
        Finset.sum_ite_eq',Finset.mem_univ,ite_true]
      rw [Finset.sum_congr rfl (fun i _ => show eval₂ c v (pderiv i f) * v j * dv i =
        v j * (eval₂ c v (pderiv i f) * dv i) by ring),← Finset.mul_sum]
      simp [tangentPair, mul_comm, add_comm]

end QS
