| file | declarations | source | review | state | sha256 |
|---|---|---|---|---|---|
| `QS/Data/AlgStarMixed.lean` | `StarSeries.Mixed.zeroV`, `withPole`, corresponding multipliers and checks | `swarm/sw run X275 lean-pressure/gen/alg_star_mixed.py` from root, X158 §3 | 13 and 20, signed section products | draft X275 | 54128eb2de78953ce4690c393293fa47341ab6a1a41b32d3d7618cccc33982fc |

This file uses X271's AlgStarInputs unchanged, with the integer coefficients
and original variables. The only generated data are multipliers and two
positive clearing factors. The two closed checks of the identities use
the same soundness lemma in QS.Lib.AlgStarMixedCheck. The consumer is
`StarSeries.Constraints.products` in QS.Proofs.AlgStarMixed.
