Last updated 2026-11-30 04:15 by M123 (Claude Opus 5.5) -- DRAFT, completed at the end of the lane

# M123 result: (AX)(i) at stage 10 on families, by exact certificates in the jets AND the family parameter

## Most important first

1. **Exact: stage 10 holds on the whole ray through M112's point.** J_10(t(-1, 2, -1/2)) is empty for every t != 0
   (complex jets included), relative to M119's presentation. One identity DEN = sum NUM * m * P^_j over Z, checked by
   two programs (python-flint; standard library with its own parser). `lane/evidence/ray112_D22.txt`.
2. **M119's ten numerators carry a hidden grading** (exact): with weights (5,4,3,3,2) on the jets and 1 on h, g, s
   they are the slice eps = 1 of quasi-homogeneous polynomials with eps of weight 2. The parameter space is the weighted
   projective space P(1,1,1,2); a ray tQ is the "eps-line" (Q, eps = 1/t^2), on which the guards h g s are constant.
   That is why rays are cheap: the family parameter eps never raises the weighted degree of the generators.
3. **The price of a family is paid in jet weight, not in parameter degree.** The brief's form (M119's degree-18
   multiplier sets, cofactors polynomial in t) needs graded degree > 40 even on a ray where nothing is exceptional;
   letting the jet weight grow with the parameter (one Macaulay matrix in w and the parameter together) gives the
   ray at degree 22 = 18 + 4.

(sections below to be completed)
