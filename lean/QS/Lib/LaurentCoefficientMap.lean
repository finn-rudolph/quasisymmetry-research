module

public import Mathlib.RingTheory.LaurentSeries

namespace QS

open HahnSeries

variable {K L : Type*} [Field K] [Field L]

/-- Coefficientwise extension of scalars in a Laurent field. -/
@[expose] public noncomputable def laurentCoefficientMap (f : K →+* L) :
    LaurentSeries K →+* LaurentSeries L where
  toFun := fun a => a.map f
  map_zero' := HahnSeries.map_zero f.toMonoidWithZeroHom.toZeroHom
  map_one' := HahnSeries.map_one f.toMonoidWithZeroHom
  map_add' := fun _ _ => HahnSeries.map_add f.toAddMonoidHom
  map_mul' := fun _ _ => HahnSeries.map_mul f.toNonUnitalRingHom

public theorem laurentCoefficientMap_order (f : K →+* L) (a : LaurentSeries K) :
    (laurentCoefficientMap f a).orderTop = a.orderTop := by
  apply le_antisymm
  · apply le_orderTop_iff_forall.mpr
    intro j hj
    apply f.injective
    rw [map_zero]
    exact coeff_eq_zero_of_lt_orderTop hj
  · apply le_orderTop_iff_forall.mpr
    intro j hj
    change f (a.coeff j) = 0
    rw [coeff_eq_zero_of_lt_orderTop hj, map_zero]

public theorem laurentCoefficientMap_derivative (f : K →+* L) (a : LaurentSeries K) :
    laurentCoefficientMap f (LaurentSeries.derivative K a) =
      LaurentSeries.derivative L (laurentCoefficientMap f a) := by
  ext i
  change f ((LaurentSeries.derivative K a).coeff i) = (LaurentSeries.derivative L (a.map f)).coeff i
  simp [zsmul_eq_mul]

end QS
