# X109 · Place lemma and witnesses

**GAP closed in Lean.** In M152 §1, differentiating $w^e=zε$ gives a term $Dε/ε$. The displayed identity gives the desired bound on $Dw/w$ only after one controls this term for the upstairs unit $ε$. The frozen ramification statement holds. Its proof now uses the residue extension and a downstairs uniformizer.

Suppose the exact upstairs shift is $t<es$, where $s$ is a downstairs lower shift bound. The upstairs residue derivation kills residues of downstairs units. Every upstairs residue is algebraic over the downstairs residue field, as one sees by dividing a polynomial relation by a coefficient of least valuation and reducing. Characteristic zero then forces the residue derivation to vanish everywhere. Exactness implies transversality at $t$. A downstairs uniformizer has upstairs order $e$, so its derivative would have order $e+t$, strictly below its known lower bound $e(1+s)$. For exactness in the other direction, a downstairs element attaining the exact shift still attains the scaled shift upstairs. [Ramification proof](../../lean/QS/Lib/RamifiedDerivation.lean) · [Residue extension](../../lean/QS/Lib/ValuedFieldExtension.lean)

## Frozen statements

| Statement | Result | Proof or witness |
| --- | --- | --- |
| `QS.PlaceInduced` | Proved | Descend the derivation to the stable quotient. Base change of Kähler differentials gives its unique extension through localization and the finite separable field extension. |
| `QS.PlaceGraded` | Proved | Scale the derivation on the valuation ring and pass to residues. The coefficient formula holds at every integer lower bound on the valuation. |
| `QS.PlaceShift` | Proved | Lift a residual transcendence basis to a trivially valued field $K$. A uniformizer $z$ gives a finite separable extension over $K(z)$. Normalize $K[z]$ and localize at the nonzero center to prove the valuation ring is essentially of finite type. Finite generation of its differentials supplies the lower shift bound. |
| `QS.PlaceRamified` | Proved | The residue argument above gives all four conclusions for every positive ramification index. |
| `QS.PlaceStatic` | Proved | Normalize each monomial by the uniformizer. Terms below the specified weight have zero residue, including for signed weights. |
| `QS.PlaceLeading` | Proved | Compare coefficients at the two candidate orders and track the top weighted component through every polynomial derivation iterate. |
| `QS.PlaceCurve` | Proved | The residue field is ℂ, so the exact shift is transversal. The normalized derivation $d=D/(Dp)$ preserves the valuation ring and satisfies $dp=1$. Its Taylor series, reduced coefficientwise, embeds the ring into $ℂ[[X]]$ and sends $p$ to $X$. Factoring field elements as $p^n u$ proves preservation of orders and the derivative identity. Finite Laurent truncations prove density. |
| `QS.PlaceRegular` | Proved | Regularity gives shift at least zero. Apply this bound to powers of the parameter and commute derivation with evaluation of jet polynomials. |
| `QS.PlaceTaylor` | Proved | Construct the factorial-normalized Taylor homomorphism on the valuation ring. Multiplicativity follows by induction on coefficients of its formal derivative. |
| `QS.PlaceTwisted` | Proved | The two jet identities follow by induction. Subtraction of the two frozen component tables verifies the identity for η. |
| `QS.PlaceLemma_witness` | Proved | Use the moving constants certified by `TStar4RowsOnly` and the coordinate divisor $t=0$ of the function field. Its normalized valuation takes $t$ to 1. |
| `QS.PlaceLemma_witness_regular` | Proved | Take all fourteen constants zero and the divisor $a=0$. Here $Da=-a^2$, and $Dt$ has valuation zero. The parameter is $a$, and $t$ witnesses tangency. |
| `QS.PlaceLemma_witness_transversal` | Proved | Take $δ=h_F=1$, the other twelve constants zero, and $a=0$. The residue of $Da$ is $1-2tc$, which is nonzero by coordinate independence. The place is transversal of order zero. |
| `QS.PlaceCurve_witness` | Proved | Take the kernel of the scaling orbit $(t,c,d,a,u,v,η)=(-1/(4λ^2),-λ/2,-λ/2,0,λ,λ,0)$ at all constants zero. Lean checks the weights and rational values of every component against the frozen tables. The parameter $u=λ$ has derivative $λ^2$, giving a moving stable prime and a normalized place. |

## Reuse and possible strengthenings

- `IsGraded.coeff_of_le` applies when the coefficient at the prescribed order vanishes as well as when it is leading. [Graded derivations](../../lean/QS/Lib/GradedDerivation.lean)
- `IsPlace.essFiniteType_constants` and `exists_hasShift_of_essFiniteType` separate the geometry of the divisorial valuation ring from the derivation bound. [Valuation rings](../../lean/QS/Lib/DivisorialCoefficientField.lean) · [Shift bounds](../../lean/QS/Lib/PlaceShiftBounds.lean)
- In `PlaceRegular`, the hypothesis $ντ≤ν(Dτ)$ follows from regularity for every $τ$. It could be deleted. In `PlaceTaylor`, preservation of the valuation ring alone suffices. The proof of `PlaceCurve` uses precisely that stronger Taylor lemma. [Integral Taylor expansion](../../lean/QS/Lib/IntegralDerivationTaylor.lean)
- `rational_coordinate_place` applies to any finite independent family generating a complex function field. It gives the coordinate valuation, its coefficient field, and representatives for every residue. [Coordinate places](../../lean/QS/Lib/RationalCoordinatePlace.lean)

The existing frozen statements suffice as written. An explicit formula for the change of the graded multiplier under a chosen ramified uniformizer, mentioned in M152 §1, lies beyond the frozen conclusions and was left for future work.

## Verification

`swarm/sw lean X109 lean/check.sh` returned `PASS`. It checked 5,035 declarations, reported zero forbidden-construct hits, and listed every one of the fourteen assigned frozen proofs as `proved`. Each proof is independent of `sorryAx`. The full check ran within X109’s 3 GB share.
