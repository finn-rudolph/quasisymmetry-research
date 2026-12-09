module

public import QS.Defs.TStarPrimes
public import QS.Data.TStarUpperCoefficients
public import Mathlib.Algebra.QuadraticAlgebra.Basic
public import Mathlib.FieldTheory.IntermediateField.Adjoin.Defs
public import Mathlib.RingTheory.MvPolynomial.WeightedHomogeneous
public import Mathlib.RingTheory.PowerSeries.Basic

/-! The position field, charged derivatives, gradings and first layer at velocity infinity.
The letters of the universal Laurent expressions are those of `TStar.symbols`. Row numbers
`3b+j` in X89 and M165 index the j-th charged derivative of the b-th seed. -/

@[expose] public section

namespace QS.TStar

noncomputable section
open scoped nonZeroDivisors

/-- The Laurent position subalgebra of the chart, including all three inverse coordinates. -/
def positions : Subalgebra ℂ ChartRing :=
  Algebra.adjoin ℂ (Set.range (fun i => coord (position i)) ∪ Set.range (fun i => proj (xi i)))

/-- The restriction of the prime ideal to the position torus is zero. -/
def DominatesPositions (I : Ideal ChartRing) : Prop :=
  ∀ p ∈ positions, p ∈ I → p = 0

/-- Function field of the closure of the position image, inside the prime's function field. -/
def positionField (I : Ideal ChartRing) [I.IsPrime] :
    IntermediateField ℂ (FractionRing (ChartRing ⧸ I)) :=
  let p : Fin 3 → FractionRing (ChartRing ⧸ I) := fun j =>
    Localization.mk (Ideal.Quotient.mk I (coord (position j))) (1 : (ChartRing ⧸ I)⁰)
  IntermediateField.adjoin ℂ (Set.range p)

/-- The first nine rows, in X89 order. The base rows and derivation here are frozen. -/
def chargedRow (k : Constants ℂ) (i : Fin 9) : ChartRing :=
  let b : Fin 3 := ⟨i.val / 3, by omega⟩
  let m : ℤ := ![0, 1, -1] b
  let charged := fun f : ChartRing => D k f + m * (coord .a - 2 * coord .c) * f
  charged^[i.val % 3] (row k b.castSucc)

def nineRowIdeal (k : Constants ℂ) : Ideal ChartRing := Ideal.span (Set.range (chargedRow k))

namespace Grading

abbrev Universal := MvPolynomial (Fin 24) ℚ
abbrev Mon := Fin 24 →₀ ℕ

/-- N_proof_nodes §4 (R2), including the inverse letters and the fourteen constants. -/
def dilationWeight : Fin 24 → ℤ :=
  ![-2, 1, 1, 1, 1, 1, 2, 2, -1, -1, 3, 2, 2, 2, 2, 0, -1, 0, -1, -2, 0, -1, -2, -3]

