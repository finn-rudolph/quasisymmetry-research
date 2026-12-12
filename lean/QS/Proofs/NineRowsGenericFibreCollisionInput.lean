module

public import QS.Data.NineRowsGenericFibreCollisionJets
public import QS.Proofs.NineRowsGenericFibreFaceValues
public import QS.Lib.NineRowsGenericFibreWeighted

/-! M165 C8. Select the three quadratic lifts and their divided rows from
the generated certificate. The packed letters begin with z,h and continue
with the thirteen profiles, with g,k,b replacing omF,lFG,mFGG. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place CollisionJets TStar.Grading
noncomputable section

inductive CollisionCase | k135 | g135 | g123 deriving DecidableEq

def CollisionCase.direction : CollisionCase → Direction | .g123 => .d123 | _ => .d135
def CollisionCase.wz : CollisionCase → ℕ | .k135 => 4 | _ => 2
def CollisionCase.wh : CollisionCase → ℕ | .k135 => 5 | _ => 3
def CollisionCase.pOrder : CollisionCase → ℕ | .k135 => 40 | _ => 24
def CollisionCase.dOrder : CollisionCase → ℕ | .k135 => 35 | _ => 21

def CollisionCase.pivot : CollisionCase → Fin 6 → Poly
  | .k135 => ![K135.v0,K135.v1,K135.e0,K135.e1,K135.s0,K135.s1]
  | .g135 => ![G135.v0,G135.v1,G135.e0,G135.e1,G135.s0,G135.s1]
  | .g123 => ![G123.v0,G123.v1,G123.e0,G123.e1,G123.s0,G123.s1]

def CollisionCase.residual : CollisionCase → Fin 4 → Poly × Poly
  | .k135 => ![(K135.a1,K135.b1),(K135.a2,K135.b2),(⟨[],1⟩,⟨[],1⟩),(⟨[],1⟩,⟨[],1⟩)]
  | .g135 => ![(G135.a1,G135.b1),(G135.a2,G135.b2),(G135.a4,G135.b4),(G135.a7,G135.b7)]
  | .g123 => ![(G123.a1,G123.b1),(G123.a2,G123.b2),(G123.a4,G123.b4),(G123.a7,G123.b7)]

def CollisionCase.norm : CollisionCase → Poly | .k135 => K135.norm | .g135 => G135.norm | .g123 => G123.norm
def CollisionCase.minor : CollisionCase → Poly | .k135 => K135.minor | .g135 => G135.minor | .g123 => G123.minor
def CollisionCase.normScale : CollisionCase → ℚ | .k135 => K135.normScale | .g135 => G135.normScale | .g123 => G123.normScale
def CollisionCase.minorScale : CollisionCase → ℚ | .k135 => K135.minorScale | .g135 => G135.minorScale | .g123 => G123.minorScale

def profileLetter (k : TStar.Constants ℂ) (j : ℕ) : ℂ :=
  if h : j<13 then
    ![k.hF,k.hFF,k.hFFF,k.hFFFF,profileG k,k.omG,k.lFF,profileK k,k.lGG,k.mFFF,k.mFFG,
      k.mFGG+k.omF*k.lGG,k.mGGG] ⟨j,h⟩ else 0

def collisionInput {R : Type} [NonAssocSemiring R] (σ : ℂ →+* R) (k : TStar.Constants ℂ) (z h : R) : ℕ → R
  | 0 => z
  | 1 => h
  | j+2 => σ (profileLetter k j)

def collisionPairCase (k : TStar.Constants ℂ) (d : Direction) : CollisionCase :=
  if profileK k ≠ 0 then .k135 else match d with | .d135 => .g135 | .d123 => .g123

def edgeMinorAxial : Poly :=
  ⟨G135.minor.num.map (fun t => (t.1,t.2-256)),G135.minor.den⟩

theorem collision_positive (c : CollisionCase) :
    0<c.norm.den ∧ 0<c.minor.den ∧ c.normScale ≠ 0 ∧ c.minorScale ≠ 0 := by cases c <;> decide +kernel

end
end QS.NineRowsGenericFibreProof
