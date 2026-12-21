# X328 · 26C

**26C proved.** The frozen `QS.ThirdSpeedExclusion` is proved by
`QS.ThirdSpeedExclusion.proof` at `09e82f37ca4450252229b9e854b665c5793cf878`.
Its axiom list is `propext`, `Classical.choice`, `Quot.sound`. No new
or inherited obligations. No frozen statement changed.

## Argument and source comparison

[The Lean application](../../lean-pressure/QS/Proofs/ThirdSpeedExclusion.lean)
starts from the frozen D1 and D2 on the given arc. In the signed
coordinates K = k², ξ = K − A, η = −k Dk / ω, the pair (ξ, η)
has angular speed 2ω. The spin equations rule out K constant on J.
Thus its image is infinite. Squaring a vanishing p(K) + η q(K) gives
the polynomial identity p² = (2AX − X² − 1) q². On negative X the
factor is strictly negative. Both polynomials vanish there and so
vanish identically. This needs no division by Dk or restriction of J
to a monotone interval.

Evaluate the pressure recurrence through degree four, retaining both
phases of the high cubic (U+iV)Z², where Z = ξ+iη. The three kernel checks
compute the six Q₂, Q₃, C₃₂, Q₄, C₄₂, C₄₃ rows and reduce them to this
basis. The coefficient argument applies to the actual pressure data
because `rep_terminal` and `column_zero` link the checked tables to
`Pressure.shape` and `Pressure.C`. For each Q row, `q_zero` uses the
nonzero transform. The positive integer scales and K¹⁰ are harmless
in this direction of implication.

**Free B₀₃.** X313's `third()` used B₀₃ = 0. I checked the full X158 C
solve over the rational Laurent polynomials first, with j₂ = 0 alone.
B₂₁ = B₀₃, B₁₃ = B₃₁ = B₀₃/2, U = 0 and V = 4ω³/243. The second
generator checks these relations before producing the shorter proof.
These auxiliary equalities are exact Python checks. Lean skips five
pivots altogether.

* P4 supplies B₁₁, B₀₂, B₂₀, B₁₂, pp, I₄, B₃₀.
* P5 adds V, B₀₄, pp₂, B₂₂. No solve for B₂₁, B₁₃, B₃₁, B₄₀ or U is
  needed. The coefficients Q₂[−1], Q₃[−1], Q₄[−1], Q₄[0] then give
  exactly M330's `rawQ2`, `rawQ`, `rawR`, `rawS` (6, 20, 35, 29 terms).
  Each step is an integer linear combination checked by `checkSum`,
  using the A and ω reciprocal relations. `QS.ThirdSpeed.third_excluded`
  supplies the terminal contradiction.

No gap or proposed change to the frozen statement. The proof never
uses activity 0 < U² + V². It also excludes the zero wave, without
`CompatibleOn`, a restriction on the quartic pairs, or a separate
curvature motion assumption. Of the P5 hypotheses it uses only the
terminal rows.

## Reuse by 23F and 23H

The six library modules and two generators at `5544a9a` were taken
into `swarm` at `ea4a2f8`. Import `QS.Lib.ConicSlots`, open `QS.Conic`
and `QS.PressureInput`. See [the interface notes](NOTES.md) for the
slot indices and generator calls.

* `ConicOrbit` proves `orbit`, `Orbit.infinite` and `Orbit.independent`
  from regularity, D1 and the arc hypotheses.
* `ConicChart` and `ConicWaves` supply `Arc`, the differential chart
  and `source_ok`. For `.full`, `.half`, `.third` the ratios are 1, 2, 4/3
  and the waves are (2,2), (3,1), (3,3) respectively.
* `ConicRecurrence` gives `input_ok` and `two_ok`, `three_ok`, `four_ok`
  for the actual shapes, using the retained pressure input and quartic
  source libraries. `ConicColumns` checks each terminal and its basis
  change in one equality after setting K = k², η = kz and reducing by
  k² + k⁻² + z² − 2A and the k, ω reciprocal relations.
* `ConicSlots` gives `Row.zero` at K^(e−10) η^b with b ≤ 1 and
  `consequence` for the pivot identities. This reuses `Project.part`
  and `RowLiftAlt.mono_sub_units`.

X329 and X330 supply their own kernel checks, pivots, fifth slot
inputs and final arithmetic applications. I exercised `conic_lower.lower`
in Python on both additional speeds. The import closure of 26C is
disjoint from the 101 modules scheduled for retirement.

## Reproduction and measurements

The commands and hashes are in [the register](../../lean-pressure/STATEMENTS.md).
See [the calculation index](../../lean-pressure/CALCULATIONS.md)
and [the cluster replay](cluster/README.md).

| Workstation replay | Wall s | CPU user + system s | Peak KiB |
|---|---:|---:|---:|
| `swarm/sw run X328 lean-pressure/gen/conic_lower.py` | 3.24 | 3.14 + 0.04 | 34,800 |
| `swarm/sw run X328 lean-pressure/gen/conic_pivots.py` | 3.62 | 3.56 + 0.03 | 34,984 |

