# X245 · Statement 25, harmonic filters

**PAUSED for cluster verification at `94d8a1a5f61bbb6bc278f46d338c9af5771ab659`.**
The single pin includes the consolidated X257 inputs from `35d6fde`,
the corrected post-solve derivatives and all three groups of direct
checks. [Draft rows](REGISTER.md) match `lean-pressure/STATEMENTS.md`.
I reported the pin and rows in `4fd3ffc`, then requested X245/four,
X245/five and X245/q5 in `6364cc2`. [The request](NOTES.md#1435--cluster-request)
gives the exact Lake and axiom commands. Keep the main JOBS register at
integration. No new admissions, mathematical GAPs or proposed changes to
frozen statements.

## What remains

Both named filter proofs are implemented. Their unconditional kernel
checks are still pending. The common raw input check
`QS.PressurePlace.Quintic.checked_five` is X257's obligation, with
validation job 33300500 running independently. The following X245 checks
are in `QS.ClockCurve.Curve.Harmonic`, with the indicated case namespace.

| Root in `QS.ClockCurve.Curve` | Checked conditional theorem | Outstanding X245 checks |
| --- | --- | --- |
| `Half.filter` | `Harmonic.half_end` | `Half.checkC42`, `Half.checkC43`, `Half.checkQ4`, `Half.checkC52` |
| `Matched.filter` | `Harmonic.matched_end` | `Matched.checkC42`, `Matched.checkC43`, `Matched.checkQ4`, `Matched.checkC52`, `Matched.checkC54`, `Matched.checkQ5` |

At `28346e7`, before the input consolidation, the conditional proofs,
both applications with the remaining comparisons as hypotheses and
`Fifth.gives`, `Fifth.rep`, `Fifth.more_ok` built with only propext,
Classical.choice and Quot.sound. Both `checkunit` declarations used only
propext. The two Low and End pairs built. These are previous results.
No large check was retried on the workstation, and there was no package
audit or comparator in this lane.

## Changes and checks at this pin

Job 33294629 at `e992fa0` reported a deterministic kernel timeout on
each C₅₂ comparison. It gave no C₅₄ verdict. The two failing module
times were 150 s (Half) and 275 s (Matched). The build reported
1788.02 s wall, 1357.53 s user, 84.18 s system and 22613296 KiB
largest-process RSS. The quartic and solved Q₅ jobs were interrupted by
quota, so neither has a proof verdict.

The generator now scopes a commented, finite heartbeat limit to each
heavy theorem. Each quartic projection gets 40 million for substitution
and reduction of the full row. Each pre-solve quintic projection gets
100 million for the 66-slot substitution over 84364 or 33493 terms.
Q₅ gets one billion for the complete fifth solve, differentiation of
the solved shape and the final projection, following the scale of
X257's direct fifth-order check. These are proposed limits. Success at
those limits remains to be tested.

* Ran `swarm/sw run X245 lean-pressure/gen/clock_harmonic.py` twice.
  All eleven outputs matched the draft SHA256 rows. Both coefficient
  and elimination files and all four Low and End files remained byte
  identical. Removing only the new comments and scoped heartbeat lines
  from the other five outputs reproduces `1ba1f62` exactly. All ten
  complete mathematical checks still use `decide +kernel`.
* Reviewed both large generated files. `ClockHarmonicHalf` carries the
  seven groups of coefficients and elimination witnesses for half speed.
  `ClockHarmonicMatched` carries nine groups, including the C₅₄ and
  post-solve Q₅ coefficients, for matched speed. Starting at the final
  step and following earlier row indices in `combine` reaches at least
  one input in every group. Some intermediate solves are unused in
  deriving 1, but the complete checked panels and identities were kept
  as requested. The other nine files are short direct checks. No new
  tables, splits or memory tuning. X257's two shared rows are unchanged.
* The working tree uses named Git commits followed by `swarm/sw sync X245`.
  The wrapper's own staging attempt hits a read-only index. The earlier
  escalation request for the wrapper was rejected. The approved Git
  commands recorded all named changes directly.

## Mathematical route

The [earlier account](result_1.md#argument-for-statement-25) gives the
reflection, both phase variables, the exact disk rows and the Laurent
identities. At half speed the degree-four correction to C₅₂ is entirely
4 sin₄₄, so (4,2) remains unrestricted. At matched speed antiperiodicity
eliminates (3,1) and the two phases of each of (2,2) and (4,2) are kept.
The final solve uses C₅₄[2,0] in place of C₅₃[2,1] in X152 A.
Q₅ requires the eleventh derivatives on the interval before transfer
to the Taylor center. The elimination derives 1 using only n, A and
nonzero integer denominators. Thus the two scalar equalities follow
from contradiction, bypassing the resultant gcds and division by I₂.
The signature and the norm of U are unused, as is presence of (4,2)
in the half case. No extra vanishing on an interval is assumed.

## Resume with matching cluster caches

First read INBOX and the main JOBS register. After ORCH installs all
six matching dependencies, check their freshness before building the
wrapper and inspecting the unconditional roots.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X245 lake build --no-build QS.Lib.ClockDiskInputFiveCompare QS.Data.ClockHarmonicHalfFour QS.Data.ClockHarmonicMatchedFour QS.Data.ClockHarmonicHalfFive QS.Data.ClockHarmonicMatchedFive QS.Data.ClockHarmonicMatchedLast
SW_MEM_GB=5 swarm/sw lean-pressure X245 lake build QS.Proofs.ClockCurveExclusionFilters
printf '%s\n' module 'import QS.Proofs.ClockCurveExclusionFilters' 'open QS.ClockCurve.Curve' '#print axioms Half.filter' '#print axioms Matched.filter' | SW_MEM_GB=5 swarm/sw lean-pressure X245 lake env lean --stdin
```

For the orchestrator at session start or after compaction, follow
`swarm/ORCH/WORKING_MEM.md`, reread the repository rules and full Lean
guide including memory and generated data, and for pressure read
`lean-pressure/README.md` and current user decisions. Carry this
instruction into each handoff.
