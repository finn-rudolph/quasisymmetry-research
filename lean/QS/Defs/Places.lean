module

public import QS.Defs.TStarPrimes
public import Mathlib.RingTheory.Valuation.Basic
public import Mathlib.RingTheory.Valuation.ValuationSubring
public import Mathlib.RingTheory.LocalRing.ResidueField.Basic
public import Mathlib.RingTheory.Derivation.Basic
public import Mathlib.RingTheory.Finiteness.Defs
public import Mathlib.Algebra.Algebra.Tower

/-! Places of the function field of an invariant subvariety of the chart, and of its finite
extensions (`statements/N_proof_nodes.md` §5, Invariant subvarieties; `swarm/M152/lemma.md` §0;
English text `lean/statements/PlaceLemma.md`, Objects in the statement).

An irreducible closed `S ⊂ U` is given by its prime ideal `I = I(S)` of the chart ring. Its
function field `ℂ(S)` is the field of fractions of `ChartRing ⧸ I`. A valuation is written
additively, with values in `ℤ ∪ {∞}` (`WithTop ℤ`), and `ν 0 = ∞`. The definitions are made
for every ideal and every commutative ring; the statements apply them to primes and fields. -/

@[expose] public section

namespace QS.TStar

/-- The function field `ℂ(S)` of `S = V(I)`: the ring of fractions of the chart ring modulo
`I`. It is a field when `I` is prime. -/
abbrev FunctionField (I : Ideal ChartRing) : Type := FractionRing (ChartRing ⧸ I)

noncomputable section

/-- The class in `ℂ(S)` of a function on the chart: the fraction with numerator the class
modulo `I` and denominator `1`. -/
def toFF (I : Ideal ChartRing) : ChartRing →+* FunctionField I :=
  algebraMap ChartRing (FunctionField I)

