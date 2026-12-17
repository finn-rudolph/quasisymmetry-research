| file | declarations | source | review | state | sha256 |
|---|---|---|---|---|---|
| `QS/Data/AlgStarInputs.lean` | `StarSeries.rForm`, `nForm`, `residualRow`, `denominator`, `wRow`, `wDenominator` | `swarm/sw run X271 lean-pressure/gen/alg_star.py` from root, X153 S and X158 §3 | 13 and 20, signed section tests | draft X271 | 5dfdb5af34e6668c7a4323c5cc7e4350e97ec04c91cfd6d34ad9001456d15f53 |

Consumers include the series equations in `QS.Proofs.AlgStarSection`,
the X275 mixed matrices and both common axis tests at the star.
The two chart polynomials also apply at the two secondary sites.
The finite residual rows are the inputs shared between the coefficient
comparison and the matrix proofs. No pivot matrices are stored here.
