# X110 · The K5 composition

| Frozen statement | Result at proof commit `63383b6` |
| --- | --- |
| [`QS.TCoreOfParts`](../../lean/QS/Proofs/TCoreOfParts.lean) | Proved from its five hypotheses. The axiom audit reports only `propext`, `Classical.choice` and `Quot.sound`. |
| [`QS.TCore`](../../lean/QS/Proofs/TCore.lean) | Proved except for seven existing named `sorry` declarations in its inputs. The wrapper applies `TCoreOfParts.proof` to the five proof terms in frozen order. |

For a moving prime containing `J k`, constant `t` would contradict `TConstCurv`. With varying `t`, `ThreefoldDimension` bounds the transcendence degree by three. The nine-row ideal lies in the prime and contains a nonzero position polynomial. Degree three would force dominance, making this same polynomial zero. Thus the degree is below three, hence at most two by Mathlib’s `Cardinal.lt_natCast_add_one_iff`. Finally `NoSurface` excludes equality at two. The finite-successor lemma shortens step 6 of [X105’s sketch](../X105/result.md#proof-sketch-against-the-frozen-statements).

Each remaining obligation has a whole-proof stub in its own proof module. Four enter `TCore` directly, and three enter through `TConstCurv.proof`.

| Dependency | Step awaiting its Lean proof |
| --- | --- |
| `ThreefoldDimension` | The full-system dimension bound supplies degree at most three. |
| `ThreefoldDominance` | A threefold satisfying the nine rows with varying `t` dominates the positions. |
| `NineRowsGenericFibre` | The affine position equation and the nine-row ideal containment supply the contradiction to dominance. |
| `NoSurface` | A moving prime satisfying the full system has degree different from two. |
| `TConstCurvOfLeaves` | Compose the two constant-curvature leaves to exclude motion. |
| `ConstCurvAlgebraic` | Bound the degree of a moving constant-curvature prime by one. |
| `ConstCurvNoPole` | Exclude a pole of the mean coordinate on a moving constant-curvature curve. |

The K5 argument uses the dimension bound, the affine position equation and the ideal containment. The field-degree bound and the generic radical membership have no direct role in this composition. All five frozen inputs fit as stated, and the formalization revealed no gap or need for a statement change.

`swarm/sw lean X110 lean/check.sh` passed. It verified all 190 frozen hashes and audited 5,258 declarations. [Checker output excerpt](check.txt)
