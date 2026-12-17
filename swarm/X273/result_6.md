# X273 · Symbolic proof of the profile recurrence for statement 25

**PAUSED for the requested joint cluster check at `abcd6dce0841e585876e689885d0251d58354c8c`.**
The local build of ClockProfileStages passed. Neither [original
exclusion](../../lean-pressure/QS/Lib/ClockMixedPoleProjection.lean)
has completed its joint Lean check yet. No mathematical GAP identified,
no new admissions, and no proposed changes to frozen statements or (N).

| Target in `QS.ClockCurve.Curve.Mixed.Jet` | Previously verified inputs | Pending checks |
|---|---|---|
| `exclude_fast` | `fast_exclusion`, `fast_cached`, conditional `fast_projection` | `fast_steps`, `fast_agrees`, `fast_checked`, final application and callers |
| `exclude_linear` | `linear_exclusion`, `linear_cached`, conditional `linear_projection` | `linear_steps`, `linear_agrees`, `linear_checked`, final application and callers |

## Change to the proof

In 33398609 the [higher limit](result_5.md) still timed out in
`whnf` while matching the final congruence to the whole state equality.
The module ran for 307 s. The first build took 353.77 s wall, 302.48 s
user and 5.69 s system with peak process RSS 1596500 KiB. It stopped
before checking any closed profile calculation.

[Steps.advance](../../lean-pressure/QS/Lib/ClockProfileStages.lean)
now unfolds just the next state on the right. It replaces the recorded
pair by the pair produced by the solve, using the hypothesis backwards.
Both sides then use the same preceding state since (n+2)−1 = n+1.
Expanding the definitions of the two rows and applying J.packed_eq
makes both arguments to State.complete identical while leaving the
row reads symbolic. This proves the same equality for arbitrary
order n+2 at the default heartbeat limit.

The [staged argument](result_4.md) still covers the unrestricted
first amplitude, both embeddings and both exceptional roots. All
[three generated hashes](REGISTER.md) match. The column plans certify
the bounds, the seven shared polynomials per profile serve both
applications, and the five pairs and current isolate the successive
orders. The X274 sources and the shared input are unchanged.

## Targeted verification

Only the symbolic module was built locally, using cached dependencies.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X273 lake build QS.Lib.ClockProfileStages
```

[Passed](advance.txt) at the sources of abcd6dc. The module took 7.4 s.
The complete command took 12.04 s wall, 3.79 s user, 3.04 s system
and peak RSS 1582256 KiB. No local processes remain.

ORCH has the [joint request](cluster/README.md#symbolic-advance)
for eight cached builds and [29 axiom queries](stages.in) at the pin
above. The pending check includes the order identities, shared residuals,
degree checks, both Sylvester tests, the two original targets and their
eight callers. Confirm only standard axioms before reporting completion.
