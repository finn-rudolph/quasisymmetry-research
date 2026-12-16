# X268 · Two stationary tests in companion 20

Both assigned theorems in [AlgFastBranchPoleTests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean)
are proved at `b46631cfc5fee572dec2da4edad67f7ca1fbb37f`. Names below are
relative to `QS.ParticularAlg.Fast.Branch`. Put $c=1/p$, $δ=cD$ and
$N=C_{43}^{\mathrm{part}}$.

| Theorem | $(X/p,α/p,(T/p)^2)$ in residue | $c^7N$ in residue | $c^7δN$ in residue |
|---|---|---|---|
| `Station.first` | $(0,2/3,-145/117)$ | $b=-4096(1-145/117)/243$ | $7(2/3)b$ |
| `Station.second` | $(1,1,0)$ | $b=-384$ | $7b$ |

No new admissions, mathematical GAPs, frozen edits or proposed changes
to statements. Neither test assumes the residual vanishes or uses the
pole bound. The existing `Leading.zero` applies that bound later.

## Common proof and reuse

1. [Station.equations](../../lean-pressure/QS/Proofs/AlgStationFlow.lean)
   gives the two signed accelerations modulo $(c,Y)$, $Y=k^2/G$.
   The strengthening of `High.reduce` retains the factor $Y$ in both
   low terms. This keeps $ℓ=1/k^2$ arbitrary, which matters at the
   first point since $δℓ$ can be nonzero there.
2. [Station.stable](../../lean-pressure/QS/Proofs/AlgStationJets.lean)
   proves the ideal fixing the ratios and killing $c,Y$ is differential.
   The velocity conditions for $x=X/p$, $a=α/p$ and $z=T/p$ reduce
   to $x^2=ax$, $24a^2-16a-4x(a+1)=0$ and $xz=0$. Both signs of $z$
   are allowed. The prescribed square has a complex square root and
   the small-product lemma picks a sign at the place. No assumption
   on the entire residue field is needed. The reusable `Station.jets`
   gives $i!a^i(1,z)$ for every normalized pair of jets. Differentiation
   takes place before specialization, as in [X153 P](../X153/directions.md).
3. [Station.source and checks](../../lean-pressure/QS/Proofs/AlgStationSeven.lean)
   use X224's `Rows.Bridge.source_germ` for X218's corrected
   $360N$. Check weight, support, even spin count and both rational
   values directly by kernel reduction on `Face.rowN` minus
   `Lift.remainder`. Only slot 4 and the two jet columns occur at
   weight seven. The spin count allows evaluation using $z^2$.
   No new data, generators, cluster checks or dependencies on the
   unmerged X259 and X265 modules were needed.
4. [Station.lower and row_res](../../lean-pressure/QS/Proofs/AlgStationTerms.lean)
   adjoin $k$ to the bounded signed algebra. It already contains $ℓ$,
   so this also provides $k^{-1}$. Every lower term after scaling lies
   in the differential ideal $(c)$. [Station.comparison](../../lean-pressure/QS/Proofs/AlgStation.lean)
   then has a differential residue for $c^7N$. Since $δc=-Lc$ with
   $L$ specializing to $a$, the identity $c^7δN=δ(c^7N)+7Lc^7N$
   gives the derivative without a second polynomial expansion.

## Companion 13

[Fixed.test](../../lean-pressure/QS/Proofs/TransverseAlgStill.lean)
has the same two specialized polynomials. They appear in the argument
of [Equilibrium.fixed_zero](../../lean-pressure/QS/Proofs/TransverseAlgStationaryList.lean).
The block lemmas concern the transverse jet and `Fixed.required`
assumes `z.N = 0`. These results alone do not identify the actual
Laurent residual or its derivative in 20. This lane checks those
directly and shares the calculation between the points.

## Verification

Cached targeted checks on the proof revision above passed with
`SW_MEM_GB=5 LEAN_NUM_THREADS=1`.

```sh
swarm/sw lean-pressure X268 lake build QS.Proofs.AlgFastBranchPoleTests QS.Proofs.AlgFastBranchPrincipal QS.Tests.ParticularInterfaces
swarm/sw lean-pressure X268 lake lean scratch/X268_Axioms.lean
```

The build finished with 7,863 jobs including cache hits. The
[scratch input and axiom output](axioms.txt) include the two formula
comparisons over ℂ for companion 13. Both assigned theorems and all
seven checked helpers depend only on `propext`, `Classical.choice`
and `Quot.sound`.

The other nine admissions in the shared file on this branch remain
`principal_faces`, `Angle.moving`, `Angle.axis`, `Isotropic.tilt`,
`Isolated.exclude`, `LargeTilt.exclude`, `Vertical.line`, `Vertical.axis`
and `Vertical.beta`. The two assigned proofs are independent of them.
ORCH handles the combined audit and integration with the pending lanes.

The sandbox prevented the sync wrapper from writing the Git index.
An elevated sync request failed approval. I committed the named files
with approved Git commands and ran `swarm/sw sync X268` to refresh
the lane timestamp.
