module

public import QS.Defs.NormalJets
public import QS.Defs.PhysicalRankOneRows

@[expose] public section

namespace QS

/-- [f5853066], X157/disk (1)–(2), REVIEW §1, X162/geometry §§2–3, X164/audit §2.
Rank one gives a normalized strength disk with the actual multiplier and
the shape and curl equations through degree four. The free variation and
the full cubic scalar identity also hold before imposing the rows. -/
def RankOneDisk : Prop :=
  (∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsAngularFilling U Γ B p s I →
      ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ ε : ℝ),
        HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ →
        HasPrimitiveSignature Γ K Ψ 1 ε →
          ∃ (c : DiskScale) (d : RankOne.Disk),
            RankOne.Covers U Γ B p Φ K Ψ F₀ A₀ Ψ₀ ε c d ∧ d.HasRows) ∧
  (∀ (d : RankOne.Data) (J : Set ℝ), d.RegularOn J → d.RiccatiOn J → d.FreeIdentitiesOn J)

end QS
