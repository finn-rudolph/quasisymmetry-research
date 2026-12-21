# X329 · 23F full speed

**No GAP.** No proposed change to a frozen statement. No new open lemma.

**23F, `QS.FullSpeedTest`.** Proved from the assigned input 19π at
`572441ccb912b8aa1e5139d4c76efc21376a8592`.
[FullSpeedTest.lean](../../lean-pressure/QS/Proofs/FullSpeedTest.lean)
proves `QS.FullSpeedTest_of : QS.ConicFifthSlots → QS.FullSpeedTest`
with only `propext`, `Classical.choice` and `Quot.sound`. The frozen
statement's `QS.FullSpeedTest.proof` applies this to
`QS.ConicFifthSlots.proof`. That is the sole inherited `sorryAx` in
this revision, the separate 19π assignment of X333. Recheck the wrapper
after integrating 19π. The targeted checks below are internal.

## Argument and simplifications

- Following [NL1a §4](../X324/NL1a.md), take the triple from 19π once.
  Conic independence on the infinite image of the interval identifies
  each of its expansions with the one in the arbitrary supplied triple.
  This also works across a turning point.
- Apply X328's P5 recurrence with the full (2,2) wave, both phases free.
  Three kernel checks give six columns in $K,η$ with $η=-b$. The ten
  early solves include $U=0$. Compatibility gives $B_{03}=0$ and,
  by the nonzero conic radius, $V=0$ or $j_2=0$. In the second case the
  pivots give $4V=ω(1-2AI_2^2)$. No wave activity or distinctness of the
  branches is needed.
- Use $6F=(2Q_4[-1]-A Q_4[-2])/ω^2$. No division by $I_2$. Four more
  solves for $B_{04},B_{22},B_{40},pp_2$ suffice. The source's $B_{13}$
  and $B_{31}$ solves can be dropped because their terms vanish after
  $U=B_{11}=0$. This gives fourteen solves including $U$, plus five
  checked consequences.
- Reindex the actual 19π numerators. Modulo $F$ the last three arithmetic
  inputs `rawD`, `Hreg`, `L83` are $30C_{42}[0]$, $9H$, $360L$.
  Retain the fourth pole here. M330's `regular_tests_excluded` uses
  $H=0$ first and only then reduces to the regular $L$.

## Shared changes

- In `QS.Lib.ConicChart`, omit the literal zero term
  $(\mathrm{den}-\mathrm{num})Aω$ in `tau` at full speed. It survived sparse arithmetic
  and blocked even the degree-two zero test. `rep_tau` proves the corrected
  representation at every speed. Keep this change on integration. The
  other speeds compute the same lists as before.
- `QS.Lib.ConicSlots` generalizes the row application in 26C to
  `P5Rows` and `p5Rows`, and the two-speed selection in 23H to
  `Arc.selected`. `QS.Lib.ConicFifth` supplies `eval_fifthPoly` via
  an injective digit remapping without carries, and
  `Orbit.expansion_unique` and `Orbit.fifth_unique`. Keep X333's public
  visibility of `mono_remap` when combining branches. The common generator
  `gen/conic_pivots.py` includes X330's combination method and the shared
  `fifth_poly` map.
- The pinned build used M330 at `668cc93`. Its later `b5c18c8` also
  passed a local conditional rehearsal, and the five input definitions
  still match on swarm at `0572191`. The integrated build belongs to ORCH.
  Reusing X333's fourth shape is possible (see [NOTES](NOTES.md)).
  At the measured cost I kept the simpler direct recurrence.

## Checks and measurements

Cached cluster builds with one Lean thread. See the [drivers and exact
commands](cluster/README.md), the [jets log](../../rounds/R25/cluster_out/X329_jets/jets_33932244.txt)
on swarm at `475d1c1` and the [proof log](../../rounds/R25/cluster_out/X329_proof/proof_33932245.txt)
at `0572191`. Jets used `80b662a` with driver `1751c77`. The proof at
`572441c` copied that cache and Lake reused the jets. The earlier attempts
33926464 and 33926912 were lost to the scratch file quota and dependency
cancellation. ORCH resubmitted the same archives and drivers.

| Target of `lake build` or separate profile | Wall s | User s | System s | Peak KiB |
|---|---:|---:|---:|---:|
| QS.Lib.ConicColumns | 69.90 | 15.99 | 4.58 | 1347168 |
| QS.Data.FullSpeedLowerJets | 329.57 | 287.49 | 13.25 | 23571692 |
| FullSpeedLowerJets profile | 317.41 | 264.11 | 31.78 | 23660236 |
| QS.Lib.ConicFifth | 100.11 | 10.55 | 5.13 | 1324068 |
| QS.Proofs.FullSpeedTestChain | 70.30 | 18.45 | 3.68 | 1417308 |
| QS.Data.FullSpeedPivots | 37.63 | 11.76 | 2.10 | 1707664 |
| FullSpeedPivots profile | 27.45 | 9.77 | 1.00 | 1788276 |
| QS.Proofs.FullSpeedTest | 53.75 | 5.25 | 2.85 | 1333768 |

These are command totals including imports. Lake reported 300 s for the
jets, 14 s for the pivots and 7.4 s for the final module. The two profiles
spent 295 s and 5.85 s in type checking. With cache setup, dependencies,
second runs and axiom checks, jobs 33932244 and 33932245 took 16:57
and 12:29. Their reservations were 192 and 16 GiB. Both exited 0.
`checks2` through `checks4` and `inputH_check`, `inputL_check` use
only `propext`. The conditional root and wrapper audit is above.

Both [registered](../../lean-pressure/STATEMENTS.md) generators replayed
byte for byte. See [CALCULATIONS](../../lean-pressure/CALCULATIONS.md)
for the commands and interpretation. Local checks covered the register,
203 frozen hashes, both generated hashes and forbidden constructs in all
six X329 Lean modules. Of 56 modules including the root, none is among
the 101 slated for retirement. Per the pressure guide the full combined
audit is left to ORCH.
