# X256 · Polar equations for the transverse kernel

**Proved** `QS.RankTransverse.V.Path.polar_rows`, both conjuncts, at
`a568dbb86ed3f516f1495b79076305aa3f56d2e0`.
No new open lemmas, finite calculations or mathematical GAPs. No proposed
changes to the frozen statements. This closes the first obligation in
[X226’s review](../X226/REVIEW.md#six-open-lemmas) of companion 13.

## Argument

The [path proof](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L61)
uses only `h.toCorrect`. The two estimates hold over any field in the
scope of `Projective.Term`. They need the derivation, flow identities,
nonvanishing of G and the corrected Q, C, M equations. They use neither
motion of K nor a chosen place, and they make no use of N or the end tests.

* [Jets](../../lean-pressure/QS/Proofs/TransversePolarJets.lean) gives
  the component jets from the exact polar rates. In the notation of
  [X226](../X226/ROUTE.md#the-compact-chart-and-the-polar-row-calculation),
  `radialError`, `angularError`, `accelerationError` are $2L,2E,2H$.
  The Q estimate bounds $Dα$ at weight two.
* [Radial](../../lean-pressure/QS/Proofs/TransversePolarRadial.lean)
  differentiates the explicit identity
  $2L=\mathrm{radialFirst}-G^{-1}\mathrm{radialSecond}$ from Q.
  Since $D(G^{-1})=-2αG^{-1}$, the two new numerators have weights at
  most two and three. The chain rule adds
  $(2rT-r^2)(p+α)+L(X+4p-8α)$ to $2DL$ to give $2H$.
  This proves `accelerationLow` independently of C and M. In particular
  `Lower.diff`, which would require the desired quartic, is unnecessary.
* [C](../../lean-pressure/QS/Proofs/TransversePolarC.lean) and
  [M](../../lean-pressure/QS/Proofs/TransversePolarM.lean) use the
  same lemma `Lower.of_row`. For a zero row $R$, it suffices to show
  $R-G(f-g)$ has weight at most $n+1$ and $g$ is in `Lower n`.
  Division by G then puts $f$ in `Lower n`. The choices $(R,f,n)$ are
  $(-2C,2E,2)$ and $(2M,r\,\mathrm{quartic},3)$. Finally $Kr=1$.
  This handles cancellation in $p^2+T^2$ without comparing its order
  to the orders of either summand.

The shortcut over the source calculation is to subtract **both** high
weights at once. Collecting $Dα$ in terms of $2L$ even in the lower of
those weights gives the short multipliers in the files. `ring_nf`
normalizes the differences directly against `Jet.C` and `Jet.M`.
The proofs infer the weight of each surviving monomial from its factors.
There is no weight rule for $D^2α$ or $Ds$, so those terms must cancel.
There are no generated tables or external certificates.

## Targeted checks

The cached Lake build passed for all four new modules, TransverseInvPath,
TransverseInvTests, TransverseKernelRigidity and the RankOneInterfaces,
RankSliceInterfaces and OneCircleWitness tests. [Checks](checks.txt)
contains the commands, selected build output and all 18 `#print axioms`
results. The new proof, its helpers, `Path.compact` and `Path.unit_test`
use only `propext`, `Classical.choice` and `Quot.sound`.

The full statement still depends on `sorryAx`. The ten inherited open
lemmas in this build are as follows.

* `Fast.Projective.curves` in TransverseAlgFamilies, used for `Path.projective`.
* `Path.no_other`, `Path.iso_limit`, `Path.fast_center`, `Path.fast_grading`
  in TransverseInvPath, needed downstream for algebraicity.
* `Path.zero_bounds`, `Path.bounded_decay`, `Path.fast_test`,
  `Path.linear_test`, `Path.lift_test` in TransverseInvTests, needed
  for the remaining pole and lift arguments.

I left these obligations, frozen files, witnesses, generators and the
vacuum package unchanged. The pressure guide reserves the combined audit
and comparator for ORCH. The sandbox mounted the worktree index read-only
for `swarm/sw sync X256` and its escalation request failed. I used the
approved Git commands to commit the named files directly and ran the sync
command with the files already committed.
