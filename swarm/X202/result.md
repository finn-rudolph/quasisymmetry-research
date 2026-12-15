# X202 · Physical curl rows of the rank-one disk

**Proved** [`QS.RankDisk.rows`](../../lean-pressure/QS/Lib/RankDiskPhysical.lean#L155)
in `3255165e0c3db9e1632a1e036df1eb0d1f26f996`. All nine rows vanish
at every longitude for both gauges. No GAP found and no frozen change proposed.

## Proof and degree check

[M253's `rows_of_links`](../../lean-pressure/QS/Lib/RankDiskReconstructLinks.lean#L187)
has the exact conclusion using just the strength disk and the diagonal gauge.
[X195's velocity proof](../../lean-pressure/QS/Lib/RankDiskReconstructVelocity.lean#L62)
closes its last premise. This let me reuse the induction directly without a
new module. The branch argument remains in `rows` as `_hbranch`.

At fixed longitude the [pairings](../../lean-pressure/QS/Lib/RankDiskReconstructPairing.lean#L155)
give $E_1\,dx+E_2\,dz=(\rho/F)\,d_\perp\widetilde H$ with $y=z-sx$.
The factor $1/F$ accounts for the velocity $B/F$, as in
[M225 review §4](../M225/REVIEW.md#L156). The power-one bound at every
derivative order and criticality suffice for zero jets of $\rho$.
Transport and zero mean are unnecessary for that step.

The actual displacement and potential use degree five before transverse
differentiation. Velocity, $q$ and $1/F$ use degree four, and $\Lambda$
uses degree three because it multiplies $z$ or $x$. Thus both pairing
residuals vanish through degree four. For $m=2,3,4$, `jet_curl` gives
zero degree $m-1$ of $\partial_xE_2-\partial_zE_1$ on the actual jets.
The [curl step](../../lean-pressure/QS/Lib/RankDiskReconstructStep.lean#L375)
transfers that equality to the cumulative shape through degree $m$.
The degree-$(m+1)$ tangent correction contributes a gradient, whose
mixed derivatives cancel. Taking $[x^{m-1-i}z^i]$ for $0\le i<m$
gives exactly [the frozen rows](../../lean-pressure/QS/Defs/RankOneRows.lean#L89)
after adding the free term.

In V, $b=1$ and column one on the trial shape gives
$f_m=R^0_{m1}/(m(m-1)K)$. In L, $b=0$ and the recurrence retains the
actual $f_m$. Column zero then gives $Df_m=-R^0_{m0}/(mK)$.
The selection uses the actual curl during the induction, so it does
not assume the vanishing rows of the final shape. Both denominators
are nonzero since $m\ge2$ and $K=k^2>0$.

## Verification and dependencies of 12

I type-checked the expanded raw curl coefficient, all nine indices,
the V selection and L derivative formulas in Lean. `#print axioms` for
`rows`, `reconstructed`, `reconstruction`, `hasRows_of_isStrengthDisk`
and `freeIdentitiesOn` gave only `propext`, `Classical.choice` and
`Quot.sound`.

`SW_MEM_GB=4 swarm/sw lean-pressure X202 check.sh` passed with exit 0.
All 136 frozen hashes matched, the forbidden check had zero hits, the
build included tests and the audit covered 17,653 declarations. No
comparator was run.

[`QS.RankOneDisk.proof`](../../lean-pressure/QS/Proofs/RankOneDisk.lean)
is **proved except for** [`QS.RankDisk.exists_gauged_disk`](../../lean-pressure/QS/Lib/RankDiskPhysical.lean#L43).
The audit lists exactly this one named dependency. It must construct
units and a covering strength disk from the angular filling, core data
and rank-one signature, with zero mixed quadratic jet and either `InV`
or `InL`. This supplies `hcov.disk`, `hdiag` and `hbranch` to
`hasRows_of_isStrengthDisk`. The construction is assigned separately,
as is the still-open witness. Neither was edited.

The older comments on `reconstructed` and in `RankDiskReconstructLinks`
still describe open links. Their proofs now have only the standard
axioms. I limited changes to the row lemma and its documentation.
