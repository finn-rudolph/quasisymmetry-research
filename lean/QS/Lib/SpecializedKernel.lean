module

public import Mathlib.LinearAlgebra.Matrix.Adjugate
public import Mathlib.RingTheory.Algebraic.Basic
import Mathlib.Tactic

/-! A binomial violated by a specialized kernel vector obstructs a monomial
solution over an injective evaluation of the coefficient ring. -/

public section
namespace QS
open Matrix
variable {n : Type*} [Fintype n] [DecidableEq n]

private theorem adjugate_solution {T : Type*} [CommRing T] (M : Matrix n n T)
    (x b : n → T) (u : T) (h : M *ᵥ x = u • b) (i : n) :
    M.det * x i = u * (M.adjugate *ᵥ b) i := by
  have e := congrArg (fun y : n → T => (M.adjugate *ᵥ y) i) h
  simpa only [mulVec_mulVec,adjugate_mul,smul_mulVec,one_mulVec,
    mulVec_smul,Pi.smul_apply,smul_eq_mul] using e

private theorem map_adjugate_solution {R T : Type*} [CommRing R] [CommRing T]
    (M : Matrix n n R) (b : n → R) (h : R →+* T) (a : n) :
    h ((M.adjugate *ᵥ b) a) = ((h.mapMatrix M).adjugate *ᵥ (h ∘ b)) a := by
  rw [RingHom.map_mulVec,← h.map_adjugate]
  rfl

/-- The last projective coordinate is u; the three selected coordinates obey
xᵢ xⱼ = u xₖ. The nonzero vector x solves the homogenized linear system. -/
theorem specialized_kernel_binomial {R F K : Type*} [CommRing R] [Field F] [Field K]
    (f : R →+* F) (hf : Function.Injective f) (g : R →+* K)
    (M : Matrix n n R) (b : n → R) (i j k : n)
    (hd : (g.mapMatrix M).det ≠ 0) (z : n → K)
    (hz : g.mapMatrix M *ᵥ z = g ∘ b) (hz' : z i * z j ≠ z k)
    (x : n → F) (hx : x ≠ 0) (u : F)
    (he : f.mapMatrix M *ᵥ x = u • (f ∘ b)) (hbin : x i * x j = u * x k) : False := by
  let w := M.adjugate *ᵥ b
  have wf (v : n) : f M.det * x v = u * f (w v) := by
    rw [f.map_det,map_adjugate_solution M b f v]; exact adjugate_solution _ _ _ _ he _
  have wg (v : n) : g M.det * z v = g (w v) := by
    rw [g.map_det,map_adjugate_solution M b g v]
    simpa using adjugate_solution _ _ _ (1:K) (by simpa using hz) v
  have dn : f M.det ≠ 0 := fun h => hd (by rw [←g.map_det, hf (h.trans (map_zero f).symm),map_zero])
  have un : u ≠ 0 := by
    rintro rfl
    apply hx
    funext v
    exact (mul_eq_zero.mp ((wf v).trans (zero_mul _))).resolve_left dn
  have rel : w i * w j = M.det * w k := by
    apply hf
    rw [map_mul,map_mul]
    apply mul_left_cancel₀ (pow_ne_zero 2 un)
    calc
      u^2*(f (w i)*f (w j)) = (u*f (w i))*(u*f (w j)) := by ring
      _ = (f M.det)^2*(x i*x j) := by rw [← wf,← wf]; ring
      _ = (u*f M.det)*(f M.det*x k) := by rw [hbin]; ring
      _ = u^2*(f M.det*f (w k)) := by rw [wf]; ring
  have e := congrArg g rel
  rw [map_mul,map_mul,←wg,←wg,←wg] at e
  have gd : g M.det ≠ 0 := by rwa [g.map_det]
  apply hz'
  apply mul_left_cancel₀ (pow_ne_zero 2 gd)
  linear_combination e

end QS
