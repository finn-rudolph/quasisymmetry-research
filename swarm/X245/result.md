# X245 · Statement 25, final harmonic filters

**Both assigned filters are proved in Lean** at
`95f28bbe45155cf6085d81273fcf40ec9ae2cc7c` with the final shared disk
inputs. Both applications, statement 25 and its witness passed the
targeted axiom checks at this same pin. No open lemmas, inherited
admissions, mathematical GAPs or proposed changes to frozen statements
remain in this lane.

## Results and applications

Write $A$ for `u.meanAt`. The two theorems in
[ClockCurveExclusionFilters](../../lean-pressure/QS/Proofs/ClockCurveExclusionFilters.lean)
are in `QS.ClockCurve.Curve`.

| Theorem | Conic and wave | Conclusion | Application |
| --- | --- | --- | --- |
| `Half.filter` | `u.Conic (1/2)`, $V=Uz$ | $A^2+9/4=0$ | `Half.exclude` |
| `Matched.filter` | `u.Conic 0`, $V=Uz^2$ | $A^2+1=0$ | `Matched.exclude` |

In each branch the bounds at the end places yield the conic.
Its wave theorem gives $U\ne0$ and its positivity theorem gives $A>1$.
The filter then contradicts real arithmetic. These close the first two
branches of `Curve.exclude`. The other branches use the slow and full
cases. [Statement 25](../../lean-pressure/QS/Proofs/ClockCurveExclusion.lean)
uses the reduction from 24 and the increments from 19 to exclude curvature
algebraic over the clock field at the given active Taylor center.
The [witness](../../lean-pressure/QS/Proofs/ClockCurveExclusion_witness.lean)
uses `ClockQuadraticExample.moving` separately.

## How the forced rows give contradictions

* [Reflection](../../lean-pressure/QS/Lib/ClockHarmonicReflection.lean)
  fixes $K=k^2$ and negates $S=-x/n$. After reducing
  $S^2=-1+2A/K-1/K^2$, `separate` and `projection` recover both
  coefficient lists of $P(K)+S Q(K)$ at this one center. In X152's
  notation $[d,j]$ selects $K^{32+d/2}S^j$ after multiplying by $K^{32}$.
* [The row substitutions](../../lean-pressure/QS/Lib/ClockHarmonicRows.lean)
  keep both phases of $(3,1)$ at half speed. Omitting fourth modes
  from $C_{52}$ leaves $4\sin_{44}$ by `base_five_columns`, which
  vanishes with $(4,4)$ absent. No restriction on $(4,2)$ is needed.
  At matched speed `Setup.pre` uses $C_{43}$ with degree three omitted.
  Under $z\mapsto-z$ its expression in $K,S$ is fixed while the
  $(3,1)$ cosine changes sign. Differentiation then kills the sine.
  Both phases of $(2,2)$ and $(4,2)$ remain in the matched calculation.
* The common `QS.PressurePlace.Quintic.checked_five` verifies the
  unrestricted fifth-order columns. The matched $Q_5$ also requires
  the solved free coefficient. [Fifth.solvedAt_rep](../../lean-pressure/QS/Lib/ClockHarmonicReduced.lean)
  applies [trim_triple](../../lean-pressure/QS/Lib/ClockHarmonicTrim.lean)
  before and after each free solve. Removing multiples of slots with
  zero Taylor series changes the smooth representative by the difference
  of the tables divided by their common positive scale. The table still
  represents the new polynomial on the interval, and its series agrees
  to all orders at the center. This justifies subsequent differentiation
  without assuming the removed terms vanish throughout the interval.
  `Fifth.reduced_gives` transfers the solved column with the factor $4n$.
* Relative to X152 A §§4–5, matched $C_{54}[2,0]$ replaces
  $C_{53}[2,1]$. Combining $Q_4[-4,0]$ and $Q_4[-2,0]$ avoids a
  potentially zero pivot. [compare_ok and impossible](../../lean-pressure/QS/Lib/ClockHarmonicCheck.lean)
  check the scales and derive $1=0$ by Laurent identities. The only
  parameter inverses needed for this elimination are those of $n$ and
  $A$. Each integer multiplier cancelled is checked nonzero. This
  bypasses both resultant gcds and division by $I_2$. The stronger
  contradictions in [half_end and matched_end](../../lean-pressure/QS/Lib/ClockHarmonicFinish.lean)
  do not need the norm hypothesis on $U$ or the case signatures.

## Generated files retained

