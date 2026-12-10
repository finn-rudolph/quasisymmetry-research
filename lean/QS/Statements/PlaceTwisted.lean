module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- Clause T, part (i), of the place lemma (graph fact b3997828;
`swarm/M155/lemma_addendum.md`, Clause T), as identities in the chart ring; English text
`lean/statements/PlaceLemma.md`, Statement 5.
At all complex constants: the jets are the twisted jets divided by `c` and `d`,
`c r_j = c_[j]` and `d s_j = d_[j]` for every `j`, and `2 η = r_2 - s_2`. -/
def PlaceTwisted : Prop :=
  ∀ k : Constants ℂ,
    (∀ j : ℕ, coord .c * jetR k j = twistC k j ∧ coord .d * jetS k j = twistD k j) ∧
    2 * coord .eta = jetR k 2 - jetS k 2

end QS