/-- The image in `F'` of a function on the chart: its class in `ℂ(S)`, mapped to the extension
`F'` of `ℂ(S)`. -/
def toExt (I : Ideal ChartRing) (F' : Type) [CommRing F'] [Algebra (FunctionField I) F'] :
    ChartRing →+* F' :=
  (algebraMap (FunctionField I) F').comp (toFF I)

/-- `δ` is the derivation that `D` induces on the extension `F'` of `ℂ(S)`: it agrees with `D`
on the functions of the chart. (For a `D`-stable prime `I` and `F'` algebraic over `ℂ(S)` there
is exactly one such `δ`.) -/
def IsInduced (k : Constants ℂ) (I : Ideal ChartRing) {F' : Type} [CommRing F'] [Algebra ℂ F']
    [Algebra (FunctionField I) F'] (δ : Derivation ℂ F' F') : Prop :=
  ∀ f : ChartRing, δ (toExt I F' f) = toExt I F' (D k f)

/-! ### The functions `k`, `x`, `ℓ`, `σ`, `z` on the chart -/

/-- `k = 1/t`, the inverse of the coordinate `t` in the chart ring (on real data the squared
curvature `K K̄`). -/
def curv : ChartRing := proj (xi 0)

/-- `x = a + δ t / 2` (`statements/N_proof_nodes.md` §5). -/
def xMean (k : Constants ℂ) : ChartRing :=
  coord .a + algebraMap ℂ ChartRing (k.dl / 2) * coord .t

/-- `ℓ = D k / k = - D t / t` (`statements/N_proof_nodes.md` §5), with `k = 1/t`. -/
def ell (k : Constants ℂ) : ChartRing := -(D k (coord .t) * curv)

/-- `σ = δ t + 2 (c - d)` (`statements/N_proof_nodes.md` §4; on real data the torsion is
`i σ / 2`). -/
def sigma (k : Constants ℂ) : ChartRing :=
  algebraMap ℂ ChartRing k.dl * coord .t + 2 * (coord .c - coord .d)

/-- `z = 2 (c - d) + δ t / 2` (`swarm/M158/result.md` §1: `z = 2 (c - d) - β t` with
`β = -δ/2`). -/
def spin (k : Constants ℂ) : ChartRing :=
  2 * (coord .c - coord .d) + algebraMap ℂ ChartRing (k.dl / 2) * coord .t

/-! ### Jets and twisted jets (`swarm/M155/lemma_addendum.md`, Clause T) -/

/-- The jets `r_j` of `statements/N_proof_nodes.md` §4, continued downwards by `r_0 = 1`:
`r_{j+1} = D r_j + u r_j`, so `r_1 = u`. -/
def jetR (k : Constants ℂ) : ℕ → ChartRing
  | 0 => 1
  | j + 1 => D k (jetR k j) + coord .u * jetR k j

/-- The jets `s_j`: `s_0 = 1`, `s_{j+1} = D s_j + v s_j`, so `s_1 = v`. -/
def jetS (k : Constants ℂ) : ℕ → ChartRing
  | 0 => 1
  | j + 1 => D k (jetS k j) + coord .v * jetS k j

/-- The twisted jets `c_[j]`: `c_[0] = c`, `c_[j+1] = D c_[j] - σ c_[j]`. -/
def twistC (k : Constants ℂ) : ℕ → ChartRing
  | 0 => coord .c
  | j + 1 => D k (twistC k j) - sigma k * twistC k j

/-- The twisted jets `d_[j]`: `d_[0] = d`, `d_[j+1] = D d_[j] + σ d_[j]`. -/
def twistD (k : Constants ℂ) : ℕ → ChartRing
  | 0 => coord .d
  | j + 1 => D k (twistD k j) + sigma k * twistD k j

/-! ### Places -/

section Place

variable {F' : Type} [CommRing F'] [Algebra ℂ F']

/-- The family `f` lies in the valuation ring of `ν` and its residues are algebraically
independent over `ℂ`: every nonzero polynomial with complex coefficients takes at `f` a value
of valuation `0` (a unit of the valuation ring). -/
def ResidueIndep (ν : AddValuation F' (WithTop ℤ)) {ι : Type} (f : ι → F') : Prop :=
  (∀ i, 0 ≤ ν (f i)) ∧ ∀ P : MvPolynomial ι ℂ, P ≠ 0 → ν (MvPolynomial.aeval f P) = 0

/-- The residue field of `ν` has transcendence degree `r` over `ℂ`: some `r` elements of the
valuation ring have algebraically independent residues, and no `r + 1` elements do. -/
def ResidueTrdegEq (ν : AddValuation F' (WithTop ℤ)) (r : ℕ) : Prop :=
  (∃ f : Fin r → F', ResidueIndep ν f) ∧ ¬ ∃ f : Fin (r + 1) → F', ResidueIndep ν f

/-- A place of `F'` (`swarm/M152/lemma.md` §0): a valuation with values in `ℤ ∪ {∞}` that is
trivial on `ℂ`, normalized (it takes the value `1`, so its value group is `ℤ`), and divisorial
(its residue field has transcendence degree one less than `F'` over `ℂ`). -/
structure IsPlace (ν : AddValuation F' (WithTop ℤ)) : Prop where
  trivial_on_const : ∀ c : ℂ, c ≠ 0 → ν (algebraMap ℂ F' c) = 0
  normalized : ∃ z : F', ν z = 1
  divisorial : ∃ r : ℕ, Algebra.trdeg ℂ F' = r + 1 ∧ ResidueTrdegEq ν r

/-- `δ` has shift at least `s` at `ν` (`swarm/M152/lemma.md` §0, Definition):
`ν (δ f) ≥ ν f + s` for all `f`. -/
def HasShift (ν : AddValuation F' (WithTop ℤ)) (δ : F' → F') (s : ℤ) : Prop :=
  ∀ f : F', ν f + (s : WithTop ℤ) ≤ ν (δ f)

/-- `s` is the exact shift of `δ` at `ν`: the largest `s` with shift at least `s`. -/
def IsExactShift (ν : AddValuation F' (WithTop ℤ)) (δ : F' → F') (s : ℤ) : Prop :=
  HasShift ν δ s ∧ ¬ HasShift ν δ (s + 1)

/-- `ν` is transversal of order `s + 1` for `δ`: M146's condition (T)
(`swarm/M146/lane/result.md` §1.2) at the order `k = s + 1`. `ν (δ f) = ν f + s` for every `f`
whose valuation is finite and not `0`, and `ν (δ g) > s` for every unit `g` of the valuation
ring. -/
def IsTransversal (ν : AddValuation F' (WithTop ℤ)) (δ : F' → F') (s : ℤ) : Prop :=
  (∀ f : F', ν f ≠ 0 → ν f ≠ ⊤ → ν (δ f) = ν f + (s : WithTop ℤ)) ∧
    ∀ g : F', ν g = 0 → (s : WithTop ℤ) < ν (δ g)

/-- `ν` is `δ`-regular (`statements/N_proof_nodes.md` §5): `δ` maps the valuation ring into
itself and its maximal ideal into itself. -/
def IsDRegular (ν : AddValuation F' (WithTop ℤ)) (δ : F' → F') : Prop :=
  (∀ f : F', 0 ≤ ν f → 0 ≤ ν (δ f)) ∧ ∀ f : F', 0 < ν f → 0 < ν (δ f)

end Place

/-! ### The residue field and the graded derivation (`swarm/M152/lemma.md`, Lemma 0) -/

section Residue

variable {F' : Type} [Field F']

/-- The valuation ring `{ν ≥ 0}` of a valuation of a field. -/
def valRing (ν : AddValuation F' (WithTop ℤ)) : ValuationSubring F' :=
  (AddValuation.toValuation ν).valuationSubring

/-- The residue field of `ν`: its valuation ring modulo the maximal ideal `{ν > 0}`. -/
abbrev ResField (ν : AddValuation F' (WithTop ℤ)) : Type :=
  IsLocalRing.ResidueField (valRing ν)

/-- The residue map of `ν`, from the valuation ring onto the residue field. -/
def resMap (ν : AddValuation F' (WithTop ℤ)) : valRing ν →+* ResField ν :=
  IsLocalRing.residue (valRing ν)

/-- `(dbar, φ)` is the graded derivation of `δ` at `(ν, s, z)` (`swarm/M152/lemma.md`, Lemma 0
(a), (b); `s` a shift of `δ` at `ν`, `z` a uniformizer): `dbar` is the residue derivation,
`dbar (res g) = res (z ^ (-s) δ g)` for `g` in the valuation ring; `φ = res (z ^ (-s-1) δ z)` is
the multiplier; and for `f` with `ν f = n` and leading coefficient `f₀ = res (z ^ (-n) f)`, the
coefficient `res (z ^ (-n-s) δ f)` of `δ f` at order `n + s` is `dbar f₀ + n φ f₀`. An element
of the valuation ring is given together with its value in `F'`. -/
def IsGraded (ν : AddValuation F' (WithTop ℤ)) (δ : F' → F') (s : ℤ) (z : F')
    (dbar : Derivation ℤ (ResField ν) (ResField ν)) (φ : ResField ν) : Prop :=
  (∀ g h : valRing ν, (h : F') = z ^ (-s) * δ g → dbar (resMap ν g) = resMap ν h) ∧
  (∀ h : valRing ν, (h : F') = z ^ (-s - 1) * δ z → φ = resMap ν h) ∧
  ∀ (f : F') (n : ℤ), ν f = (n : WithTop ℤ) → ∀ g h : valRing ν, (g : F') = z ^ (-n) * f →
    (h : F') = z ^ (-n - s) * δ f →
    resMap ν h = dbar (resMap ν g) + n • (φ * resMap ν g)

end Residue

/-- The valuation `ν'` of `F'` lies over the valuation `ν` of `F` with ramification index `e`:
`e ≥ 1` and `ν' = e ν` on `F`. -/
def LiesOver {F F' : Type} [CommRing F] [CommRing F'] [Algebra F F']
    (ν' : AddValuation F' (WithTop ℤ)) (ν : AddValuation F (WithTop ℤ)) (e : ℕ) : Prop :=
  0 < e ∧ ∀ f : F, ν' (algebraMap F F' f) = e • ν f

end

end QS.TStar
