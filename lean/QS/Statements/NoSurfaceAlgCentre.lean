module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- `swarm/M176/K4_sheet.md` §2.7 [0e11e0c0] (ii), (iii), `swarm/X84/algebraic_centre.md`.
On a moving surface with nonconstant t, x cannot be algebraic over ℂ(t). -/
def NoSurfaceAlgCentre : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I →
      trdegMod I = 2 → ¬ ConstMod I (coord .t) →
      (∃ P : MvPolynomial (Fin 2) ℂ, P ≠ 0 ∧
        MvPolynomial.aeval ![coord .t, xMean k] P ∈ I) → False

end QS
