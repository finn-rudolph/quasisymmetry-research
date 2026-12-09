# X92 careful re-check: `lean/statements/N.md` after the cuts (c820820)

Referee: careful statement referee (Claude Opus 5.5). Wed 9 Dec 2026, 09:48-09:50 EST (`date`). One pass over
`git diff afad07a c820820 -- lean/statements/N.md`; no Lean file changed (`git diff afad07a c820820 -- lean/QS`
is empty), the working tree's `N.md` equals c820820's.

## Verdict

**`N.md`: agrees with the source and the Lean after the cuts. No edit required.**

## The cuts, one by one

| Cut | Carried meaning? |
|---|---|
| Euclidean space, cross product, divergence, curl (now: fields on open sets of ℝ³, D the derivative) | No. ℝ³ with "·" and "×" reads as the standard dot and cross product. The conventions left open do not matter for (N): the orientation of × flips the sign of β_p, and ellipticity allows either sign; curl B = 0 and div = 0 do not depend on a sign convention. The bracket's sign is kept (and [u, B] = 0 does not depend on it either). |
| "Periodicity identifies the tangents at repeated parameter values. No choice of speed or orientation is required." | No. Remarks: the tangent line and normal plane at p of an embedded curve depend on p only. |
| Fields represented by functions on the ambient space; only values and derivatives in U enter | No. A remark on the formalization; the text defines the fields on U. |
| "One sign must work for the entire punctured plane." | No. The remaining sentence ("β_p(v,v) > 0 for every nonzero v ∈ Π_p, or β_p(v,v) < 0 for every such v") already fixes the sign before the quantifier, as `EllipticAt` does. |
| "The definition needs just the first derivative at the specified point." | No. A remark. |

What remains (curve, U, pair at k ≥ 1 with B C^k and u C¹, the five equations on U and the three conditions on Γ,
β_p, ellipticity at one point, (N) at k = ∞, the witnesses) is unchanged and matches `QS.N`, `Defs/Pairs.lean` and M156
§0, Corollary 2 as in `REVIEW.md`.
