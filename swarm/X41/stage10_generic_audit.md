Last updated 2026-11-22 23:13 by X41 (Codex), independent assistant

# Independent audit of generic stage10 completeness

The argument in `stage10_generic_completeness.md` is sound, and its exact source, finite-cover, whole closed-fibre arithmetic, and direct canonical F/G identification have passed independently written Singular replays. Together with the previously established generic dimension nine, this establishes generic point and scheme completeness over Q(r,z). It does not classify exceptional parameter specializations.

## Original source and exhaustive case split

`check_stage10_sources.py` checks every one of the17 direct stage10 rows back to its weighted affine10 source and invertible low-normal offset shift. It checks exact equality to the filtered source, all20 recorded polynomial row operations, the six necessary linear rows, the selected determinant `(27/5)r^2(r+8)^2*T*E`, and all20 identities expressing maximal minors as multiples of E. The original rows0,1,9 are substituted directly along the actual cross-product direction; both JR/JS compatibility identities and all scalar parameter-unit factors are checked. Every divided factor is an original parameter guard, and every coefficient and removed unit is integral and invertible as required at (65521,6,1).

The filtered source carries one extra stage11 duplicate label on the polynomial already labeled stage9 T[2,3,0] and stage10 D[1,5,0]. The checker verifies the polynomial against the direct stage10-only export; this label does not import a stage11 constraint.

Result: PASS,2.51 seconds,68MB. Evidence: `runs/check_stage10_sources.json` and its named bounded input/output artifacts. Fault injection is rejected.

## Finite background models and complete residue algebras

`check_stage10_models.py` independently reconstructs all source Sylvester degree matrices and their assignment bounds; computes every retained specialized resultant in Singular; and checks the generic weighted top forms and their common B-linear factor. The latter lowers the E/S bound from44 to43, and the exact closed resultant attains43. The E/J bound24 is likewise attained. The true E B-degree4 leading coefficient is parameter-only and a unit at the local base. Both T branches have preserved B-cover degrees3 and6 and checked whole-fibre Bezout identities.

The checker recomputes the complete necessary A projections, including the ERS radical support, then independently runs coefficient Euclidean arithmetic over each entire residue algebra. It verifies all retained coefficient Bezout identities, the B graphs, every entry of the actual six-row matrix, all20 maximal minors, and the unit selected2x2 pivot. The actual cofactor-normalized kernel annihilates every row. All17 original scalar substitutions are checked, using their original offset degrees before specialization to test infinity. Both E cases have affine scalar gcd1 and unit original-leading-coefficient ideal. No rational-root selection or irreducibility assumption is used.

The candidate model is independently checked from all five original nonzero constant rows. The generic rows4,14 resultant has A-degree9 with local-unit leading coefficient; row4 has B-degree2 with local-unit leading coefficient. Its entire closed fibre is squarefree degree9 with a linear B graph. Every constant row vanishes, and T and E have checked inverses on the whole fibre.

Result: PASS,0.50 seconds,36MB. Evidence: `runs/check_stage10_models.json` and its named artifacts. The fresh Singular Euclidean implementation does not call the producer's `FiniteResidue` code. Fault injection is rejected.

The final direct source link is also independently checked by `check_stage10_zero_offset.py`: canonical F/G are reweighted monomial by monomial; original constant row4 equals `r^2(r+8)^3*F_scaled/38400`, and row14 equals `-r(r+8)^4*G_scaled/4454400`. Every other nonzero original constant row is an explicit polynomial multiple of F_scaled. Thus the zero-offset source ideal equals the canonical F/G ideal using only original parameter units. Evidence: `runs/check_stage10_zero_offset.json`; fresh Singular PASS with fault rejection.

## Mathematical implications and limits

The local base O=Z[r,z]_(65521,r-6,z-1) need not be a DVR. The proved monic covers make each background algebra finite over O. A pivot nonzero on its entire reduced closed support is a unit in the finite algebra, including nilpotents. Since all maximal minors vanish exactly on E, the selected kernel line is defined over that finite background model. Homogenizing each scalar equation to its original degree gives a proper scheme over O. Empty geometric closed fibre excludes a geometric generic point by closedness of the proper image.

The four exhaustive cases therefore exclude every nonzero-offset generic point. In the full finitely generated generic incidence algebra, T*E then avoids every maximal ideal because it is a unit on the candidate algebra. Thus it is a unit in the full algebra, and the adjugate of the selected three linear equations forces the offsets to vanish scheme-theoretically.

For the candidate algebra, closed length9 and known generic dimension9 yield a surjection O^9 onto the finite algebra. Its kernel is a rank-zero submodule of a free module over a domain, so it is zero. Freeness is established before the trace discriminant is used to deduce generic etaleness. This avoids the invalid inference that a finite algebra with reduced closed fibre must already be generically reduced without a rank argument.

The moving-family assistant separately read Sections2–5 and found no logical gap under these arithmetic hypotheses. These are internal independent checks, not an external referee grade. The remaining specialization problem is explicitly separate from generic completeness.
