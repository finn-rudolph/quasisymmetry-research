# X104 · Soundness of certificate kinds 7 and 8

| Frozen theorem | Result | First successful Lean build (EST) |
|---|---|---|
| [`QS.CertResultantSound`](../../lean/QS/Proofs/CertResultantSound.lean) | Proved | 14:14:28 |
| [`QS.CertCoprimeSound`](../../lean/QS/Proofs/CertCoprimeSound.lean) | Proved | 14:08:22 |
| [`QS.CertMinorSound`](../../lean/QS/Proofs/CertMinorSound.lean) | Proved | 14:30:03 |
| [`QS.CertDetSound`](../../lean/QS/Proofs/CertDetSound.lean) | Proved | 14:18:23 |

All four proofs are complete. The proofs and checker-specific lemmas are in commits `2f15298`, `1378b6b` and `477015b` on branch `X104`.

## Proofs and departures from M177

- **7a · Resultant.** The Euclidean loop preserves the accumulated resultant identity in `ZMod M`, including the swap and zero-head branches. At each grid point the final multiplier is a unit. The Sylvester determinant bound then upgrades the congruence to an integer equality. Each permutation uses exactly one entry from each column, yielding the required degree bound in each variable. Mathlib's finite-grid vanishing theorem proves the identity over the universal integer polynomial ring. Evaluation gives the frozen conclusion for every commutative ring. [Loop](../../lean/QS/Lib/CertElimLoop.lean) · [Integer lift](../../lean/QS/Lib/CertElimPoint.lean) · [Column degree bound](../../lean/QS/Lib/CertElimDegree.lean)
- **7b · Coprimality.** Reading the dense lists by Horner's rule proves both stored factorizations over ℤ. The Euclidean loop transports Bézout witnesses backwards. For the lift to ℚ, the first polynomial keeps its degree modulo p. Extending the second polynomial to its original formal degree multiplies the resultant by a power of the first polynomial's nonzero leading coefficient. The resultant is therefore nonzero modulo p, over ℤ, and over ℚ. This replaces M177's proposed Gauss-lemma argument and covers degree loss of the second polynomial. [Exact products](../../lean/QS/Lib/CertElimProduct.lean) · [Coprimality lift](../../lean/QS/Lib/CertElimGcd.lean)
- **8a · Nonzero minor and rank.** The sparse-row proof identifies the slot of a kept column by counting omitted columns before it. The Barrett proof bounds the multiplied digits below the slot radix and the residuals below `2*p`. Starting with a hypothetical kernel vector, append a zero weight for the salt. Every packed elimination step preserves annihilation of the shortened vector. Once its tail is zero, the nonzero pivot forces its first coordinate to vanish. The checkpoint equalities concatenate these steps, giving a trivial kernel modulo p. The determinant lifts to a nonzero integer and the selected rational submatrix has full rank. This argument uses the kernel directly and avoids tracking row independence. [Sparse packing](../../lean/QS/Lib/CertMinorPack.lean) · [Barrett arithmetic](../../lean/QS/Lib/CertMinorBarrett.lean) · [Kernel-vector invariant](../../lean/QS/Lib/CertMinorRows.lean) · [Checkpoints](../../lean/QS/Lib/CertMinorSegments.lean)
- **8b · Exact determinant.** The pivot step scales every other row and subtracts a multiple of the pivot row. First-column expansion at its original row gives the factor `(-1)^k` with the remaining rows in their stored order. The fraction-free loop accumulates this identity over an arbitrary positive modulus. The final unit and range checks give the exact integer determinant. [Pivot identity](../../lean/QS/Lib/CertDetStep.lean) · [Loop and lift](../../lean/QS/Lib/CertDetLoop.lean)

## Gaps and observations

No soundness gap or change to a frozen statement is proposed. The shared `lift_checked` lemma uses a positive size bound and a final coprime multiplier, so 7a and 8b both permit composite moduli. The dense pivot identity itself holds over every commutative ring. The coprimality proof uses the guard on the first cofactor's leading coefficient and needs no guard at the constant term. [Integer lifting lemma](../../lean/QS/Lib/CertDetBound.lean)

The downstream tie between stored sparse rows and a particular Macaulay matrix remains a separate data-lane task. A downstream use of a common root to conclude resultant zero needs at least one positive formal degree, as M177's review notes. Neither application was pursued here. [M177 review](../M177/REVIEW.md)

## Verification

The full `lean/check.sh` returned exit 0 at 14:34 EST under the 2048 MB scope cap. It verified 189 frozen hashes, reported zero forbidden constructs, built all 377 project files, and audited 4,596 declarations. All four assigned theorems are marked `frozen proved`. Each depends only on `propext`, `Classical.choice` and `Quot.sound`. This is internal kernel verification. Direct Git commits recorded the lane handoff because the sync wrapper encountered a read-only worktree index. [Check command, result and axiom rows](check.txt)
