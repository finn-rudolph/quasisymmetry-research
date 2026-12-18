# X310 · Provisional comparison for 27 and 25

**PAUSED for ORCH verification** of [section and clock](cluster/README.md).
The earlier versions were proved. The three revisions below await targeted
Lake and axiom checks. No new named obligations, mathematical GAPs or
proposed changes to frozen statements. No new data or certificates.

## Statement 27

At `5b52491` the [H1 calculation](../../lean-pressure/QS/Lib/HorizonSectionProjection.lean)
stops at order six. Each elimination uses the previous stage of its own
row and a pivot indexed 0 through 4. Thus rows 5 and 6 for P and Q need
no seventh derivative. [Jet.jets_val](../../lean-pressure/QS/Lib/HorizonSectionIterate.lean)
applies at precision six for every retained row. The seed, moving fields,
three auxiliary rows, five columns and all linear tests are unchanged.
Slot 7 still represents Y.

The [soundness proof](../../lean-pressure/QS/Lib/HorizonSectionSound.lean)
now returns exactly the pair that [Orders.second](../../lean-pressure/QS/Lib/HorizonSectionOrders.lean)
previously extracted by discarding the third equation. Both original
ideal memberships, `h1_section` and the proof of 27 retain their statements.

## Statement 25

* At `b979284`, [mid_false](../../lean-pressure/QS/Lib/ClockUnitPlaceSlow.lean)
  uses just the C identity $24j(m-n)(m+n+1)(m+n+2)=0$.
  The same hypotheses give $j^2=-1$, $m>0$ and $-1<n<m$.
  Every factor is nonzero. The discarded Q equation supplied no premise
  to this contradiction. Fourteen leading checks remain, including both
  Q and C at the boundary. Lift checks and both unit applications remain.
* At `20d4375`, [Seq.pow](../../lean-pressure/QS/Lib/ClockOrdinaryPoleProbe.lean)
  returns its input at exponent one as in `Pair.powP`. The proof at one
  uses the given series directly. Zero still gives the constant one
  and higher exponents use the same convolution. The row inputs, degree
  guards, fractional and integer tests and application statements are unchanged.

## Verification so far

`git diff --check de7af1a..20d4375` passed. The two request lists match
the earlier logs, with six additional clock roots listed in [NOTES](NOTES.md).
The locked one-thread local build of `QS.Lib.HorizonSectionApply` started
rebuilding RowLift dependencies. I stopped it before reaching the edits
(exit 130). Local clock dependencies were absent. No Lean verdict or new
timing is claimed. ORCH owns both cluster runs and the combined audit.

For ORCH at restart or compaction follow [AGENTS.md](../../AGENTS.md) and
[working memory](../ORCH/WORKING_MEM.md), rereading the rules, both full
Lean guides including memory and generated data, and current pressure decisions.
