# X334 · Clock reduction at levels 3 and 4 and P5 conics

No mathematical GAP found. No named obligations remain in the X334 source.
The final Lean tree is at `d6b57eb`, with X332's splits and the verified
conic proofs from `swarm` at `4f6e39f`. All four X334 jobs passed.
Evidence is internal, pending proof review. Job logs are linked on `swarm`.

## Proof status

| Statement | Status and argument |
| --- | --- |
| 25E · `QS.EarlyPairConic.proof` | Proved at `7dff787`. Apply 24 at level 3. Early activity and absence of the linear mode force the second mode, ruling out the half and calm cases. The matched case has slope zero, so both shifted series vanish. `Full.Pole.third_missing` gives the high cubic conclusion as well. |
| 25C · `QS.CubicPairConic.proof` | Proved at `7dff787`. Apply the classification at every center. The common profile gives one speed on the arc. Use 25F to exclude type 1 and the wrong cubic on type 4/3. The conic frame for type 2 and its double for type 4/3 give the surviving wave, with positive squared amplitude from activity. |
| 26′ · `QS.CubicFirstConic.proof` | Proved at `d6b57eb` with 26C. The nonflat jet of 24 forces motion. Take the subarc of 20, propagate cubic activity to it, and apply 25C. Active support gives the vanishing current coefficient required for 26C. This excludes type 4/3. Constancy of amplitude propagates absence of (3,3) from one point to all of the original interval. |
| 23, 25, 26, 29 | Old proofs verified at `689a874`. The wrapper of 25 specializes `reduce_at` to level 4. Stage B checked `QuarticRigidity`, `ClockCurveExclusion`, `CubicFirstExclusion`, `PressureP6Rigidity`. |

## Changes from NL2b and reusable lemmas

- N1 at `689a874` puts the common level in `Curve` for rows, activity and
  finite state. `reduce_at` preserves the data, domain, center and level.
  I went through the 88 sites of M329's map and the review's extra
  `delta_mem` bounds. `ZeroFrame.regular_modes` first reaches degree 3
  and calls `four` only with `h6`. `EndPlace.not_unit` recovers the late
  modes up to the actual level. The ambient `raw_free` membership and
  the identities `base_five` and `five_identity` still work generally.
  `Bounded.Five` and `Harmonic.Setup.six` carry the level where the old
  proof needs fifth-order vanishing.
- N2–N5 at `7dff787` are in `ClockCurveExclusionCasesP5`,
  `ClockEndBalanceBoundedP5` and `ClockCurveExclusionLocalP5`.
  `Curve.conics5` keeps the ratio 3/4 as `Calm5` alongside `Half5`
  and `Matched5`. Profile comparisons rule out ordinary poles in the
  small cases. X332's common local arguments and full exclusion still apply.
- N6–N8 are the three proofs above. The main simplification is in
  `ClockConicArc`. The real slope `b₀₂ − b₂₀ + 1/2` equals `Δ + 1/2`
  at every relevant center. Taking the two constant terms gives the
  speed and tilt equations everywhere. The existing `patchFits`,
  `commonCenter` and `oscillator` lemmas then apply directly.
  `ClockConicWave` reuses `Conic.orbit` and `Quartic.Spin.phases`.
- No frozen changes needed. If 25C is reopened it suffices to delete
  the two premises `d.AnalyticOn J` and the disjunction on `d.Gc`,
  leaving all other premises and the conclusion unchanged. The proof
  uses lower algebraicity pointwise. Keep 25E's full conclusion, since
  the absence of (3,3) is already available in the matched case.

## Checks and measurements

- [checks.txt](checks.txt) records workstation results and commands.
  `bash swarm/X334/local.sh` includes the revised `k_pole`, both setup
  constructors and the 25 wrapper. The checks of the 25E and 25C bodies
  take 19, 24 and the classification as arguments. The check of 26′ is
  `CubicFirstConic.of_companions`. These and the smaller driver tests
  use only `propext`, `Classical.choice`, `Quot.sound`. An early scratch
  elaboration against stale cached interfaces is excluded from this evidence.