Both outputs matched byte for byte after the M330 merge. The coefficient
lint found no stored coefficient ≥ 2⁶⁴ in magnitude and maximum 2-adic
valuation 16 in each file. Packed monomial codes have low-bit collisions
(largest groups 62 and 24). A local one-column rehearsal passed. The
register and forbidden checks (`swarm/sw run X328 swarm/M330/static_check.py`)
passed for 420 rows and 4,799 Lean files. The orchestrator owns the
combined package audit under the pressure guide.

The first submission 33925534 hit the cluster's file quota while
extracting the source archive, before Lean. Its dependent job 33926360
was cancelled. The orchestrator cleared space and resubmitted the
same archives. The driver read the original donor's pass log from
scratch and the donor's project from pool. The optional combined
request was superseded. Git commits used the approved git command
because the sandbox mounted the worktree index read only for
`swarm/sw sync`. I ran sync after the commits and checked the worktree
separately.

[Job 33932242](../../rounds/R25/cluster_out/X328_jets/jets_33932242.txt)
at `ba5dd32` on node1295 used two allocated cores and a single Lean
thread. With 192 GiB reserved its whole batch took 48 min 27 s and
Slurm reported 130,174,392 KiB peak including setup. The data module
built once and was then checked again with `--profile`. Type checking
in the second pass took about 1,110 s. Each of `checks2`, `checks3`
and `checks4` uses only `propext`. `column_zero` uses the standard three.

| Cluster command or target | Wall s | CPU user + system s | Peak KiB |
|---|---:|---:|---:|
| `lake build QS.Lib.ConicColumns` with dependencies | 73.67 | 15.32 + 4.40 | 1,343,144 |
| `lake build QS.Data.ThirdSpeedLowerJets` | 1,406.92 | 1,198.06 + 173.72 | 99,758,080 |
| Lower jets, profile replay | 1,123.71 | 1,078.78 + 32.72 | 99,915,468 |
| Lower jet axiom audit | 33.85 | 2.17 + 2.24 | 1,262,124 |
| Cached `ConicColumns` recheck | 32.19 | 2.93 + 2.13 | 898,788 |
| Cached `ThirdSpeedLowerJets` recheck | 18.39 | 1.44 + 1.25 | 871,024 |
| `lake build QS.Lib.ConicSlots` | 24.15 | 3.20 + 1.71 | 1,298,200 |
| `lake build QS.Proofs.ThirdSpeedExclusionChain` | 54.38 | 12.60 + 3.35 | 1,357,616 |
| `lake build QS.Data.ThirdSpeedPivots` | 31.16 | 7.11 + 1.72 | 1,405,368 |
| `lake build QS.Proofs.ThirdSpeedExclusion` | 31.95 | 3.83 + 2.04 | 1,303,836 |
| Pivots, profile replay | 21.33 | 5.66 + 0.99 | 1,486,872 |
| Final axiom audit | 31.47 | 2.36 + 2.05 | 1,242,476 |

The cached rechecks onward were [job 33932243](../../rounds/R25/cluster_out/X328_proof/proof_33932243.txt)
at `09e82f3` on node1297, with the same core and thread settings.
The batch took 8 min 18 s, reserving 16 GiB. Slurm's batch peak was
16,777,996 KiB. Type checking in the pivot profile took 2.68 s.
`rawS_check` uses only `propext`. `Row.zero`, `third_excluded`
and `QS.ThirdSpeedExclusion.proof` use the standard three.

The full targeted build includes M330 at `668cc93`. I also checked the argument
against the revised M330 chain at `72af271` in scratch with the same
three lower checks as explicit hypotheses. It passed. This second
version still needs its usual integrated build on `swarm`. The two
cluster logs above are in that branch.

## M1 timing comparison and recommendation

The Jacobian in `PressureInput.bfO` contributes only degree m − 1.
Truncating it at max 1 (m − 1) keeps the positive cutoff required
by `InsOk.mono`. [The proposed patch](cluster/jac.patch) changes just
this cutoff and the application of `rep_jac`. The library with those
changes compiled in scratch. The [driver](cluster/jac.sh) at
`5d8a6ff` checks the general lemma locally with `--small` and runs
the exact same three kernel checks against the six unchanged columns
on the cluster, with the smaller cutoff in a scratch definition.

[Job 33935235](../../rounds/R25/cluster_out/X328_jac/jac_33935235.txt)
passed on node1298. It reserved 192 GiB and two cores for one Lean
thread. The batch ran 719 s and peaked at 62,501,852 KiB. Compared
with the jets **profile** above, type checking went from about
1,110 to 623 s, wall from 1,123.71 to 713.07 s, CPU from 1,078.78 +
32.72 to 615.52 + 14.67 s, and command peak from 99,915,468 to
61,743,892 KiB. The two nodes differ. The final proof and this
experiment ran concurrently on separate nodes.

I recommend adopting the patch at a coordinated rebuild. I left the
checked proof on the existing recurrence. On the X328 tree the reverse
import closure of `QS.Lib.PressureInputShape` includes 2,138 modules
including several heavy checks outside T1. The optimization would
otherwise change the input of ongoing work in other lanes. A future
integration should recheck affected modules, including independent
users of `bfO`. To reproduce the closure count on this branch run

```sh
swarm/sw run X328 -c 'from rounds.R25.X313_ending.static import users
print(len(users("QS.Lib.PressureInputShape")))'
```
