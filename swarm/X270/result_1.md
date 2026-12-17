# X270 · Bounded integer comparisons for 25

**PAUSED at ORCH's 20:22 request.** No mathematical GAP or frozen change
identified. All four proof bodies are in [ClockEndBalanceBounded](../../lean-pressure/QS/Lib/ClockEndBalanceBounded.lean)
at `5b87ca1`. No new admission. The unconditional build and axiom checks
await two kernel computations owned by ORCH. Do not count the four roots as
closed yet.

| Rates.Stationary | Checked conditional proof | Conclusion |
|---|---|---|
| `half_four_raw` | `Bounded.half_four` | −2iv/3 = 0 |
| `half_two_raw` | `Bounded.half_two` | v = d/15 + 1/12 and n³d/12 = 0 |
| `three_quarters_raw` | `Bounded.three_quarters` | 5n³/96 = 0 |
| `full_four_raw` | `Bounded.full_four` | v = 0 |

## Verification

The cached build of [ClockBoundedApply](../../lean-pressure/QS/Lib/ClockBoundedApply.lean)
passed, 7925 jobs. At `5b87ca1` I ran `bash swarm/X270/conditional.sh`.
It makes a scratch copy through the two quartic consumers, abstracts the
pending reductions and applies X257's `five_of_checks` with the three
already checked prerequisites. [All twelve axiom queries](verification.txt)
returned only `propext`, `Classical.choice` and `Quot.sound`. This is an
internal check with hypotheses. The two unused-variable warnings in the
unit case are expected. The production signatures are unchanged.

* New dependency, [X270/bounded](cluster/README.md) **33346558** at
  `dd02ce8`. [ClockBoundedCheck](../../lean-pressure/QS/Lib/ClockBoundedCheck.lean)
  checks `Bounded.width` and `Bounded.tests`. This is the first direct
  kernel reduction of all tests on the original six rows.
* Shared dependency, X257/fiveClean **33314448** at `c684289`.
  [ClockDiskInputFiveCompare](../../lean-pressure/QS/Lib/ClockDiskInputFiveCompare.lean)
  must prove `Quintic.checked_five`, used by `Quintic.five_identity`.
  ORCH provided the X257 sources at `a2649ae`. Keep one copy with
  X257's generator and register entries.

Once ORCH has supplied both successful caches, run from the worktree root

```sh
SW_MEM_GB=5 SW_TIMEOUT=300 swarm/sw lean-pressure X270 lake build QS.Lib.ClockEndBalanceBounded
SW_MEM_GB=5 SW_TIMEOUT=300 swarm/sw lean-pressure X270 lake lean ../swarm/X270/Final.lean
```

[Final.lean](Final.lean) checks the direct results, four assigned roots and
two quartic consumers. The last two queries also reach X241's separate
`third_projection_raw` and `negative_half_raw` through the speed
classification in this checkout. ORCH owns the combined audit.

## Argument and changes from the source

Write h = k⁻². [Scale](../../lean-pressure/QS/Lib/ClockBoundedRows.lean)
each degree-m row by h^(m−1) and each degree-j wave by hʲ.
X257's weight and parity bounds give the exact nonnegative remaining
power term by term. X152's orders 1, 2 and 3 thus become 0, 1 and 2.
The [slot map](../../lean-pressure/QS/Lib/ClockBoundedSlots.lean)
keeps the original pilot numbering for C₃₂ and the true cubic pairs
in all higher rows. The [axial proof](../../lean-pressure/QS/Lib/ClockBoundedAxis.lean)
differentiates p = P+x and Y on the actual curve with D = −2Ph ∂/∂h
in the projected coefficients. Riccati includes −n² at order two.

The [returning part](../../lean-pressure/QS/Lib/ClockBoundedWaves.lean)
of a degree-j pair has order strictly above j after scaling. The sine
is therefore −i times the cosine through order two for j ≥ 2. Regularity
of the cosine divided by k^(2j−2) gives the needed precision after one
more h. For (3,1) two shifts leave its order-two coefficient free.
X266's product rule applies even with fractional intervening orders.
The [oscillator](../../lean-pressure/QS/Lib/ClockBoundedOscillator.lean)
is D A + 2j P A + q n S = 0 on the actual scaled pair.

The [common reduction](../../lean-pressure/QS/Lib/ClockBoundedCode.lean)
and [validity proof](../../lean-pressure/QS/Lib/ClockBoundedRules.lean)
use X266's guarded `Eliminate`. Solve Riccati for Y₀ and Y₁ so neither
tilt coefficient is a pivot. Use the first and second oscillator
equations and C₃₂ at index one, multiplied by 1/n for the B₀₂ pivot.
The only skipped wave pivots are (3,1) at half and (2,2) at unit
speed. Their amplitudes remain free. The first pair's absence suffices
among the initial absence assumptions. The supplied `hz` and `h₂` at
unit speed are unnecessary. No solved jets or new tables are stored.

Following [X241's review](../X241/REVIEW_1.md#c1c4--bounded), use just
C₅₂ and C₅₄ at degree five. Remove the degree-four pairs by the exact
increment formulas before projection. For C1 use the simpler
base C₅₂ = 4 sin₄₄ at order zero. For C2 and C3 the sum C₅₂ + 6 C₅₄
cancels the (4,4) input identically. For C4 the difference C₅₂ − 3 C₅₄
keeps it. The [fourth-mode values](../../lean-pressure/QS/Lib/ClockBoundedFourth.lean)
are actual residues after shifting twice, and (4,2) at index two
vanishes above half speed. [Reading the combinations](../../lean-pressure/QS/Lib/ClockBoundedRead.lean)
restores each integer scale. C2 gives d = 0 and v = 1/12 directly.

The sandbox prevented `swarm/sw sync X270` from taking the shared Git
index lock. I committed the named files with the approved Git commands
and ran sync after the commits. Preserve the main JOBS register at merge.