- `swarm/sw run X334 swarm/X334/imports.py` found none of the 101 cut
  modules or Bounded, LocalSix or Filters under any new P5 module.
  The merged closures of 25E, 25C, 26′ contain 1086, 1128 and 1933 QS
  modules including the roots. All 205 frozen hashes match the 452-row
  register. The 41 changed modules against `4f6e39f` pass the forbidden
  scan with zero `sorry`, `admit` or `sorryAx` in stripped source.
- Stage A passed at `689a874`, job 33934474. The 50 targets cover 28
  of the 33 edited modules. Lake finished 9,035 jobs. All eight roots
  use just the three standard axioms. The successful restart took
  529 s with a 29.2 GB batch peak. Lake reported 233 s for
  `ClockProfileCached`. See [the stage A log](../../rounds/R25/cluster_out/X334_light/light_33934474.txt).
- The old 26C placeholder at `7dff787` is superseded on this branch.
  [ORCH/int-end 33938807](../../rounds/R25/cluster_out/ORCH_int-end/int-end_33938807.txt)
  checked 26C with the standard axioms at `fb9f5b2`. The eight cache
  inputs used by joint.sh match that source byte for byte.
- [Stage B](../../rounds/R25/cluster_out/X334_full/full_33934476.txt)
  passed at `689a874`, job 33934476. The full `lake build` on 32 cores
  completed 17,242 jobs in 3 h 14 min, with no restart. Batch peak was
  868 GB against a 1,400 GiB reservation. The four reduction tests and
  the proofs of 23, 25, 26 and 29 have only the standard axioms.
- [P5](../../rounds/R25/cluster_out/X334_p5/p5_33934870.txt)
  passed at `7dff787`, job 33934870. It took 205 s, with a 4.0 GB batch
  peak. The eight classification and arc lemmas, 25E, 25C and
  `CubicFirstConic.of_companions` have only the standard axioms.
  At that revision `CubicFirstConic.proof` inherits `sorryAx` from 26C.
- [Joint](../../rounds/R25/cluster_out/X334_joint/joint_33946838.txt)
  passed at `d6b57eb`, job 33946838. The cached build completed 10,963
  jobs and rebuilt `CubicFirstConic` in 11 s. The full job took 101 s
  with a 1.9 GB batch peak. All five roots 25E, 25F, 25C, 26C and 26′
  now report exactly `propext`, `Classical.choice` and `Quot.sound`.
- See [cluster/README.md](cluster/README.md) for commands, allocations
  and revisions. The standard pressure workflow leaves the combined
  package audit to ORCH. There is no outstanding X334 job.

### Heavy modules

The [13:33 report](INBOX.md) gives these worker samples from stage B.
Elapsed time and VmHWM are lower bounds from the sampler. Lake independently
reports 5,469 s for the ordinary divergent check and 2,427 s for the slow
checks. Workers overlap, so their peaks cannot be added to get the job peak.

| Module | Wall seconds | Peak GiB |
| --- | ---: | ---: |
| ClockProfileIdentity, still running at sample time | 6,546 | 383 |
| ClockOrdinaryPoleDivergentCheck | 5,468 | 155 |
| ClockProfileSteps | 4,112 | 129 |
| ClockHarmonicMatchedLast | 4,054 | 541 |
| ClockSylvesterTests | 2,518 | 37 |
| ClockZeroPlaceSlowChecks | 2,426 | 182 |
| ClockDivergentCheck | 2,303 | 39 |
| ClockBoundedCheck | 1,473 | 112 |
| ClockHarmonicHalfFive | 723 | 93 |
| ClockZeroPlaceSmallChecks | 688 | 51 |

The final per-worker TSVs had not been returned at handoff. To include
the final samples and all workers reaching 180 s or 16 GiB, run
`swarm/sw run X334 swarm/X334/cluster/times.py DIR` on the returned
`X334-[AB]-*.tsv` files and matching Lake logs from the pool build.
Keep the legacy calculations through the integrated check as agreed.

Git metadata was read-only for the sandboxed sync helper. I committed
the changes directly on branch X334 before syncing and checked the worktree.
