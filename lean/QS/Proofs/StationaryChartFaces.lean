module

public import QS.Defs.TStarSystem

namespace QS.TStar.StationaryFaces

/-! Top homogeneous layers at c=d, with the stationary coordinate as the scale.
The sampled variable z is the remaining velocity divided by that scale. -/

@[expose] public def weight (i : Fin 24) : ℤ :=
  ![-1, 1, 1, 0, 1, 1, 2, 1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] i

@[expose] public def degree (m : ℕ) : ℤ := ((factors m).map weight).sum

/-- At the highest weight of the fourth-level row only t,c,d,u,v,η occur, with t
always squared. This certifies the common factor C² at a stationary slope. -/
public theorem row_support :
    Data.R0_Xi.chunks.flatten.all (fun m => degree m.2 ≤ 4 &&
      (degree m.2 != 4 || ((factors m.2).count 0 == 2 &&
        (factors m.2).all (fun i => i == 0 || i == 1 || i == 2 || i == 4 || i == 5 || i == 6)))) = true := by
  decide +kernel

@[expose] public def diagonal (u v e : ℤ) : Fin 24 → ℤ :=
  ![1, 1, 1, 0, u, v, e, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

@[expose] public def value (T : TermTable) (h : ℤ) (x : Fin 24 → ℤ) : ℚ :=
  T.scale * (((T.chunks.flatten.filter (fun m => degree m.2 == h)).map
    (fun (a, m) => a * ((factors m).map x).prod)).sum : ℤ)

@[expose] public def eta (barred : Bool) (z : ℤ) : ℤ := if barred then 2*z-24 else 24-2*z

@[expose] public def symbolsAt (b : Bool) (z : ℤ) : Fin 24 → ℤ :=
  if b then diagonal z (-4) (eta b z) else diagonal (-4) z (eta b z)

/-- Values of the eliminated fourth-level row at the two candidate roots of the
quadratic. Both chart orientations give the same two nonzero integers. -/
public theorem row_values (b : Bool) :
    value Data.R0_Xi 4 (symbolsAt b 8) = 1024 ∧
    value Data.R0_Xi 4 (symbolsAt b 12) = 13312 := by
  cases b <;> decide +kernel

/-- Differentiate the quadratic expression for the top of η before setting c=d=1.
The three multipliers are its c,d and free-velocity partial derivatives. -/
@[expose] public def fieldResidual (b : Bool) (z : ℤ) : ℚ :=
  let x := symbolsAt b z
  let dc := value Data.D_c 2 x
  let dd := value Data.D_d 2 x
  let de := value Data.D_e 3 x
  if b then
    (-z-4) * dc + (3*z-44) * dd + 2 * value Data.D_u 2 x - de
  else
    (44-3*z) * dc + (z+4) * dd - 2 * value Data.D_v 2 x - de

/-- The top differential equation is quadratic in z. Its two roots and the sign
of its constant term are checked separately at each stationary slope. -/
public theorem field_values (b : Bool) :
    fieldResidual b 8 = 0 ∧ fieldResidual b 12 = 0 ∧
    fieldResidual b 0 = (if b then 192 else -192) := by
  cases b <;> decide +kernel

/-- Degree bounds of the full field tables in the free velocity, counting η as affine.
Together with the product rule they bound the differentiated stationary equation by two. -/
public theorem velocity_degrees (b : Bool) :
    let j : Fin 24 := if b then 4 else 5
    let vdeg (m : ℕ) := (factors m).count j + (factors m).count 6
    let bound (T : TermTable) (d : ℕ) := T.chunks.flatten.all (fun m => vdeg m.2 ≤ d)
    bound (if b then Data.D_v else Data.D_u) 1 = true ∧
    bound (if b then Data.D_u else Data.D_v) 2 = true ∧
    bound Data.D_e 2 = true ∧ bound Data.D_c 1 = true ∧ bound Data.D_d 1 = true := by
  cases b <;> decide +kernel

end QS.TStar.StationaryFaces
