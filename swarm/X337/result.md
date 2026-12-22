# X337 · The top theorems through 29′

**Both proofs are complete.** The cached integrated check passed on
`713cbdfaf6242eceb662106d947e594ced81fa9b` (Lean edits at `13b9d13`).
No GAP, named obligations, inherited `sorry` or proposed changes to
frozen statements. Internally checked, awaiting proof review.

## Proofs

- **29′, [PressureP5Rigidity.proof](../../lean-pressure/QS/Proofs/PressureP5Rigidity.lean)**.
  Proved by applying [PressureP5Rigidity.of_companions](../../lean-pressure/QS/Proofs/PressureP5Assembly.lean)
  to the proofs of 19π, 22, 23F, 23H, 24, 25E, 25F, 26′ and 28, in that order.
  This follows X313's interval argument. The assembly lemma restricts Π
  to the same subarc and representation as the half-speed test.
- **30, [DefiniteCircle.proof](../../lean-pressure/QS/Proofs/DefiniteCircle.lean)**.
  Proved through 29′. The existing [DefiniteCircle.of_companions](../../lean-pressure/QS/Proofs/DefiniteCircleAssembly.lean)
  supplies `⟨h6.1, h6.pi⟩` on the whole real axis, keeping the data from 19
  fixed. This reuses [Pressure.P6.pi](../../lean-pressure/QS/Proofs/PressureP6Pi.lean)
  and avoids repeating the conversion in the final proof. The physical
  P6 derivation stays intact. Only Q₅, C₅₂ and C₅₃ are used for Π.
  This replaces the earlier application of 29 in the account of 30.

## Project imports

Static closures include each root and all transitive project imports,
including private imports. The six targets are the two top proofs and
the four witness proofs in the pressure guide.

| Roots in QS.Proofs | Before (87849a7) | After (713cbdf) |
|---|---:|---:|
| DefiniteCircle | 2,779 | 2,756 |
| PressureRigidity | 4,004 | 3,981 |
| Rigidity | 4,366 | 4,343 |
| Both top proofs | 4,369 | 4,346 |
| Six guide targets | 4,395 | 4,372 |

Every row loses the same 112 modules and gains the same 89.
All 101 modules singled out by [X313's cut](../../rounds/R25/X313_ending/static.py)
leave each closure. They comprise 50 conic, 11 bounded, 24 harmonic and
16 disk input modules. The other 11 are the statement and proof modules
of 23, 25, 26 and 29 (`QuarticRigidity`, `ClockCurveExclusion`,
`CubicFirstExclusion`, `PressureP6Rigidity`), plus
`QS.Lib.ClockEndBalanceBounded`, `QS.Proofs.ClockCurveExclusionFilters`
and `QS.Proofs.ClockCurveExclusionLocalSix`. The constant-curvature part
of 23 remains in use. No module was deleted or retired.

[imports.txt](imports.txt) lists the complete differences. The
[audit](imports.py) reads imports with the project's checker, compares
the old route with the eleven edges omitted against X313's original
list by name, and checks the new route directly. All 205 frozen hashes
match the 452-row register. Both edited files pass the forbidden scan.
Reproduce on this lane from the repository root with

```sh
swarm/sw run X337 swarm/X337/imports.py > swarm/X337/imports.txt
sha256sum swarm/X337/imports.txt
```

SHA-256 `d1776c546c6838096096b5218e5ad09811c92c77b567ed23138e4750155fa56e`.

## Integrated check

[Driver and invocation](cluster/README.md). The pressure guide's cached
top-only build used X334's project in place in pool. All eight
`#print axioms` reports list exactly `propext`, `Classical.choice` and
`Quot.sound`. The six targets are the matching `QS.Proofs` modules of the
first six entries. The axiom file imports the two intermediate proofs
explicitly because their downstream imports are private.

- `QS.PressureRigidity.proof`
- `QS.Rigidity.proof`
- `QS.Rigidity_witness.proof`
- `QS.AngularRigidity_witness_resonant.proof`
- `QS.AngularRigidity_witness_varying.proof`
- `QS.ForceFreeProfile_witness.proof`
- `QS.PressureP5Rigidity.proof`
- `QS.DefiniteCircle.proof`

The logs are on `swarm`. Both attempts used 2 cores and 128 GiB.

- [33964664](../../rounds/R25/cluster_out/X337_top/top_33964664.txt)
  timed out at 90 minutes, with a batch peak of 83.6 GB. Several conic
  modules and both assemblies were missing from the cache. The run
  completed the costly conic checks. See also the [ORCH updates](INBOX.md)
  and the OUT row at `067a88d`.
- [33974470](../../rounds/R25/cluster_out/X337_top/top_33974470.txt)
  resumed the same revision and completed in 33 min 7 s, batch peak
  1.2 GB. Lake finished 16,315 jobs in 1,287.12 s wall (10.11 s user,
  6.96 s system, peak 1,553,236 KiB). The axiom step took 658.55 s wall
  (5.60 s user, 5.76 s system, peak 1,375,640 KiB). The eight reports
  are at the end of the log committed at `7d25dda`.

These timings reflect the cache state and the long waits on pool.
A clean build was outside this lane. The pressure guide assigns the
combined package audit to ORCH. Its earlier top-only module counts and
the dependency diagram's description of 29–30 predate this change.

No outstanding jobs. The sandbox made the Git index read-only for
`swarm/sw sync`, so I committed directly on X337 and checked the worktree.
ORCH already copied the request into the main round log.
