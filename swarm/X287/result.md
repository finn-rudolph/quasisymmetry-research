# X287 · Positive grading at F in companion 13

[Path.fast_grading](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L121) is proved. The input `Center` is used as supplied. No new obligations or mathematical gaps, and no proposed changes to frozen statements. The argument works without `hg` once the orbit bound and center are given. [Grading.visit](../../lean-pressure/QS/Proofs/TransverseGrading.lean) records this stronger implication.

## Where to follow the proof

All module suffixes below follow `QS.Proofs.TransverseGrading`.

* **Rows, Ideal, Tangent.** Expand the corrected Q and C using the existing projective component derivatives. Collect monomials with a pole degree and a vanishing order. After division by the indicated power of p, a degree deficit contributes another factor of 1/p. Q first controls the centered radial derivative, which is needed for C. This verifies the actual two linear parts directly, without a new table or generator.
* **Root, Lift, Point, Chart, Matrix, Curve, Center.** One extra coordinate solves $d u^2=1$ with $d=(K/G)(1+(T/p)^2)(1-X/p)^2$. It gives both the time change and the square root. Lift the curve root by Hensel and choose the sign in the actual germ field by reducing all relations to degree one in the root. This permits a noninjective original specialization. The seven chart classes span the cotangent space and give X223's positive matrix.
* **Parameter, Section, Injection, Dimension.** Normalize $(1-X/p)u$ to value one and multiply by $1/p$ to get $Z$. The curve kills $Z$ and the coefficient of order $n$ in $U=ZT$ survives. Read coefficients on finite jets, then take a minimal prime below the kernel of this completed map. X223's regular parameter lemma keeps $Z$ nonzero. Specializing the image to the curve proves independence of $Z,U$ in that image, so `Two.fiber` gives injectivity. The surface bound adapts X272's `two` in `TransverseCenterChart.lean` at `2d499bb` to the extra algebraic generator.
* **Projection.** Intersect X223's coefficient ring with regular Laurent series. Restore degree $r$ by multiplying its coefficient by the image of $Z^r$, then apply a linear extension of the order-$n$ functional on the curve. The section law selects exactly this weight, so the support witness is the singleton $\{r\}$. The same formula proves the derivative law and kills multiples of $Z$. This avoids a separate dimension calculation for the coefficient field.
* **Fractions, Embedding.** Pair fractions by using common chart numerators and denominators. Injectivity gives uniqueness, and the quotient rule recovers the original time derivative. All seven orbit generators, including `turn`, are covered. Intermediate field induction gives the required real algebra map on the whole orbit field.

## Targeted checks

At `6137aeb6eafa1934c83321b320aa2ac5e2dd2da3`, the cached build of `QS.Proofs.TransverseInvPath` passed. The [Lean commands, queries and output](checks.txt) cover `Path.fast_grading` and ten supporting results. Each has only `propext`, `Classical.choice` and `Quot.sound`. The caller `Path.norm_algebraic` still uses `sorryAx` through inherited obligations including `Path.no_other`, `Path.iso_limit` and `Path.fast_center`. These remain outside the lane. There are no new `sorry` lemmas. The pressure guide reserves the combined audit and comparator for ORCH.

The sandbox mounted the shared Git index read-only. I committed the named files with the approved Git command before running `swarm/sw sync X287`. The sync wrapper's redundant staging step reports the index lock error. The commits are on branch `X287`.
