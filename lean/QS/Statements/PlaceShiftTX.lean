module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- `swarm/M176/K4_sheet.md` §2.1, Lemma T ([b3997828] as proposed in M176 REVIEW §3;
`swarm/M176/b400eeac_place.md` §2).
Over the generic point of t = 0 in the (t,x)-plane, the exact shift is the smaller
of the values of ℓ and Dx. Strict inequality on the ℓ side gives transversality.
In the other order the residue derivation acts nontrivially on the residue of x. -/
def PlaceShiftTX : Prop :=
  ∀ k : Constants ℂ,
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I →
      trdegMod I = 2 →
      ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
        [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
        (δ : Derivation ℂ F' F'), IsInduced k I δ →
        ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν →
          let val : ChartRing → WithTop ℤ := fun f => ν (toExt I F' f)
          0 < val (coord .t) → ResidueIndep ν ![toExt I F' (xMean k)] →
          ∃ s : ℤ, (s : WithTop ℤ) = min (val (ell k)) (val (D k (xMean k))) ∧
            IsExactShift ν δ s ∧
            (val (ell k) < val (D k (xMean k)) → IsTransversal ν δ s) ∧
            (val (D k (xMean k)) ≤ val (ell k) → ∀ p : F', ν p = 1 →
              ∃ (g : valRing ν) (dbar : Derivation ℤ (ResField ν) (ResField ν)) (φ : ResField ν),
                (g : F') = toExt I F' (xMean k) ∧ IsGraded ν δ s p dbar φ ∧ dbar (resMap ν g) ≠ 0)

end QS
