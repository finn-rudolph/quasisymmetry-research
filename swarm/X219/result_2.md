# X219 · Signed limits at zero curvature

**PAUSED at ORCH's request, 13:03 EST on 16 Dec.** No local processes
are outstanding. ORCH owns both cluster jobs and will supply the caches.
About 173 minutes remain from the 195-minute resumption budget.
Latest Lean revision is `a808678ca966b248f67ec2664c1e2bc5b8071e48`.
This replaces the pending checks listed in [result_1.md](result_1.md).

## Statement 21

* `QS.PressurePlace.Orbit.zero_slow` is proved. All three of the earlier
  `SlowH` checks passed on the cluster. The unchanged theorem body and
  statement passed a local Lean test with only standard axioms. The
  final build of the containing module awaits the other branch's imports.
* `QS.PressurePlace.Orbit.zero_one_sided` has a checked derivation
  conditional on two cluster results. The four checks in `Highplus` and
  `Highminus` passed. `SignedZero.exceptional_of_checks` in
  `PlaceZeroSignedQuarticApply` proves the remaining implication for any
  row satisfying the two hypotheses below. The application in
  `PlaceZeroSignedComplete` supplies both, pending the cached build.
  There are no named `sorry` lemmas in the X219 sources.

| Pending Lean result under QS.PressurePlace | Owner and job | Purpose |
| --- | --- | --- |
| `Quartic.c42_identity` | X257/c42, 33285112 at `045294c` | Identify the unrestricted row with 120 C₄₂ on the regular rate locus. Inherited shared calculation. |
| `SignedZero.Quartic.exceptional_check` | X219/signed, 33288208 at `6a56203` | Check the corrected signed substitution, weight bound and leading expression. New calculation. |

No mathematical GAP found. No change to a frozen statement is proposed.
The three previously passing cluster source files installed at `177652e`
are unchanged. ORCH staged the shared X218/X257 dependencies at `7c82298`.

## Diagnosis and correction

The kernel type mismatch in 33272082 at `7013569` occurred below the
memory limit. Its log gave no per-guard verdict. The exact integer replay
finds a nonzero denominator 17280, then a false `noSeven` guard. Two
seventh-derivative terms of 120 C₄₂ give
`−8 k⁴ n⁻³ x (p D⁷p + Y D⁷Y)`. Ignoring them leaves 41 weight-nine
terms and changes the expected value of 5 × 120 C₄₂ by
`+10810800 n⁵ A Z`. The erroneous assumption was in my implementation.

The proof follows X151 D §§2–3 with X200's half-signed components
`R = (p + JY)/2` and `q = (p − JY)/2`. The slow case still uses eight
differential elimination steps and the reciprocal shifted tilt.
The one-sided argument allows the larger component to have a pole of
exponent below two. Only the opposite-sign exponent-one candidate
needs C₄₂. The new proof uses X257's shared unrestricted row on 48 slots.
After reindexing and clearing scales, all 7811 coefficients agree when
the term 2 j₂ I₂ in c4 is restored to the old recurrence. The three
differences without it vanish under the old I₂ = 0 hypothesis.

`Quartic.taylor7` transfers both derivatives. `Quartic.project_zero`
recovers them in the signed chart from k¹⁵D⁷R and k¹⁰D⁷q stored in
slots 20 and 21, freed by particularity. `Quartic.candidate_chart`
obtains their limits by the same jet recurrence as the lower orders.
The corrected 43-term face gives `−21 A n⁴ (12984 Z n + 43 J)` for
5 C₄₂. At Z = −J/(168n) this gives 144 J A n⁴ for C₄₂, nonzero since
A and n are nonzero and J² = −1. The source coefficient survives.
The generic transfer, limit and application lemmas can be reused
with other rows. The old 49-variable construction remains intact
outside the new dependency path.

## Completed targeted tests

From the repository root, the following commands passed. The Python
checks are internal exact arithmetic diagnostics. Outputs are in
[diagnose.txt](diagnose.txt) and [residues.txt](residues.txt).
The conditional test explicitly takes both outstanding hypotheses for
the one-sided case. It uses neither in the slow proof. The seven earlier
checks report only `propext`. The transfer, chart, application and two
test roots report only `propext`, `Classical.choice` and `Quot.sound`.

```sh
swarm/sw run X219 swarm/X219/diagnose.py
swarm/sw run X219 swarm/X219/residues.py
SW_TIMEOUT=3600 LEAN_NUM_THREADS=1 SW_MEM_GB=5 swarm/sw lean-pressure X219 lake build QS.Proofs.PlaceZeroSignedQuarticApply QS.Proofs.PlaceZeroSignedSlow
cp swarm/X219/X219Conditional.lean lean-pressure/scratch/
SW_TIMEOUT=3600 LEAN_NUM_THREADS=1 SW_MEM_GB=5 swarm/sw lean-pressure X219 lake lean scratch/X219Conditional.lean
```

## Remaining checks on resumption

Read INBOX and verify ORCH has installed both matching caches. The
old Dec 15 QuarticCheck artifact is stale. Use the sources as committed,
without swapping in files from the old cluster directory. After both
caches arrive, run the following from the repository root.

```sh
SW_TIMEOUT=3600 LEAN_NUM_THREADS=1 SW_MEM_GB=5 swarm/sw lean-pressure X219 lake build QS.Proofs.ParticularPlaceZero
cp swarm/X219/X219Axioms.lean lean-pressure/scratch/
SW_TIMEOUT=3600 LEAN_NUM_THREADS=1 SW_MEM_GB=5 swarm/sw lean-pressure X219 lake lean scratch/X219Axioms.lean
```

Check the output for both actual roots and their consumers, record the
verified revision, and update this report. If a heavy target fails,
use its stripped log before any retry. The combined package check
belongs to integration. No comparator or package check was run this turn.
