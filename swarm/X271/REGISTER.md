| file | declarations | source | review | state | sha256 |
|---|---|---|---|---|---|
| `QS/Data/AlgStarInputs.lean` | `StarSeries.rForm`, `nForm`, `residualRow`, `denominator`, `wRow`, `wDenominator` | `swarm/sw run X271 lean-pressure/gen/alg_star.py` from root, X153 S and X158 §3 | 13 and 20, signed section tests | draft X271 | 2180f5c3823aed9e87080dd3f0d94419f8480f2978181954e49eb9fc3fb7b5a5 |

Consumers include the series equations in `QS.Proofs.AlgStarSection`,
the X275 mixed matrices and both common axis tests at the star.
The two chart polynomials also apply at the two secondary sites.
The finite residual rows are the inputs shared between the coefficient
comparison and the matrix proofs. No pivot matrices are stored here.
