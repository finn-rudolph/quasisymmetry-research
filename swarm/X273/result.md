# X273 · Retry of the two mixed profiles of statement 25

**PAUSED for ORCH's cluster retry at `8aa214f24011023ac5c0a98217eb8a8ec48d9d40`.**
No mathematical GAP identified. No change to a frozen statement, (N),
or any generated input. Neither original theorem is certified yet.

| Target in `QS.ClockCurve.Curve.Mixed.Jet` | Verified inputs | Pending Lean verification |
|---|---|---|
| `exclude_fast` | `fast_exclusion`, `fast_cached`, conditional `fast_projection` | `Steps.advance`, `fast_steps`, `fast_agrees`, `fast_checked`, application and callers |
| `exclude_linear` | `linear_exclusion`, `linear_cached`, conditional `linear_projection` | `Steps.advance`, `linear_steps`, `linear_agrees`, `linear_checked`, application and callers |

Both [original targets](../../lean-pressure/QS/Lib/ClockMixedPoleProjection.lean)
have proof terms without new admissions. The [staged argument](result_4.md)
uses the two solved increments to identify the next state by congruence.
It keeps the first amplitude free and handles both embeddings and both
exceptional values. The previous replay of the 22 input polynomials
against X258 was an [internal arithmetic check](check_steps.txt).

## Diagnosis and change

After the launcher correction, 33396370 replaced 33396145 at a49849e.
Its sole source error was a deterministic timeout at `whnf` on line 112
of ClockProfileStages, while matching `congrArg` against the stated step.
The first build used 139.37 s wall, 20.61 s user, 8.26 s system and
1571332 KiB peak process RSS. It stopped before the profile calculations.

In [Steps.advance](../../lean-pressure/QS/Lib/ClockProfileStages.lean),
`J.packed_eq` gives the original reads. At order n+2 the previous state
has index n+1. The tilt and phase, the H branch at order three and the
U²Q branch otherwise, the cubic row and both pivot expressions match
[State.step and State.finish](../../lean-pressure/QS/Lib/ClockProfileSolve.lean).
Applying State.complete to the two equal pairs gives the required state
equality. I found no reason to change that calculation. The only source
change is a finite limit of 4000000 heartbeats instead of 200000 for
this theorem and the immediately preceding explanation.

## Checks and handoff

The diff against a49849e in lean-pressure contains only those three
added lines. All [three hashes](REGISTER.md) match. The leading plans
still supply the bounds, the shared rows still serve both applications,
and the solved increments still isolate successive orders. The
[29 distinct axiom queries](stages.in) are unchanged. No local Lean
was run during the audit. No local process remains.

Run the [same eight cached builds and 29 queries](cluster/README.md#stages-retry)
at the pin above. The revised limit and both final proofs await that
check. Verify only standard axioms on both exclusions, their eight
callers and the other requested roots.
