module

public import QS.Lib.ThreefoldFibreTiltedPlace
public import QS.Lib.DualNumberDerivative
import Mathlib.Tactic.Ring

/-! The first-order specialization of a polynomial row at a pole. The
parameter h is held fixed in the substitution. The derivation acts on the
raw function-field coordinates before multiplying by their weights. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section

@[expose] def jetMap {A F : Type*} [Field A] [Algebra ℂ A] [CommRing F]
    (f : A →+* F) (d : Derivation ℂ A A) (v : F) : A →+* DualNumber F where
  toFun x := tangentPair (f x) (v*f (d x))
  map_zero' := by simp [tangentPair]; rfl
  map_one' := by simp [tangentPair,d.map_one_eq_zero]; rfl
  map_add' x y := by
    apply TrivSqZeroExt.ext
    · exact map_add _ _ _
    · change v*f (d (x+y)) = v*f (d x)+v*f (d y)
      rw [map_add,map_add,mul_add]
  map_mul' x y := by
    apply TrivSqZeroExt.ext
    · exact map_mul _ _ _
    · change v*f (d (x*y)) = f x*(v*f (d y))+v*f (d x)*f y
      rw [d.leibniz,smul_eq_mul,smul_eq_mul,map_add,map_mul,map_mul]
      ring

@[expose] def dualMap {A B : Type*} [CommRing A] [CommRing B] (f : A →+* B) :
    DualNumber A →+* DualNumber B where
  toFun x := tangentPair (f x.fst) (f x.snd)
  map_zero' := by apply TrivSqZeroExt.ext <;> exact map_zero f
  map_one' := by apply TrivSqZeroExt.ext <;> first | exact map_one f | exact map_zero f
  map_add' x y := by apply TrivSqZeroExt.ext <;> exact map_add _ _ _
  map_mul' x y := by
    apply TrivSqZeroExt.ext
    · exact map_mul _ _ _
    · change f (x.fst*y.snd+x.snd*y.fst) = f x.fst*f y.snd+f x.snd*f y.fst
      rw [map_add,map_mul,map_mul]

theorem dualMap_injective {A B : Type*} [CommRing A] [CommRing B] (f : A →+* B) (hf : Function.Injective f) :
    Function.Injective (dualMap f) := fun _ _ eq =>
  TrivSqZeroExt.ext (hf (congrArg TrivSqZeroExt.fst eq)) (hf (congrArg TrivSqZeroExt.snd eq))

theorem jet_scale {A : Type*} [CommRing A] (h x y : A) (n : ℕ) :
    (tangentPair h 0)^n*tangentPair x y = tangentPair (h^n*x) (h^n*y) := by
  change (TrivSqZeroExt.inl h)^n * _ = _
  rw [TrivSqZeroExt.inl_pow]
  apply TrivSqZeroExt.ext
  · rfl
  · change h^n*y+0*x=h^n*y
    rw [zero_mul,add_zero]

theorem jet_face {A : Type*} [CommRing A] (t c d a s m e dl o : A) :
    (tiltedFaceValue (tangentPair t 0) (tangentPair c (c*m)) (tangentPair d (-(d*m))) (tangentPair a 0)
      (tangentPair s 0) (tangentPair m 0) (tangentPair e 0) (tangentPair dl 0) (tangentPair o 0)).snd =
      -8*m^4*t^2*c*d*(c+d) := by
  have mul (x y z w : A) : tangentPair x y*tangentPair z w = tangentPair (x*z) (x*w+y*z) := rfl
  have add (x y z w : A) : tangentPair x y+tangentPair z w = tangentPair (x+z) (y+w) := rfl
  have sub (x y z w : A) : tangentPair x y-tangentPair z w = tangentPair (x-z) (y-w) := rfl
  have neg (x y : A) : -tangentPair x y = tangentPair (-x) (-y) := rfl
  have num (n : ℕ) [n.AtLeastTwo] : (OfNat.ofNat n : DualNumber A) = tangentPair (OfNat.ofNat n) 0 := rfl
  simp only [tiltedFaceValue,num,mul,add,sub,neg]
  change _ = -8*m^4*t^2*c*d*(c+d)
  dsimp only [tangentPair,TrivSqZeroExt.snd_mk]
  ring

end
end QS.ThreefoldFibreProof
