module

public import QS.Defs.Levels
public import QS.Data.JetRowsL34

@[expose] public section

namespace QS

open scoped ContDiff ComplexConjugate

open TStar

/-- Quadrupole-free arcs, on jets: graph [8af2d63b] (`swarm/X73/zero_quadrupole.md`, the real part) in the form of
`swarm/M156/composition.tex` §1, (C6); `statements/N_proof_nodes.md` §3, (L6). The frozen `QS.QZero` is its field
form.
Let `K`, `g` be `C^∞` complex functions on an interval and `k` real constants, with (L2) at `Q = 0`
(`K' = g`, `g' = h_F K`), `Im(K̄ g) ≠ 0`, and the rows of levels 3 and 4 zero at the jets with `Q_j = Q̄_j = 0`, the
barred symbols being the complex conjugates. Then `K K̄` and `g / K` are constant on the interval. -/
def QZeroJets : Prop :=
  ∀ (K g : ℝ → ℂ) (a b : ℝ) (k : Constants ℝ),
    ContDiffOn ℝ ∞ K (Set.Ioo a b) → ContDiffOn ℝ ∞ g (Set.Ioo a b) →
    (∀ s ∈ Set.Ioo a b, HasDerivAt K (g s) s ∧ HasDerivAt g ((k.hF : ℂ) * K s) s) →
    (∀ s ∈ Set.Ioo a b, (conj (K s) * g s).im ≠ 0) →
    (∀ s ∈ Set.Ioo a b,
      jetValue JetRows.C3 JetRows.C3_den
        (jetVal (K s) (conj (K s)) (g s) (conj (g s)) (fun _ => 0) (fun _ => 0) (complexConstants k)) = 0 ∧
      jetValue JetRows.W11 JetRows.W11_den
        (jetVal (K s) (conj (K s)) (g s) (conj (g s)) (fun _ => 0) (fun _ => 0) (complexConstants k)) = 0 ∧
      jetValue JetRows.H03 JetRows.H03_den
        (jetVal (K s) (conj (K s)) (g s) (conj (g s)) (fun _ => 0) (fun _ => 0) (complexConstants k)) = 0 ∧
      jetValue JetRows.H12 JetRows.H12_den
        (jetVal (K s) (conj (K s)) (g s) (conj (g s)) (fun _ => 0) (fun _ => 0) (complexConstants k)) = 0 ∧
      jetValue JetRows.H21 JetRows.H21_den
        (jetVal (K s) (conj (K s)) (g s) (conj (g s)) (fun _ => 0) (fun _ => 0) (complexConstants k)) = 0 ∧
      jetValue JetRows.H30 JetRows.H30_den
        (jetVal (K s) (conj (K s)) (g s) (conj (g s)) (fun _ => 0) (fun _ => 0) (complexConstants k)) = 0) →
    ∀ s ∈ Set.Ioo a b, ∀ s' ∈ Set.Ioo a b,
      K s * conj (K s) = K s' * conj (K s') ∧ g s / K s = g s' / K s'

end QS