def velocityWeight : Fin 24 → ℕ :=
  ![0, 0, 0, 1, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

def velocityDegree (m : Mon) : ℕ := Finsupp.weight velocityWeight m

def stateDegree (m : Mon) : ℤ :=
  (velocityDegree m : ℤ) + m 0 + m 1 + m 2 - m 7 - m 8 - m 9

/-- The weight-d summand, including zero when the nominal degree drops. -/
def weightedForm (w : Fin 24 → ℤ) (d : ℤ) (f : Universal) : Universal :=
  MvPolynomial.weightedHomogeneousComponent w d f

def coordVelocityWeight : Coord → ℕ
  | .a | .u | .v => 1
  | .eta => 2
  | _ => 0

/-- The degree-raising-by-one component of the frozen field in the localized chart. -/
def velocityField (k : Constants ℂ) (j : Coord) : ChartRing :=
  proj (MvPolynomial.weightedHomogeneousComponent (Sum.elim coordVelocityWeight (fun _ => 0))
    (coordVelocityWeight j + 1) (field k j))

abbrev letter (i : Fin 24) : Universal := MvPolynomial.X i

/-- Cancel each opposite pair of position exponents before inspecting monomial support. -/
def laurentNormal (f : Universal) : Universal :=
  ∑ m ∈ f.support, MvPolynomial.monomial
    (Finsupp.equivFunOnFinite.symm (fun i : Fin 24 =>
      if h : i.val < 3 then m i - m ⟨i.val + 7, by omega⟩
      else if h : 7 ≤ i.val ∧ i.val < 10 then m i - m ⟨i.val - 7, by omega⟩
      else m i)) (f.coeff m)

/-- Leading form of a Laurent polynomial in the specified integer weights. In the zero
polynomial there are no terms of maximal weight. -/
def weightedLeadingForm (w : Fin 24 → ℤ) (p : Universal) : Universal :=
  let f := laurentNormal p
  match MvPolynomial.weightedTotalDegree' w f with
  | none => 0
  | some d => weightedForm w d f

def universalField (j : Coord) : Universal := (fieldTable j).eval letter

/-- Differentiate the universal representative with constants fixed and the Laurent inverse rule. -/
def universalD : Derivation ℚ Universal Universal :=
  MvPolynomial.mkDerivation ℚ (fun i =>
    if h : i.val < 7 then universalField (![Coord.t, .c, .d, .a, .u, .v, .eta] ⟨i, h⟩)
    else if h' : i.val < 10 then
      -(letter i)^2 * universalField (position ⟨i.val - 7, by omega⟩)
    else 0)

/-- X89's eight order-zero seeds. For the last four, use the Laurent identities of
M163 Theorem A against the frozen four tables and their ordinary derivatives. -/
def universalSeed (b : Fin 8) : Universal :=
  let r := fun j : Fin 4 => (rowTable j).eval letter
  if h : b.val < 4 then r ⟨b, h⟩ else
    let basis := ![r 0, r 1, r 2, r 3, universalD (r 1), universalD (r 2)]
    ∑ j : Fin 6, (UpperSeed.coefficients ⟨b.val - 4, by omega⟩ j).eval letter * basis j

def seedIndex (i : Fin 24) : Fin 8 := ⟨i.val / 3, by omega⟩

def seedCharge : Fin 8 → ℤ := ![0, 1, -1, 4, 2, 0, -2, -4]

def universalRow (i : Fin 24) : Universal :=
  let b := seedIndex i
  let charged := fun f : Universal => universalD f + (seedCharge b : Universal) * (letter 3 - 2 * letter 1) * f
  laurentNormal (charged^[i.val % 3] (universalSeed b))

def nominalVelocity (i : Fin 24) : ℕ :=
  ![4, 5, 5, 6, 6, 6, 6, 6] (seedIndex i) + i.val % 3

/-- The power of t in the unit t^ν c d at the velocity top. -/
def unitExponent (i : Fin 24) : ℤ := ![2, 1, 0, 3, 2, 1, 0, -1] (seedIndex i)

def radialDepth (i : Fin 24) (m : Mon) : ℤ :=
  (nominalVelocity i : ℤ) + unitExponent i + 2 - stateDegree m

/-- Profile weights for the additive depth rule, in frozen symbol order. After the triangular
change of variables the slots for ω_F, ℓ_FG, m_FGG represent g, k, b, with the same weights. -/
def profileDepth : Fin 13 → ℕ := ![2, 5, 8, 11, 3, 2, 6, 5, 4, 9, 8, 7, 6]

def profileLetter (p : Fin 13) : Fin 24 := ⟨11 + p.val, by omega⟩

def totalProfileDepth (m : Mon) : ℕ := ∑ p : Fin 13, profileDepth p * m (profileLetter p)

/-- Set δ=1 and optionally change from ω_F, ℓ_FG, m_FGG to g, k, b as in M162. -/
def depthRow (changed : Bool) (i : Fin 24) : Universal :=
  let g := letter 15
  let k := letter 18
  let b := letter 22
  MvPolynomial.aeval (fun j =>
    if j = 10 then 1
    else if changed && j == 15 then 4 + g
    else if changed && j == 18 then MvPolynomial.C (1/2 : ℚ) * (k - (4 + g) * letter 16)
    else if changed && j == 22 then b - (4 + g) * letter 19
    else letter j) (universalRow i)

def nineIndex (i : Fin 9) : Fin 24 := i.castLE (by decide)

def profileG (k : Constants ℂ) := k.omF - 4
def profileK (k : Constants ℂ) := 2 * k.lFG + k.omF * k.omG

/-- Substitute frozen symbols directly into a commutative ring, including a radial variable
z and a homogenizing variable h. At z=1 this is ordinary weighted homogenization. The
nominal velocity and state bounds in X88 §2 give nonnegative exponents. -/
def homogenizedAt {A : Type*} [CommRing A] (C : ℚ →+* A) (i : Fin 24)
    (vals : Fin 24 → A) (z h : A) : A :=
  let f := universalRow i
  ∑ m ∈ f.support, C (f.coeff m) * m.prod (fun j n => vals j ^ n) *
    z ^ (radialDepth i m).toNat * h ^ (nominalVelocity i - velocityDegree m)

def chartLetters {A : Type*} [CommRing A] (C : ℂ →+* A) (k : Constants ℂ)
    (q qi : Fin 3 → A) (a u v e : A) : Fin 24 → A :=
  symbols (q 0) (q 1) (q 2) a u v e (qi 0) (qi 1) (qi 2) C k

/-- Universal boundary polynomial bᵢ over ℚ[a,u,v,η,G], normalized by t^ν c d.
At the unit position choose ω_F=4+16G. The boundary statement asserts the recovery of the
actual top at *all* positions and profiles from these polynomials. -/
def boundaryForm (i : Fin 9) : MvPolynomial (Fin 5) ℚ :=
  let X : Fin 5 → MvPolynomial (Fin 5) ℚ := MvPolynomial.X
  let k : Constants (MvPolynomial (Fin 5) ℚ) :=
    ⟨1, 1, 0, 0, 0, 4 + 16 * X 4, 0, 0, 0, 0, 0, 0, 0, 0⟩
  homogenizedAt MvPolynomial.C (nineIndex i)
    (symbols 1 1 1 (X 0) (X 1) (X 2) (X 3) 1 1 1 id k) 1 0

abbrev PositionK := FractionRing (MvPolynomial (Fin 3) ℂ)
abbrev Covered := MvPolynomial (Fin 5) PositionK

/-- At the generic position, homogeneous coordinates are (a,u,v,w,h) and η=2w². -/
def coveredRow (k : Constants ℂ) (i : Fin 9) : Covered :=
  let q := fun j : Fin 3 => algebraMap (MvPolynomial (Fin 3) ℂ) PositionK (MvPolynomial.X j)
  let X : Fin 5 → Covered := MvPolynomial.X
  let vals := chartLetters (MvPolynomial.C.comp (algebraMap ℂ PositionK)) k
    (fun j => MvPolynomial.C (q j)) (fun j => MvPolynomial.C (q j)⁻¹)
    (X 0) (X 1) (X 2) (2 * X 3 ^ 2)
  homogenizedAt (MvPolynomial.C.comp (algebraMap ℚ PositionK)) (nineIndex i) vals 1 (X 4)


/-- Coefficients of h in (v₀,v₁,η₀,η₁,s₀,s₁) for v=v₀+v₁x, η=η₀+η₁x and x²=s₀+s₁x.
Only these six coefficients enter the first h-layer. -/
structure FirstCorrection (R : Type*) where
  v0 : R
  v1 : R
  e0 : R
  e1 : R
  s0 : R
  s1 : R

/-- The second root on the velocity boundary at the position (T,C,D)/z. -/
def splitRoot {R : Type*} [CommRing R] (C : ℂ →+* R) (k : Constants ℂ)
    (q : Fin 3 → ℂ) (z : R) : R :=
  C (profileG k / (12 * q 0 * q 1 * q 2)) * z^3

/-- Evaluate the position-unit-normalized homogeneous row at a first-order lift. The
auxiliary series variable is h. Lifts differing by O(h²) have identical coefficients
at h⁰ and h¹. -/
def liftedRow {R : Type*} [CommRing R] (C : ℂ →+* R) (k : Constants ℂ)
    (q : Fin 3 → ℂ) (z : R) (p : FirstCorrection R) (i : Fin 24) :
    QuadraticAlgebra (PowerSeries R)
      (PowerSeries.X * PowerSeries.C p.s0)
      (PowerSeries.C (splitRoot C k q z) + PowerSeries.X * PowerSeries.C p.s1) :=
  let h : PowerSeries R := PowerSeries.X
  let U := splitRoot C k q z
  let jet := fun (a b : R) => PowerSeries.C a + h * PowerSeries.C b
  let A := QuadraticAlgebra (PowerSeries R) (h * PowerSeries.C p.s0) (jet U p.s1)
  let lift := (algebraMap (PowerSeries R) A).comp (PowerSeries.C : R →+* PowerSeries R)
  let scalar := lift.comp C
  let u : A := ⟨0, 1⟩
  let v : A := ⟨jet U p.v0, jet (-1) p.v1⟩
  let e : A := ⟨jet (-(C (1/2)) * U) p.e0, jet 1 p.e1⟩
  let vals := chartLetters scalar k (fun j => scalar (q j)) (fun j => scalar (q j)⁻¹) 1 u v e
  scalar ((q 0 ^ unitExponent i * q 1 * q 2)⁻¹) *
    homogenizedAt (scalar.comp (algebraMap ℚ ℂ)) i vals (lift z) (algebraMap (PowerSeries R) A h)

/-- The pair of first-h coefficients is an element of the boundary quadratic algebra x²=Ux. -/
def firstLayer {R : Type*} [CommRing R] (C : ℂ →+* R) (k : Constants ℂ)
    (q : Fin 3 → ℂ) (z : R) (p : FirstCorrection R) (i : Fin 24) :
    QuadraticAlgebra R 0 (splitRoot C k q z) :=
  let f := liftedRow C k q z p i
  ⟨PowerSeries.coeff 1 f.re, PowerSeries.coeff 1 f.im⟩

/-- Rows 0, 3, 6 vanish modulo h² in the lifted algebra based on
v=U−x, η=x−U/2 and x²=Ux at h=0. -/
def IsPivotCorrection {R : Type*} [CommRing R] (C : ℂ →+* R) (k : Constants ℂ)
    (q : Fin 3 → ℂ) (z : R) (p : FirstCorrection R) : Prop :=
  ∀ j : Fin 3,
    let i : Fin 24 := ⟨3*j.val, by omega⟩
    let f := liftedRow C k q z p i
    PowerSeries.coeff 0 f.re = 0 ∧ PowerSeries.coeff 0 f.im = 0 ∧ firstLayer C k q z p i = 0

/-- Half the trace of the normalized first layer along a radial direction. -/
def centeredLayer (k : Constants ℂ) (q : Fin 3 → ℂ)
    (p : FirstCorrection (PowerSeries ℂ)) (i : Fin 24) : PowerSeries ℂ :=
  let C : ℂ →+* PowerSeries ℂ := PowerSeries.C
  let z : PowerSeries ℂ := PowerSeries.X
  let r := firstLayer C k q z p i
  r.re + C (1/2) * splitRoot C k q z * r.im

/-- M165 Lemma 12 uses X89's line normalization, multiplying the unit-normalized row by CD
on the lines (1,C,D)/z. -/
def lineLayer (k : Constants ℂ) (q : Fin 3 → ℂ) (p : FirstCorrection (PowerSeries ℂ))
    (i : Fin 9) : QuadraticAlgebra (PowerSeries ℂ) 0 (splitRoot PowerSeries.C k q PowerSeries.X) :=
  let r := firstLayer PowerSeries.C k q PowerSeries.X p (nineIndex i)
  PowerSeries.C (q 1 * q 2) • r

end Grading
end
end QS.TStar
