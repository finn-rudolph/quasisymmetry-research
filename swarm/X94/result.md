# X94 branch certificate soundness

**Proved.** `QS.CertBranchSound.proof` establishes the frozen statement for every characteristic-zero field in every universe. For any accepted certificate, the original equations and nonzero hypotheses imply the original target vanishes. A certificate with no target excludes every such point. The proof is complete, with zero open lemmas. [Lean proof](../../lean/QS/Proofs/CertBranchSound.lean)

## Proof and departures from the review

The proof starts from a hypothetical counterexample. It embeds the original field into its algebraic closure once, before the tree induction. Evaluation commutes with that embedding, so equation values stay zero and nonzero values survive. The checker can then choose a dilation root anywhere in the tree while the induction stays in a single field. [Root construction](../../lean/QS/Lib/CertBranchRoot.lean) · [Tree induction](../../lean/QS/Lib/CertBranchTree.lean)

The invariant records a value for every equation, hypothesis and existing target that holds for **every assignment agreeing on the first `arity` coordinates**. The input code bound gives this property initially. Each active inverse has an index in that prefix and multiplies its hypothesis value to one. New inverse or definition slots can be filled while retaining all old values. This replaces the review's proposed syntactic scope proof for intermediate polynomial lists. [Evaluation lemmas](../../lean/QS/Lib/CertBranchEval.lean) · [State invariant](../../lean/QS/Lib/CertBranchModel.lean) · [Elementary steps and factor coverage](../../lean/QS/Lib/CertBranchSteps.lean)

At a pivot, the degree-cleared polynomial evaluates to the old value times the corresponding power of the slope. This identity holds whenever the pivot relation holds, including when the pivot coordinate is zero. The proof allocates a fresh inverse for each changed hypothesis in the checker's order. At a dilation, a homogeneous polynomial of weight `e` acquires the factor `a ^ e`. The inverse relation is preserved because its two factors have opposite weights. [Substitution identity](../../lean/QS/Lib/CertBranchSubstitution.lean) · [Pivot inverses](../../lean/QS/Lib/CertBranchPivot.lean) · [Dilation](../../lean/QS/Lib/CertBranchDilation.lean)

## Gaps and observations

No gap was found in the frozen checker or statement. No change is proposed. The review's previously reported Python pivot issue is already addressed by the Lean checker's fresh inverse allocation. [X93 review](../X93/REVIEW.md)

The lemma `pivotForm_eval` uses only the pointwise equality `D(x) * x j = b(x)`. Its proof needs neither a nonzero slope nor syntactic independence of the coordinate. The pivot step uses the nonzero slope to preserve nonzero hypotheses and a nonvanishing target. The normalization step also proves its scale exists for negative as well as positive coordinate weights. No further questions were pursued.

## Verification

The full project check passed on Lean commit `32c1a4e`, including the frozen hashes and all 2,256 audited declarations. The checker lists `QS.CertBranchSound.proof` as `frozen proved`. Its axiom dependencies are exactly `propext`, `Quot.sound` and `Classical.choice`. This is internal kernel verification. The proof first built at 15:47, about ten minutes into the lane. The full check finished at 15:51. The runner used cores 0–3 and reported the enclosing 6 GiB sandbox cap for the requested 5 GB run. [Check output and command](check.txt) · [Part timings](NOTES.md)
