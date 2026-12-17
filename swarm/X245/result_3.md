# X245 · Statement 25, harmonic filters

**PAUSED at ORCH's 19:45 request.** The proof and comparison pin is
`4035d0c749b8990a128fa40e9d9a16148ecbf8c9`. ORCH submitted X245/trim
as **33343084**. ORCH also owns the pending X257/fiveClean validation
**33314448**. Neither verdict is assumed here. No local run remains.

## Status per theorem

Both proofs in `QS.Proofs.ClockCurveExclusionFilters` are written.
The unconditional builds and root axiom checks await the two caches.
There are no new admissions, mathematical GAPs or proposed changes to
frozen statements. Keep the main JOBS register at integration.

| Root under `QS.ClockCurve.Curve` | Checked conditional proof | Pending kernel comparisons |
| --- | --- | --- |
| `Half.filter` | `Harmonic.half_end` | X257's `QS.PressurePlace.Quintic.checked_five` |
| `Matched.filter` | `Harmonic.matched_end` | The same X257 check and `Harmonic.Matched.checkQ5` |

At this pin I built `QS.Lib.ClockHarmonicTrim`, `QS.Lib.ClockHarmonicReduced`
and `QS.Lib.ClockHarmonicFinish` with the targeted cached Lake workflow.
Both three-row Low checks built. Lake `--no-build` verified the Four and
Five modules for both cases and the common C₄₂, Q₄ and support modules.
I checked the two applications in a temporary Lean file using the real
completed comparisons and precisely the pending equalities as hypotheses.
These applications, both conditional proofs and `Harmonic.Fifth`'s
`trim_rep`, `solvedAt_rep`, `slots_zero`, `reduced_rep` and `reduced_gives`
reported only propext, Classical.choice and Quot.sound. All 17 completed
Harmonic check declarations reported only propext. No package check,
comparator or workstation attempt at either large pending comparison.

## Why the substitution is exact

At matched speed, the p and Y series, their differentiated series in
the first 66 slots, the absent phase pairs and four zero profile slots
vanish. `Fifth.slots_zero` derives this from `Fits`, including the two
phases of (3,1) already eliminated by the odd-power test. The (2,2)
and (4,2) pairs remain free. The argument does **not** make a vanishing
claim for smooth functions throughout the interval.

For a table T of positive scale N, filter out monomials containing a
zero slot to obtain T′. The representative q changes to
q + (realize T′ − realize T) / N. In
[ClockHarmonicTrim](../../lean-pressure/QS/Lib/ClockHarmonicTrim.lean),
`trim_same` proves that this correction has zero Taylor series and
`trim_rep` verifies the new representative on the entire interval.
Missing tables and zero scales propagate failure. Applying the lemma
componentwise gives `trim_triple`.

[ClockHarmonicReduced](../../lean-pressure/QS/Lib/ClockHarmonicReduced.lean)
starts from the leading displacement. Each step uses the full
`advO` solve with the original input and derivative rules, then
specializes the solved triple. `TauChange.advance_eq` transports the
series equality through the next solve, including differentiation.
The same reasoning applies to the terminal polynomial after the fifth
solve. Its column zero gives Q₅ with the original 4 n factor. The
generated theorem still checks the entire three-coefficient panel in
one `decide +kernel`, including support, the positive scale and the
coefficient comparisons. The specialization requires the matched speed
and cannot justify X257's unrestricted fifth curl identity.

The [original argument](result_1.md#argument-for-statement-25) and
[second report](result_2.md) are preserved. In particular we use
C₅₄[2,0] in place of C₅₃[2,1] from X152 A, retain both phases at each
allowed frequency, and derive 1 via the Laurent identities. This
avoids division by I₂ and proves contradictions stronger than the two
requested equalities. Neither application needs the norm equation for U.

## Comparison and reproduction

The unrestricted post-solve attempts at `94d8a1a` exhausted memory.
Here are the timings from the stripped job logs in the lane scratch
directory. The four and five results remain in use.

| Job | Outcome | Wall s | User s | System s | Largest process RSS KiB |
| --- | --- | ---: | ---: | ---: | ---: |
| 33302520 | six quartic checks passed | 2398.88 | 1783.45 | 91.02 | 19514048 |
| 33302522 | three quintic checks passed | 2238.31 | 1767.11 | 83.56 | 97912064 |
| 33302527 | Q₅ exhausted 380 GiB | 3847.29 | 2943.32 | 471.94 | 398749636 |
| 33313838 | Q₅ exhausted 800 GiB | 11688.08 | 6470.57 | 4738.79 | 836871464 |

The exact arithmetic diagnostic
`swarm/sw run X245 swarm/X245/check_reduced.py` found 3240 terms with
scale 64800 and matched the original projections at −4, 0 and 2.
This is an internal check. The kernel verdict on the reduced comparison
is pending.

* `swarm/sw run X245 lean-pressure/gen/clock_harmonic.py` regenerated
  all eleven outputs with the [registered hashes](REGISTER.md). The
  sole changed row is `QS/Data/ClockHarmonicMatchedLast.lean`, SHA256
  `e3ab77958110c60ca1a4aefb440c62b5691350e438283bcd9f622d1fdd70e054`.
  The two coefficient and elimination files still supply the needed
  input panels and unit witnesses. No new large file or split.
* `swarm/sw run X245 lean-pressure/gen/clock_harmonic.py --original-q5`
  reproduced the previous comparison in `lean-pressure/scratch/`.
  It matched `94d8a1a` byte for byte. `Fifth.tab`, its soundness proof,
  X257's inputs and both previous successful C₅₂/C₅₄ builds are intact.
* Only named paths were committed. As before, `swarm/sw sync X245`
  encountered a read-only index on its staging step. Approved Git
  commands recorded the named files directly. Leave ORCH's INBOX edits
  to ORCH.

When ORCH has installed the matching caches, verify freshness before
running the two unconditional root checks.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X245 lake build --no-build QS.Lib.ClockDiskInputFiveCompare QS.Data.ClockHarmonicHalfFour QS.Data.ClockHarmonicMatchedFour QS.Data.ClockHarmonicHalfFive QS.Data.ClockHarmonicMatchedFive QS.Data.ClockHarmonicMatchedLast
SW_MEM_GB=5 swarm/sw lean-pressure X245 lake build QS.Proofs.ClockCurveExclusionFilters
printf '%s\n' module 'import QS.Proofs.ClockCurveExclusionFilters' 'open QS.ClockCurve.Curve' '#print axioms Half.filter' '#print axioms Matched.filter' | SW_MEM_GB=5 swarm/sw lean-pressure X245 lake env lean --stdin
```

For the orchestrator at session start or after compaction, follow
`swarm/ORCH/WORKING_MEM.md`, reread the repository rules and full Lean
guide including memory and generated data, and for pressure read
`lean-pressure/README.md` and the current user decisions in working
memory. Carry this instruction into each handoff.
