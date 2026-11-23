Last updated 2026-11-22 20:07 by X41 (Codex)

# Real points of the constructed stage-10 family

Evidence: written parity argument and exact Sturm calculations. All statements
concern the constructed F/G family; full Sigma10 completeness is not assumed.
Original-J sufficiency and regular maps are in regular_reconstruction.md.

For every real pair with g(6h+g)(2h-g)!=0, this family has at least one real
point. Indeed its finite real algebra has dimension9. If it had no real point,
every residue field in its Artin decomposition would be C. Each local factor
would then have even real dimension, contradicting total dimension9. This
argument permits nonreduced fibres and does not need the a2 graph coordinate.
The reconstructed background and normalized kernel are real because all maps
have real rational coefficients and nonzero stated denominators.

In the elliptic region g(g-4h)>0, the line g=2h cannot occur. The only exception
to the odd-length argument is therefore g=-6h. At its four Delta=0 geometric
values, the true fibre length7 is again odd; whenever such a parameter value
is real it has a real constructed resonance. The generic rank8 fibres on that
line can have no real points.

Exact examples on g=-6h, with every polynomial squarefree and its graph guard
nonzero, are:

| h | g | real constructed points among eight |
|---|---|---:|
| 1/20 | -3/10 | 0 |
| 1/10 | -3/5 | 6 |
| 1/8 | -3/4 | 4 |
| 1/2 | -3 | 6 |
| 1 | -6 | 6 |
| 2 | -12 | 6 |

All these pairs are elliptic. Thus even within this parameter line the real
count varies, and the complex finite-flat degree alone does not determine it.
The first row is not a proof that the FULL original resonance fibre has no
real points; possible additional full components remain a separate question.
At h=0,g=1, the constructed nonic has exactly one real point, with its free
stage-10 a7 coordinate transported as described in the tail identities.

The reproducible checker real_guard_counts.py uses rational Sturm sequences
and independent selected root-count checks; its exact data are
runs/real_guard_counts.json and .txt. The other parameter samples and full
S9 monodromy proof are in nonic_motion.md. A complete real discriminant
classification on the degree8 line has not been computed here.
