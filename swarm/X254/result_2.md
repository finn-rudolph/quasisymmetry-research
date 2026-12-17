# X254 · 23, quartic transport

**PAUSED for ORCH job 33337154.** The candidate for integration is
`af7e72589f3ca815367b27ced5075e461bcecf26`. ORCH submitted it at
18:58 EST and is monitoring. No local run remains active. Keep the verified version at
`5483043` ([job 33144386](../../rounds/R24/cluster_out/ORCH_targetsX225/targetsX225_33144386.txt))
until the new run succeeds. The launch tree `8b508b7` has the same quartic
sources. The earlier unverified consolidation is still reproducible at
`ea768c8`. [The first report](result_1.md) describes that intermediate version.

## Statement and dependency boundary

**23 is proved conditional on 22 in the verified version.** The proof of
[`QuarticRigidity_of`](../../lean-pressure/QS/Proofs/QuarticRigidity.lean)
uses 22 on the original P5 data and the increments of 19 on the original
four affected equations. No new admissions, mathematical GAPs, proposed
changes to the frozen statements, or changes in external hypotheses. The
new implementation still needs its complete kernel check. The statement
and witness SHA-256 values match the frozen rows. The launch witness
obligation is outside this proof. X264 has since proved the witness on
the integration tree.

[The launch audit](baseline.txt) gives the exact 31 named open lemmas in
22 and 23. Nineteen are the unresolved ParticularAlg branches and twelve
are PressurePlace orbit tests reached through 22. These are inherited at
this pin. The implication itself, 19, both endpoint checks and their uses,
and the transfer check and use are clean. The production script compares
the same ten sorted lists, including both proof roots, with the launch
audit. Counts on a newer integration tree may differ as other lanes close
the inherited lemmas.

## Choice of calculations

* **Constant curvature.** The cubic rows now use the defining shape. The
  bounded quartic uses [`clipped4_ok`](../../lean-pressure/QS/Proofs/QuarticRigidityDeepInput.lean)
  because the Jacobian needs the degree-four shape for Xu and Xv but
  only its degree-three truncation for Xl. Differentiating a further
  term in Xl calls for a jet outside the supported input. Keep derivatives
  seven and eight in the final wind. The two rows and their weighted
  combination supply the pole argument. [`exclude_zero_T`](../../lean-pressure/QS/Proofs/QuarticRigidityLine.lean)
  also uses that combination. Every derivative of T vanishes on the
  open interval, and the degree bound rules out cancellation of
  −414720 n x¹⁰ at infinitely many x. This removes the whole second
  computation for T identically zero, even though its direct trial passed.