All eleven `QS/Data/ClockHarmonic*.lean` hashes match the
[register](../../lean-pressure/STATEMENTS.md). The two substantial files
`ClockHarmonicHalf` and `ClockHarmonicMatched` contain different
coefficient lists and the corresponding elimination witnesses.
The half calculation uses 20 selected coefficients and 21 steps.
The matched calculation uses 26 coefficients and 26 steps. Every row
family contributes to its branch's unit identity. The other nine files
are short kernel checks grouped by mathematical role.

| Suffix | Half | Matched |
| --- | --- | --- |
| `Low` | $Q_2,C_{32},Q_3$ | Same rows at matched speed |
| `Four` | $C_{42},C_{43},Q_4$ | Same rows at matched speed |
| `Five` | $C_{52}$ | $C_{52},C_{54}$ |
| `Last` | No file | Solved $Q_5$ at $[-4,0],[0,0],[2,0]$ in one check |
| `End` | Half Laurent unit | Matched Laurent unit |

`ClockHarmonicFinish` imports the Low and End checks.
`ClockCurveExclusionFilters` supplies the Four, Five and Last checks to
the two proofs. The original unrestricted $Q_5$ comparison can be
regenerated in scratch with `--original-q5` for validation. No duplicate
table or intermediate shape file is needed for the harmonic calculation.

## Verification record

Both final runs used Lean 4.36.0. Their logs match the archived copies
in `rounds/R24/cluster_out` on `swarm` at
`9c0555230953f020167d22221f9c24234b0b5dcc`.

* `X245_harmonic/harmonic_33459018.txt`, attempt 0, passed all 20
  queries. The 16 panel comparisons and two unit checks use only
  `propext`. The two `Harmonic` end lemmas use only `propext`,
  `Classical.choice` and `Quot.sound`.
* `X270_clock/clock_33517375.txt`, attempt 2, passed all 14 queries
  with only those three axioms. These cover `finite_zero`, `first_zero`,
  `finite_unit`, `first_unit`, `ordinary_table`, `ordinary_partner`,
  both filters, both corresponding exclusions, `Full.exclude`,
  `Curve.exclude`, `QS.ClockCurveExclusion.proof` and
  `QS.ClockCurveExclusion_witness.proof`. Keep attempt 2 for the
  combined audit.

The early substitution from `06665a1e52fb6d10952cdcc4236af668c6f7f2ef`
is unchanged at the final pin. The diagnostic input to the fifth free
solve fell from 76,774 to 24,384 terms. The following measurements
are for individual Lake build stages. The machines and shared inputs
differed across jobs.

| Stage and job | Wall s | User s | System s | Largest process RSS KiB |
| --- | ---: | ---: | ---: | ---: |
| $Q_5$ after-solve substitution only, 33343084 | 6221.94 | 5832.80 | 220.44 | 647038888 |
| $Q_5$ early substitution, 33441961 | 5690.67 | 5318.59 | 202.55 | 567440056 |
| $Q_5$ final inputs, 33459018 | 12373.44 | 4771.98 | 7406.54 | 565916512 |
| Filters, 33517375 | 721.94 | 891.88 | 65.55 | 27109716 |

The first two rows used `4035d0c749b8990a128fa40e9d9a16148ecbf8c9`
and `36d025cab48a400ece669d8791fa2e5874d62fb0` respectively.
For the two final jobs the batch peaks were 567735236 and 251696696 KiB
against reservations of 768 and 256 GiB respectively. The final method
stands. This report uses the successful targeted checks. ORCH retains
the main JOBS register and handles the combined audit.

## Proposed calculation index entry

```markdown
## 25. [Half and matched harmonic filters](statements/ClockCurveExclusion.md)

The [two filters](QS/Proofs/ClockCurveExclusionFilters.lean) exclude
the conics with waves $Uz$ and $Uz^2$. [Reflection](QS/Lib/ClockHarmonicReflection.lean)
separates the two coefficient lists. The [row substitutions](QS/Lib/ClockHarmonicRows.lean)
retain both phases of each allowed pair. At matched speed the
[solved fifth row](QS/Lib/ClockHarmonicReduced.lean) uses equality of
Taylor series before and after solving the free coefficient.

The [generator](gen/clock_harmonic.py) supplies the [half](QS/Data/ClockHarmonicHalf.lean)
and [matched](QS/Data/ClockHarmonicMatched.lean) coefficients and Laurent
identities. [Lean checks](QS/Lib/ClockHarmonicCheck.lean) the projections
and derives 1 from each system in [the final argument](QS/Lib/ClockHarmonicFinish.lean).
Replay from the repository root in a disposable copy with
`swarm/sw run X245 lean-pressure/gen/clock_harmonic.py`.
```
