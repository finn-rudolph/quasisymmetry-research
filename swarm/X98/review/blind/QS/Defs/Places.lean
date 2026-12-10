module

public import QS.Defs.TStarPrimes
public import Mathlib.RingTheory.Valuation.Basic
public import Mathlib.RingTheory.Valuation.ValuationSubring
public import Mathlib.RingTheory.LocalRing.ResidueField.Basic
public import Mathlib.RingTheory.Derivation.Basic
public import Mathlib.RingTheory.Finiteness.Defs
public import Mathlib.Algebra.Algebra.Tower

@[expose] public section

namespace QS.TStar

abbrev FunctionField (I : Ideal ChartRing) : Type := FractionRing (ChartRing ⧸ I)

noncomputable section

def toFF (I : Ideal ChartRing) : ChartRing →+* FunctionField I :=
  algebraMap ChartRing (FunctionField I)

def toExt (I : Ideal ChartRing) (F' : Type) [CommRing F'] [Algebra (FunctionField I) F'] :
    ChartRing →+* F' :=
  (algebraMap (FunctionField I) F').comp (toFF I)

def IsInduced (k : Constants ℂ) (I : Ideal ChartRing) {F' : Type} [CommRing F'] [Algebra ℂ F']
    [Algebra (FunctionField I) F'] (δ : Derivation ℂ F' F') : Prop :=
  ∀ f : ChartRing, δ (toExt I F' f) = toExt I F' (D k f)

def curv : ChartRing := proj (xi 0)

def xMean (k : Constants ℂ) : ChartRing :=
  coord .a + algebraMap ℂ ChartRing (k.dl / 2) * coord .t

def ell (k : Constants ℂ) : ChartRing := -(D k (coord .t) * curv)

def sigma (k : Constants ℂ) : ChartRing :=
  algebraMap ℂ ChartRing k.dl * coord .t + 2 * (coord .c - coord .d)

def spin (k : Constants ℂ) : ChartRing :=
  2 * (coord .c - coord .d) + algebraMap ℂ ChartRing (k.dl / 2) * coord .t

def jetR (k : Constants ℂ) : ℕ → ChartRing
  | 0 => 1
  | j + 1 => D k (jetR k j) + coord .u * jetR k j

def jetS (k : Constants ℂ) : ℕ → ChartRing
  | 0 => 1
  | j + 1 => D k (jetS k j) + coord .v * jetS k j

def twistC (k : Constants ℂ) : ℕ → ChartRing
  | 0 => coord .c
  | j + 1 => D k (twistC k j) - sigma k * twistC k j

def twistD (k : Constants ℂ) : ℕ → ChartRing
  | 0 => coord .d
  | j + 1 => D k (twistD k j) + sigma k * twistD k j

section Place

variable {F' : Type} [CommRing F'] [Algebra ℂ F']

def ResidueIndep (ν : AddValuation F' (WithTop ℤ)) {ι : Type} (f : ι → F') : Prop :=
  (∀ i, 0 ≤ ν (f i)) ∧ ∀ P : MvPolynomial ι ℂ, P ≠ 0 → ν (MvPolynomial.aeval f P) = 0

def ResidueTrdegEq (ν : AddValuation F' (WithTop ℤ)) (r : ℕ) : Prop :=
  (∃ f : Fin r → F', ResidueIndep ν f) ∧ ¬ ∃ f : Fin (r + 1) → F', ResidueIndep ν f

structure IsPlace (ν : AddValuation F' (WithTop ℤ)) : Prop where
  trivial_on_const : ∀ c : ℂ, c ≠ 0 → ν (algebraMap ℂ F' c) = 0
  normalized : ∃ z : F', ν z = 1
  divisorial : ∃ r : ℕ, Algebra.trdeg ℂ F' = r + 1 ∧ ResidueTrdegEq ν r

def HasShift (ν : AddValuation F' (WithTop ℤ)) (δ : F' → F') (s : ℤ) : Prop :=
  ∀ f : F', ν f + (s : WithTop ℤ) ≤ ν (δ f)

def IsExactShift (ν : AddValuation F' (WithTop ℤ)) (δ : F' → F') (s : ℤ) : Prop :=
  HasShift ν δ s ∧ ¬ HasShift ν δ (s + 1)

def IsTransversal (ν : AddValuation F' (WithTop ℤ)) (δ : F' → F') (s : ℤ) : Prop :=
  (∀ f : F', ν f ≠ 0 → ν f ≠ ⊤ → ν (δ f) = ν f + (s : WithTop ℤ)) ∧
    ∀ g : F', ν g = 0 → (s : WithTop ℤ) < ν (δ g)

def IsDRegular (ν : AddValuation F' (WithTop ℤ)) (δ : F' → F') : Prop :=
  (∀ f : F', 0 ≤ ν f → 0 ≤ ν (δ f)) ∧ ∀ f : F', 0 < ν f → 0 < ν (δ f)

end Place

section Residue

variable {F' : Type} [Field F']

def valRing (ν : AddValuation F' (WithTop ℤ)) : ValuationSubring F' :=
  (AddValuation.toValuation ν).valuationSubring

abbrev ResField (ν : AddValuation F' (WithTop ℤ)) : Type :=
  IsLocalRing.ResidueField (valRing ν)

def resMap (ν : AddValuation F' (WithTop ℤ)) : valRing ν →+* ResField ν :=
  IsLocalRing.residue (valRing ν)

def IsGraded (ν : AddValuation F' (WithTop ℤ)) (δ : F' → F') (s : ℤ) (z : F')
    (dbar : Derivation ℤ (ResField ν) (ResField ν)) (φ : ResField ν) : Prop :=
  (∀ g h : valRing ν, (h : F') = z ^ (-s) * δ g → dbar (resMap ν g) = resMap ν h) ∧
  (∀ h : valRing ν, (h : F') = z ^ (-s - 1) * δ z → φ = resMap ν h) ∧
  ∀ (f : F') (n : ℤ), ν f = (n : WithTop ℤ) → ∀ g h : valRing ν, (g : F') = z ^ (-n) * f →
    (h : F') = z ^ (-n - s) * δ f →
    resMap ν h = dbar (resMap ν g) + n • (φ * resMap ν g)

end Residue

def LiesOver {F F' : Type} [CommRing F] [CommRing F'] [Algebra F F']
    (ν' : AddValuation F' (WithTop ℤ)) (ν : AddValuation F (WithTop ℤ)) (e : ℕ) : Prop :=
  0 < e ∧ ∀ f : F, ν' (algebraMap F F' f) = e • ν f

end

end QS.TStar
