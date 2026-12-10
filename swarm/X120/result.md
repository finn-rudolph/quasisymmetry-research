# X120 · Soundness of certificate kinds 9 and 13

| Frozen statement | Result |
| --- | --- |
| [QS.CertBranchRankSound](../../lean/QS/Proofs/CertBranchRankSound.lean) | Proved. The ideal of the stored jets has the certified generic rank. Its quotient has the claimed dimension, and that dimension is a lower bound at every characteristic-zero specialization. |
| [QS.CertLowDegreeIrredSound](../../lean/QS/Proofs/CertLowDegreeIrredSound.lean) | Proved. Every accepted quadratic or cubic is irreducible in ℚ[X], including when its integer numerator has nontrivial content. |

## Branch rank

The three base-256 digits give a bijection from the checked columns to exponent triples of total degree at most e. Counting the triples gives binomial(e+3, 3). Restricting polynomial coefficients to those triples has kernel (a,s,h)^(e+1), and a sum of the corresponding monomials realizes any coefficient vector. This gives a linear equivalence between the actual quotient ring and its checked coordinates. [Column codes](../../lean/QS/Lib/CertBranchRankCodes.lean) · [Quotient coordinates](../../lean/QS/Lib/CertBranchRankCoordinates.lean)

In those coordinates, multiplying a generator numerator by a basis monomial gives exactly the sparse row computed by the checker. The degree test discards every shift in the modulus. A retained shift is uniquely determined by adding the two codes. Each denominator is a unit in characteristic zero, so the numerator classes generate the input ideal. Since the monomials span every possible multiplier, the row rank equals the dimension of this ideal. [Shifted coefficients](../../lean/QS/Lib/CertBranchRankRows.lean) · [Ideal and row span](../../lean/QS/Lib/CertBranchRankIdeal.lean)

The checked sum for each free column expresses a scalar multiple of that column in the pivot span. The scalar is a nonempty canonical parameter polynomial and is nonzero in the fraction field. This gives the generic upper bound. For the lower bound, the determinant-loop invariant and its nonzero output certify a full-rank square submatrix at the supplied point modulo the prime. [Input interpretation](../../lean/QS/Lib/CertBranchRankInput.lean) · [Column relations](../../lean/QS/Lib/CertBranchRankUpper.lean) · [Selected minor](../../lean/QS/Lib/CertBranchRankLower.lean)

Both rank comparisons use one matrix over ℤ[parameters]. For a specialized matrix of rank d, choose d spanning columns and then d spanning rows of the column restriction. Their square minor has nonzero determinant. Its determinant over the coefficient ring is therefore nonzero and survives under the injective map to the generic field. This proves the rank inequality at every specialization, including those killing relation diagonals. Applying quotient rank-nullity gives the two dimension conclusions. This is the larger-minor argument in X114, applied to a maximal nonzero specialized minor. [General specialization lemma](../../lean/QS/Lib/CertBranchRankMinor.lean)

## Irreducibility

The last canonical term gives the exact degree and leading coefficient of the integer numerator. The checked residue evaluations cover the whole prime field. The leading coefficient survives, so the reduced polynomial still has degree two or three, and absence of roots implies irreducibility there. [One-letter decoding](../../lean/QS/Lib/CertLowDegreePolynomial.lean)

The content also survives modulo the prime because it divides the leading coefficient. A factorization of the primitive part reduces without degree loss in either factor. A factor becoming a unit therefore has degree zero, and primitivity makes it an integer polynomial unit. Gauss's lemma then gives irreducibility of the primitive part over ℚ. Both the content and the denominator act by rational units. This route tests roots only in the residue field. [Lifting lemma](../../lean/QS/Lib/CertLowDegreeLift.lean)

## Reuse and scope

The rank-specialization lemma applies to any finite matrix over a commutative ring with an injective map to a field. The rank proof also shows that the characteristic-zero assumption in the ideal-to-row comparison serves to make each generator denominator nonzero. Pivot-list and weight-list uniqueness are present in the frozen head check, but the proof only needs coverage and membership in the pivot span. Two existing library helpers for sorted lists and the determinant loop were made public for reuse.

No mathematical GAP or frozen-statement change is proposed. The downstream identification of the stored jets with the original chart rows, including dilation, position-unit rescaling and η elimination, is a separate question left to its lane.

## Verification

The full `swarm/sw lean X120 lean/check.sh` passed on Lean source commit `68583ea` in the 3 GB scope. It verified 200 frozen hashes, built all 599 project files, and audited 9,545 declarations. Both assigned proofs depend only on `propext`, `Classical.choice` and `Quot.sound`. This is internal kernel verification. Direct Git commits recorded the handoff on branch X120 because the sync wrapper encountered a read-only worktree index. [Check and axiom rows](check.txt)
