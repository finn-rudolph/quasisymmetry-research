module

public import QS.Lib.CollisionJetEvaluation
import QS.Lib.CollisionFrozenEvaluation
import QS.Lib.CollisionSourceChecks

public section
namespace QS.TStar.Grading

theorem frozen_affine_at {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R)
    (k : Constants ℂ) (hk : k.dl = 1) (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (z : R) :
    AffineAt c k q z :=
  affineAt_of_rawBandChecks collisionSource_checked c k hk q hq z

end QS.TStar.Grading
