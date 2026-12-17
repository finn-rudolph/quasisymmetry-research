# X276 · Signed N on the section

Both requested comparisons are proved. No GAP, open lemma, change to a
frozen statement or new generated data. The targeted checks below are
internal. The full companion proofs are separate.

## Consumers

Import [QS.Proofs.AlgStarN](../../lean-pressure/QS/Proofs/AlgStarN.lean).
The namespace is `QS.ParticularAlg.Fast.Branch.Signed`.

| Application | Theorem and use |
|---|---|
| 20, including secondary sites | `Path.n_normalization` gives the scalar exactly. `Path.n_reduced` has the signature of X271's `n_reduced_pending`. Use `p.n_reduced p.section_flow` in the application and remove that placeholder. |
| 13 | `StarSeries.n_exact` works with no frequency relation. `StarSeries.residual_identity` also accepts X272's extra argument. The body of its local `Signed.residual_identity` may be `StarSeries.residual_identity i v j hj hn hd hh hf`. Its `source` is definitionally `StarSeries.nSource`. |

For both sites the multiplier is the constant series with value
$3/4 = 360/480$ in the coefficient field. Only the six flow equations,
the sign and the definitions of $d,h$ are needed. Neither $v_2v_3=1$
nor $v_{19}=0$ is needed for this comparison. The signed slots already
put zero in slot 19 on the Cartesian band. On the other band slot 19
carries the sign. In 20 the lifted profile equals the pilot constants
through slot 38, including every slot of $d,h$.

This series identity uses no condition on the centre
and no division by $1\pm t$. In 20 it feeds the **differentiated**
equation of X158 §3. It never sets coefficient ten of N to zero.
The preceding lift and the subsequent logarithmic equation are separate.
In 13 the stronger zero equation may be used directly, once the corrected
weight-seven comparison is supplied.

## Lean route

1. [AlgStarNJets](../../lean-pressure/QS/Proofs/AlgStarNJets.lean)
   solves the six-component field for $192E$, where $192=8\cdot24$ clears
   the two pivots. The checked derivative `Packed.diff` and the shift
   $192(a\mp b+iL)$ generate $192^i$ times each signed jet.
2. [AlgStarNBand](../../lean-pressure/QS/Proofs/AlgStarNBand.lean)
   restricts X265's two sums to weight seven and zero inverse-curvature
   exponent. The ordinary terms use a positive power of $k^2$.
   The paired terms already have one jet of each sign. This avoids
   X153's intermediate division by a power of the sign factor.
3. [AlgStarNIdentity](../../lean-pressure/QS/Proofs/AlgStarNIdentity.lean)
   checks the full polynomial comparison at once with `decide +kernel`,
   from the two input bands and X271's `nForm`. A variable $w=1/192$
   restores each jet and $96w$ supplies the half. Clear $192^7$ and
   use $j^2=-1$, the solution for slot 37 in terms of $d$, and the
   formula for $16h$. The checked identity gives
   $4\cdot192^7\,\mathrm{nSource}=3\cdot192^7\,\mathrm{residual}$.
   The shared theorem cancels only a nonzero constant.

## Targeted checks

At `6bc74f8` both commands passed. The [transcript](axioms.txt)
includes the scratch source and both consumer signatures. The kernel
comparison, the jet and weight lemmas, the shared identity and the path
applications depend only on `propext`, `Classical.choice` and `Quot.sound`.
There are no inherited or new admissions in these targets.

```sh
SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X276 lake build QS.Proofs.AlgStarN
SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X276 lake lean scratch/X276.lean
```

Per the pressure guide the combined audit belongs to ORCH. X271's and
X272's files are untouched. The sandbox exposes the worktree Git index
read-only to `swarm/sw sync X276`. I used the approved Git commands for
the commits and ran the sync to record the lane update.
