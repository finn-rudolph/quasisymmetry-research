module

public import QS.Proofs.NineRowsGenericFibrePivotOrigin
public import QS.Lib.NineRowsGenericFibreBalanced
public import QS.Data.NineRowsGenericFibreCollisionRowsK135
public import QS.Data.NineRowsGenericFibreCollisionRowsG135
public import QS.Data.NineRowsGenericFibreCollisionRowsG123
import QS.Lib.CertChart

/-! Source and target for the finite radial row comparison. Velocity
powers are stored in the three highest slots. The c,d position biases
are restored before comparing the frozen integer numerators. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading CollisionCoefficients
noncomputable section

def coefficientTable (c : CollisionCase) (i : Fin 9) : List (ℕ × Poly) :=
  match c with
  | .k135 => ![K135.row0,K135.row1,K135.row2,K135.row3,[],[],K135.row6,[],[]] i
  | .g135 => ![G135.row0,G135.row1,G135.row2,G135.row3,G135.row4,[],G135.row6,G135.row7,[]] i
  | .g123 => ![G123.row0,G123.row1,G123.row2,G123.row3,G123.row4,[],G123.row6,G123.row7,[]] i

def rowPrecision (c : CollisionCase) := c.pOrder+c.wh
def rowFactor (c : CollisionCase) (i : Fin 9) : ℚ :=
  storedDen i*((dirNat c.direction 1 : ℚ)*(dirNat c.direction 2 : ℚ))^positionBias i

def liftExps (i : Fin 9) (m : ℕ) : Fin 18 → ℕ :=
  ![stateTarget i-packedState m,velocityTarget i-packedVelocity m,
    digit m 8,digit m 9,digit m 10,digit m 11,0,digit m 13,digit m 14,0,digit m 16,digit m 17,digit m 18,0,digit m 20,
    digit m 4,digit m 5,digit m 6]

def liftCode (i : Fin 9) (m : ℕ) := packDigits (List.ofFn (liftExps i m))

def rawProfile {E : Type} (o : TableOps E) (X : ℕ → E) (c : CollisionCase) : Fin 3 → E :=
  let F := o.add (o.rat 4) (X 6)
  let K := if c=.k135 then X 9 else o.rat 0
  ![F,o.mul (o.rat (1/2)) (tableDiff o K (o.mul F (X 7))),tableDiff o (X 13) (o.mul F (X 10))]

def keepCoeff (c : CollisionCase) (i : Fin 9) (m : ℕ) :=
  decide (c.wz*(stateTarget i-packedState m)+c.wh*(velocityTarget i-packedVelocity m) ≤ rowPrecision c)

def rawTerm (c : CollisionCase) (i : Fin 9) (t : ℤ × ℕ) : Option Poly :=
  let o := ordinaryOps
  let p := rawProfile o (fun j => some (varPoly j)) c
  let n := t.1*stateCoeff c.direction t.2
  let f := some (⟨[(n,liftCode i t.2)],1⟩ : Poly)
  let power (a : Option Poly) (e : ℕ) (b : Option Poly) := if e=0 then b else o.mul b (tablePower o a e)
  power (p 2) (digit t.2 19) (power (p 1) (digit t.2 15) (power (p 0) (digit t.2 12) f))

def sourceCoefficients (c : CollisionCase) (i : Fin 9) :=
  balancedSum ordinaryOps (((storedRow i).filter (fun t => keepCoeff c i t.2)).map (rawTerm c i))

def tableCoefficients (c : CollisionCase) (i : Fin 9) :=
  let terms := (coefficientTable c i).map (fun t =>
    ordinaryOps.mul (some (⟨[(1,256^15*t.1)],1⟩ : Poly)) (some t.2))
  ordinaryOps.mul (ordinaryOps.rat (rowFactor c i)) (balancedSum ordinaryOps terms)

def rowCoefficientCheck (c : CollisionCase) (i : Fin 9) := samePoly (sourceCoefficients c i) (tableCoefficients c i)

def coeffAt {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase) (i : Fin 9) :=
  ((coefficientTable c i).map (fun t => mono (fun j => x (j+15)) t.1 * t.2.qeval x)).sum

theorem tableCoefficients_read {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase) (i : Fin 9)
    (hp : ∀ t ∈ coefficientTable c i, 0<t.2.den) :
    polyRep x (tableCoefficients c i) (algebraMap ℚ A (rowFactor c i)*coeffAt x c i) := by
  let r := ordinaryRep x
  apply r.mul (r.rat _)
  apply balanced_read r
  intro t ht
  apply r.mul
  · intro s hs; cases Option.some.inj hs
    refine ⟨Nat.zero_lt_one,?_⟩
    simp only [Poly.qeval,Nat.cast_one,div_one,map_one,one_mul,eval_cons,Int.cast_one,eval_nil,add_zero]
    simpa only [Nat.zero_add,mono_zero,one_mul] using mono_append_code x 15 0 t.1 (by decide)
  · intro s hs; cases Option.some.inj hs; exact ⟨hp t ht,rfl⟩

end
end QS.NineRowsGenericFibreProof
