# X254 · 23, quartic transport

**Both targeted builds passed. Use `X254pair` at
`6a1dd4d58fa632e89ece109eca5da707ae031137` for integration.** It contains the
production proof, X264's witness and the checked adaptation of
`QuarticExampleLower.lean`. The [patch](QuarticExampleLower.patch) is
already applied. This report supersedes the pending checks in
[result_1.md](result_1.md), [result_2.md](result_2.md) and [joint.md](joint.md).

## Proof status

* **23 is proved conditional on 22 at the tested revisions.**
  [`QS.QuarticRigidity_of`](../../lean-pressure/QS/Proofs/QuarticRigidity.lean)
  and `QS.PressureRows.proof` (19) use only `propext`, `Classical.choice`
  and `Quot.sound`. The proof uses 22 on the original P5 data and 19 to
  transport the four affected P6 equations. It concludes constant curvature,
  torsion and tilt, and the absence of both quartic pairs.
* **No new open lemmas.** At `af7e725`, `QS.QuarticRigidity.proof` and
  `QS.ParticularConics.proof` are the only two production queries using
  `sorryAx`. They reach the same [31 named obligations](baseline.txt#L19).
  The 19 `QS.ParticularAlg` branch lemmas and 12 `QS.PressurePlace.Orbit`
  tests enter through the still-open proof of 22. I compared all ten
  `OPEN` lines with the launch audit byte for byte. The other eight lists
  are empty, including both endpoint checks and the transfer and their uses.
  This count describes the tested dependency tree.
* **The witness for 23 is proved.** At `6a1dd4d`,
  `QS.QuarticRigidity_witness.proof` proves both the P6 helix with nonzero
  torsion and the moving P5 example with both quartic pairs active.
  `QS.QuarticExample.Lower.lower` obtains the six rows before imposing P5.
  Its premise `Given` retains regularity, particularity through degree three
  and the conic. The proof uses the checked terminal rows and basis changes
  directly, avoiding a circular appeal to P5. The tested file's SHA-256 is
  `fc2954968c44006b79c5cc2a4e5bbe6139e5bd8373102345bf4fa1fd237771ac`,
  matching the [application test](example_use.py) that checked the premise
  and all eight public signatures.

No mathematical GAP, changed external hypothesis or proposed change to
a frozen statement. The frozen statement and witness hashes match the
register. The frozen source tree is unchanged from launch.

## Cluster evidence

These are internal Lean 4.36.0 checks. Both jobs ended with exit 0 and
no restart. I matched the delivered logs byte for byte to the records
under `ee3a7b2:rounds/R24/cluster_out/` on the integration branch.

| Job | Revision | Elapsed | Slurm batch MaxRSS | Log |
|---|---|---:|---:|---|
| 33337154 | `af7e725` | 2 h 20 min 11 s | 340018532 K | `X254_prod/prod_33337154.txt`, lines 32–82 |
| 33352580 | `6a1dd4d` | 2 h 00 min 49 s | 28935396 K | `X254_pair/pair_33352580.txt`, lines 15–32 |

**Production.** ORCH ran [cluster.sh](cluster.sh) at
`af7e72589f3ca815367b27ced5075e461bcecf26`. It built the full fifth
degree, half-speed chain, bounded calculation, proof of 23 and four
interface tests. Of 19 distinct [axiom queries](audit.py), 17 use only
the permitted axioms. Seven use only `propext`, including `Full.checks5`,
`Half.y5_check`, `Half.transferRemainder` and `Half.transferC52`.
Both `pu23_check` and `pv32_check` and both applications use the three
permitted axioms. The exact dependency comparison passed. The retained
log gives 46.91 s wall and 13.73 s CPU for the probe. It does not record
the full production build's CPU total.

**Joint proof and witness.** ORCH reused the production cache and built
`QS.Proofs.QuarticExampleLower` in 77.48 s wall, 13.06 s CPU, peak process
RSS 1,356,816 KiB. The proof and witness with five interface and four
control targets took 7,015.53 s wall, 6,955.95 s CPU, peak process RSS
15,260,368 KiB. All ten queries in `6a1dd4d:swarm/X264/audit.lean` passed.
`QuarticExample.rows` and `QuarticExample.inverse` use only `propext`.
The other eight, including `Lower.lower` and the witness root, use just
the three permitted axioms. The audit also checks the projections to 22,
26 and 29. The joint driver is the `X254:6a1dd4d` case in
`17c7be99a:swarm/ORCH/cluster/pressure_targets.sh`.

## Calculation and register handoff

The [calculation index](../../lean-pressure/CALCULATIONS.md) traces the
applications. The production version reduced the `QuarticRigidity*` Lean
sources from 153,680,028 to 95,671,633 bytes. The joint version totals
95,672,269 bytes under the same prefix because it includes the finished
witness proof. Both use the same 30 generated data modules, 95,403,061
bytes. All are reached by 23. The [family inventory](result_2.md#source-sizes)
and [measured trials](result_2.md#cluster-comparisons) give the full cost
comparison.

* The bounded identity also handles zero T. Only Xl is truncated to
  degree three in the bounded Jacobian. Xu and Xv use degree four.
* Both conics use the defining recurrence through degree four. At full
  speed the four fifth-degree columns share one terminal check.
* The direct half-speed C52 trial exhausted 320 GiB. Separate direct U
  and V checks each exceeded three hours. The five retained X225 files
  certify the ordered normal, binormal, wind and two endpoint calculations.
  [The generator](../../lean-pressure/gen/quartic_last.py) preserves both
  endpoint proofs, the original scale and all guards. The conic remainder
  uses one direct check.

The earlier empty-tree replay matched all 30 data files, three generated
applications and the draft rows. The integer replay gave zero residuals
for both endpoints and the conic remainder. The joint revision includes
the corrected section 23 links, the same 30 X254 rows with hashes and
generation command, and X264's separate `QuarticExample.lean` row.
Preserve unrelated rows and sections when integrating. The main JOBS
register stays on the integration branch.

**Cache.** The verified combined archive supersedes the production-only
cache. ORCH recorded tar comparison and the following checksum at
`ee3a7b2:rounds/R24/JOBS.md`, line 830.

```text
out/X254/pair/run-33352580-0/project/lean-pressure/.lake/cached-build.tar
SHA-256 975eac0b3e9d41225be13dd071b081602e590f87b25eaae9ce07284c24d0d523
```

No X254 check remains pending. This final pass reviewed the existing
records without rebuilding, running a package check or comparator, or
changing proof sources. For integration, the orchestrator follows
[AGENTS.md](../../AGENTS.md) and the [restart instructions](../ORCH/WORKING_MEM.md)
at session start and after compaction, including current decisions,
repository rules, the full [Lean guide](../../lean/README.md) and
[pressure guide](../../lean-pressure/README.md).
