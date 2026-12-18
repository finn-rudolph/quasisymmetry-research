# X308 · Memory review of 21 and 23

**Complete. Keep the two proof files from `3991304` and the serial schedule for 23 from `89d96ea`.**
The [provisional report](result_1.md) is superseded. No mathematical gap,
new admission, change to a frozen statement or further optimization is needed.

## 21 · Pole classes proved

Lean 4.36.0 verified `QS.ParticularPlaces.proof` in job **33424971** at
`4fccae11cc58dad04c018e3c9d4b938477b18fa0`. That revision applies exactly
the two files from `399130455373cb2666e8015cf44eeb96f60c6a75` to `0607579`,
which includes X262's regrouped inputs. I compared both Git blobs. I also
matched the delivered log byte for byte to the [cluster record](../../rounds/R24/cluster_out/X308_balanced/balanced_33424971.txt)
on `swarm` at `555821a`. The successful attempt was `run-33424971-1` after
one preemption. Retain its cluster cache and the main JOBS register.

All [16 axiom queries](../../rounds/R24/cluster_out/X308_balanced/balanced_33424971.txt#L10919)
passed with no inherited or new open obligations. The five closed checks
`qSlow`, `qMain`, `qExc`, `detMain` and `detExc` use only `propext`.
The other eleven use `propext`, `Classical.choice` and `Quot.sound`.
They cover `cleaned_eval`, both [determinant applications](../../lean-pressure/QS/Proofs/PlaceMixtureJRows.lean),
`spin_lift`, `spin_test`, `half_residual`, `finite_mixture`, `finite_data`,
`at_end`, `final_test` and the proof of 21.

[PlaceMixtureSubstitute](../../lean-pressure/QS/Proofs/PlaceMixtureSubstitute.lean)
expands each monomial once in the formula for the sum and uses the existing
`Cert.sumAll` to merge adjacent pairs. This avoids merging each expansion into
the sum of all later terms. [`cleaned_eval`](../../lean-pressure/QS/Proofs/PlaceMixtureSubstFit.lean)
proves agreement with the original substitution at every point under the
same carry checks. The denominator steps, guards, [determinants](../../lean-pressure/QS/Proofs/PlaceMixtureJCheck.lean)
and uses are unchanged. Each of the [eight registered Bézout tables](../../lean-pressure/CALCULATIONS.md#21-poles-of-an-algebraic-solution)
serves a distinct rejection, three in J, three in P and two in K. No new
data, generator or register change was needed.

### Measured cost

The [new build log](../../rounds/R24/cluster_out/X308_balanced/balanced_33424971.txt#L13)
reports each invocation separately. CPU is user plus system. The first
row below is the [earlier cached build](timings.txt) at `fbab67f`.

| Job and build | Wall s | CPU s | Largest process KiB |
|---|---:|---:|---:|
| 33342476 · J check and consumers together | 12430.65 | 12312.29 | 313614272 |
| 33424971 · dependencies through PlaceMixtureSum | 5861.72 | 4882.14 | 189346948 |
| 33424971 · PlaceMixtureJCheck | 11175.37 | 11075.71 | 160424496 |
| 33424971 · remaining consumers | 1900.46 | 1684.21 | 67380060 |

The determinant build's largest process used **152.99 GiB**, 48.8% below
the earlier combined build's 299.09 GiB. The largest process in the new
job occurred in the dependency build (180.58 GiB). Slurm batch MaxRSS was
195877436 KiB (186.80 GiB) with 240 GiB reserved, compared with
325150048 KiB (310.09 GiB) with 1 TiB reserved [previously](../../rounds/R24/cluster_out/X229_det/det_33342476.txt#L6).
The [recorded module time](INBOX.md) for PlaceMixtureJCheck fell from
12376 to 11146 seconds, about 9.9%. The runs used different nodes,
upstream inputs, thread settings and cache contents. These observations
cannot isolate the effect of the change or assign a peak to either
determinant alone.

The driver at `978884145` used X262 cache 33417896 and 83 matching modules
from the X229 archive. Its X308 case set one Lean thread for these commands
in the private pressure checkout.

```sh
export LEAN_NUM_THREADS=1
lake build QS.Proofs.PlaceMixtureSum
lake build QS.Proofs.PlaceMixtureJCheck
lake build QS.Proofs.ParticularPlacePole QS.Proofs.PlaceMixtureJEnd QS.Proofs.ParticularPlaces
lake lean scratch/TargetAxioms.lean
```

## 23 · Quartic transport schedule

At `af7e725`, [job 33337154](../../rounds/R24/cluster_out/X254_prod/prod_33337154.txt)
verified `QS.QuarticRigidity_of` with 23 conditional on 22. X254's
[paired check](../../rounds/R24/cluster_out/X254_pair/pair_33352580.txt)
verified the witness at `6a1dd4d`. X308 changed no proof of 23.

The original two-thread build ran full fifth and half speed together.
It took [4650.35 s wall and 6451.96 s CPU](timings.txt). Its largest
process reached 250135080 KiB (238.55 GiB). Batch MaxRSS was 340018532 KiB
(324.27 GiB) with 384 GiB reserved. The difference matters when scheduling
these independent calculations. No single identity has a measured 324 GiB peak.

ORCH adopted the following sequence in `89d96ea:swarm/X254/cluster.sh`
and in the driver for X254/endpoints at `95f28bb`.

```sh
export LEAN_NUM_THREADS=1
measure lake build QS.Data.QuarticRigidityFullFifth
measure lake build QS.Proofs.QuarticRigidityHalfLast
```

This removes overlap and gives separate measurements. The [job register](../../rounds/R24/JOBS.md#L1194)
at `555821a` records submission of 33459110. No serial peak was available
for this report. Keep the shared terminal for the four full-speed columns.
The [X240 comparisons](../X240/result.md) support retaining the half-speed
normal, binormal, wind and endpoint checks in order.

No builds, retries, package audit or comparator were run on resumption.
For handoff, ORCH follows AGENTS.md and swarm/ORCH/WORKING_MEM.md at startup
and after compaction, including current user decisions, repository rules and
both full Lean guides with their memory and generated data instructions.