* **Both conics.** [`step_ok`](../../lean-pressure/QS/Proofs/QuarticRigidityRecurrence.lean)
  advances the shape using the free coefficient with denominator aω.
  The kernel checks all required columns of one terminal together in
  each degree through four. At full speed, [`checks5`](../../lean-pressure/QS/Data/QuarticRigidityFullFifth.lean#L9579)
  does the same for Q5 and C52, C53, C54 after the free displacement.
  Passing from the curl to a terminal coefficient multiplies the scale
  by the degree plus one. The final jet rows and basis quotients connect
  the terminal to the actual raw formulas used by the pivots, transport
  tests and exclusion certificates. Those distinct inputs remain.
  Earlier shape, correction, component and wind expansions disappear.
* **Half speed.** Computing C52 directly hit the cluster allocation, and
  computing either original endpoint directly exceeded three hours.
  Keep [the X225 reduction](../../lean-pressure/gen/quartic_half_split.py).
  The new check of the shape through the fifth Euler correction provides
  the exact ordered input, with T at scale 46080. Its table, the arclength
  derivative and wind feed the ordered products. These use exact list
  comparisons so an equivalent rational encoding is insufficient here.
  The five checkpoint files supply the normal correction, binormal
  correction, wind and each of the two pressure entries. Their complete
  bodies match X225 in dependency order, and all five files match
  `ea768c8` byte for byte. They account for 79,043,529 bytes.
  The two endpoint comparisons still use `rawBf5`, `fifth 2` and target
  scale 2764800. [The generator](../../lean-pressure/gen/quartic_last.py)
  emits both `Eq.trans` proofs and the single direct conic remainder
  calculation, with the encoding test and both carry guards intact.
  The handwritten endpoint applications are outside the generator's
  output set. No projection from X250 is used.

## Source sizes

Run `swarm/sw run X254 swarm/X254/bytes.py 4bcb1c6 8b508b7 ea768c8 af7e725`.
These are uncompressed bytes of all pressure Lean modules named
`QuarticRigidity*`, including supporting proofs, applications and frozen
files. The data portion of the candidate is 95,403,061 bytes in 30 modules.
All 30 are reached from 23. The former 4 GB partitions, numbered files
and file-size guards are gone. The existing polynomial literal encoding
is retained.

| Family | X209 | Launch with X225 | First consolidation | Production candidate |
|---|---:|---:|---:|---:|
| Fixed jets, flow and elimination | 643,900 | 643,900 | 643,077 | 548,361 |
| T identically zero | 3,049,903 | 3,049,903 | 3,552 | 3,552 |
| Bounded T | 16,093,109 | 16,093,109 | 9,679,489 | 777,829 |
| Full through degree four | 2,998,013 | 2,998,013 | 2,992,216 | 273,399 |
| Full fifth degree | 31,194,476 | 31,194,476 | 15,775,729 | 1,730,672 |
| Full raw and exclusion | 1,408,309 | 1,408,309 | 1,408,308 | 1,408,308 |
| Half through degree four | 6,389,041 | 6,389,041 | 5,210,119 | 474,110 |
| Half fifth degree | 11,863,940 | 11,864,200 | 10,299,921 | 10,463,185 |
| Half raw and exclusion | 742,519 | 742,519 | 742,518 | 742,518 |
| Half endpoint checkpoints and proofs | 0 | 79,089,514 | 79,065,714 | 79,065,714 |
| Other quartic sources | 207,044 | 207,044 | 197,219 | 183,985 |
| **Total** | **74,590,254** | **153,680,028** | **126,017,862** | **95,671,633** |

The saving from launch is 58,008,395 bytes. The half fifth-degree group
grew slightly from the first consolidation because the new single shape
table replaces formulas referring to lower tables, which are now gone.

## Cluster comparisons

The logs below are in `9e8329a:rounds/R24/cluster_out/` on the integration
branch. Process times exclude separately timed prerequisites. The cubic
and four jobs use `6e5a610`, full and half use `96d32c2`. CPU is user plus
system. A timeout or allocation failure gives no Lean verdict.

| Job and trial | Wall s | CPU s | Peak process KiB | Outcome |
|---|---:|---:|---:|---|
| X254_cubic/cubic_33300497, all three cubics | 169.07 | 153.49 | 10,349,476 | pass |
| X254_four/four_33300489, zero Q4 | 361.97 | 333.10 | 55,227,952 | pass |
| same, half conic Q4 | 563.37 | 549.04 | 92,410,236 | pass |
| same, bounded Q4 with clipping | 916.07 | 899.81 | 137,323,040 | pass |
| X254_full/full_33296520, full Q5 | 5,351.78 | 4,978.46 | 247,576,564 | Lean pass |
| X254_half/half_33296523, half C52 | 2,336.68 | 2,239.58 | 335,922,080 | 320 GiB allocation exhausted |
| X240_longU/longU_33272142 | 10,802.856 | 10,725.237 | 135,184,192 | wall limit |
| X240_longV/longV_33272146 | 10,803.866 | 10,724.669 | 136,568,712 | wall limit |

All passing direct trial declarations printed only `propext`. For full,
Lean succeeded and produced the olean. The driver exited 1 because its
grep missed the private prefix. ORCH verified the exit, output and axiom
list. The production check covers all four full columns together and the
whole revised half branch. The trial of Q5 alone does not certify those.

[comparisons.py](comparisons.py) reproduced X240 inputs at launch and
checked the recorded hashes, return codes and root counts. The 31 range
comparisons, 14 columns, half quartic and full quintic correction pairs
and transfer passed directly. For timings see `ef98fab:swarm/X240/result.md`.
The transfer took 25.46 s wall, 20.05 s CPU, 5.31 GiB peak compared with
42.28 s, 27.28 s and 2.91 GiB originally. The [corrected bounded
comparison](../../rounds/R24/cluster_out/X240_clip/clip_33273070.txt)
passed with clipping in 161.591 s wall, 140.672 s CPU, 12,096,964 KiB
peak. The earlier adjustment to omit clipping differentiated an unsupported
variable in slot 11.

## Local verification and register handoff

The following checks are internal. No package check, comparator, new
certificate method or workstation-specific optimization was used.

* [preserve.py](preserve.py) checked all 2,468 retained literal definitions
  against launch, reconstructed the exact three y5 components, and
  compared all X225 checkpoint bodies, endpoint and transfer guards,
  and application signatures. The original and regenerated endpoint
  checks agree. The new `y5_check` targets the complete shape through
  the fifth Euler correction in one reduction.
* [static.py](static.py) checked the 30 draft hashes, all 60 index links
  for 23 and forbidden constructs across the 95 quartic source files.
  Run both scripts with `SW_MEM_GB=5 swarm/sw run X254 swarm/X254/<name>.py`.
  [The index](../../lean-pressure/CALCULATIONS.md) includes two corrected
  line anchors at `b2cd889` after the production pin. No Lean source or
  generated output changed after `af7e725`.
* `SW_MEM_GB=5 swarm/sw run X254 lean-pressure/gen/quartic_release.py --check`
  regenerated all 30 data files and three generated applications in
  an empty scratch tree and matched the files and draft rows exactly.
  The integer replay returned zero residuals for both original pressure
  entries and the conic remainder. Include the
  30 rows for `QS/Data/QuarticRigidity*.lean` from the lane's
  [register](../../lean-pressure/STATEMENTS.md) in the joint register,
  preserving other lanes and the existing frozen rows. All 30 rows give
  the installation command and SHA-256. Run the draft check before
  promoting their review states. Merge just section 23 of the index.
* The cached build of Recurrence, Displacement and Last passed, 5,875
  jobs including cache hits. With the launch Raw cache, [ready.py](ready.py)
  tests the actual application bodies with the new Boolean checks as
  hypotheses. All [eight printed roots](ready.txt) have just `propext`,
  `Classical.choice`, `Quot.sound`. Two warnings concern unused
  variables in the scratch hypotheses. The test found and fixed an
  incorrect name for the Boolean conjunction lemma before submission.
  Reproduce on this worktree with

```sh
SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X254 lake build \
  QS.Proofs.QuarticRigidityRecurrence QS.Proofs.QuarticRigidityDisplacement QS.Proofs.QuarticRigidityLast
SW_MEM_GB=5 swarm/sw run X254 swarm/X254/ready.py
SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X254 lake env lean \
  -DautoImplicit=false -DrelaxedAutoImplicit=false scratch/Ready.lean
```

## Joint revision and remaining work

1. **Production.** ORCH owns X254/prod, job 33337154 at `af7e725`
   (4 cores, 384 GiB, 12 hours). [The pinned command](cluster.md)
   is `bash ../swarm/X254/cluster.sh` inside a private cached
   `lean-pressure/` checkout. It builds the calculations, 23 and four
   interface tests and checks the axioms and exact inherited declarations.
   The [script](cluster.sh) and [probe](audit.py) are in the pin. Await the
   actual production result before integrating. Keep the main JOBS
   register on the integration branch.
2. **X264.** A newer witness proof on the integration tree uses the
   superseded intermediate tables without assuming P5. Apply the
   [patch](QuarticExampleLower.patch) at `fc17aaa` in the same joint
   revision as X254. [Exact application and verification commands](joint.md)
   are provided. The patch passes a scratch application test with the
   nine closed checks as hypotheses. It preserves `Lower.Given` and all
   eight public signatures. The production lane predates X264, so the
   joint build and witness audit still need to run.
3. For the integration orchestrator follow [AGENTS.md](../../AGENTS.md)
   and the [restart instructions](../ORCH/WORKING_MEM.md), including
   the current decisions, repository rules, full [Lean guide](../../lean/README.md)
   and [pressure guide](../../lean-pressure/README.md).
