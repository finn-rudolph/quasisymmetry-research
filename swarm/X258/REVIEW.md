# X258 proof review · Mixed poles in statement 25

**ACCEPTED for extraction of the eight equations and reduction of the four certificate obligations to two exclusions.** Both exclusions remain open in Lean. I found no mathematical GAP or change to a frozen file. No change to a frozen statement is proposed.

I reviewed `57a0d7ad9838ab682232665b579a1c9be4ea719f` against the launch revision `70db1e0`. The pressure sources agree with the writer's checked `463dcff`. I used the pressure workflow at `6ce09a5`. ORCH retains the combined check before merge. I ran no package audit or comparator.

## Targeted Lean checks

`SW_MEM_GB=5 swarm/sw lean-pressure X258 lake build QS.Proofs.ClockCurveExclusion` passed from cache (8445 jobs). I repeated the [writer's axiom queries](checks.txt) via `lake env lean --stdin` under the same wrapper. I also checked the types of the two extractions and two exclusions and extended the [selected dependency trace](../X242/review/roots.in) to the extractions and four wrappers.

Under `QS.ClockCurve.Curve.Mixed.Jet`, only `propext`, `Classical.choice` and `Quot.sound` occur for `Spin.read`, `Symbol.Tracks.checked`, `State.unit`, `Scales.system`, `Current.second`, `Moving.quad_change`, `Moving.cub_change`, `Regular.nonzero`, `System.leading_quad`, `System.reconstruction`, `System.eight` and both results below.

`Lean: QS.ClockCurve.Curve.Mixed.Jet.fast_eight, commit 57a0d7ad9838ab682232665b579a1c9be4ea719f, targeted check passed`

`Lean: QS.ClockCurve.Curve.Mixed.Jet.linear_eight, commit 57a0d7ad9838ab682232665b579a1c9be4ea719f, targeted check passed`

The [projection module](../../lean-pressure/QS/Lib/ClockMixedPoleProjection.lean) preserves all four signatures. Its only admissions are the two named whole proofs below. The unused `ha` warnings reflect the common argument. Each wrapper reaches just its listed exclusion. Each [outer consumer](../../lean-pressure/QS/Proofs/ClockCurveExclusionMixed.lean) additionally reaches the inherited `Curve.ordinary_partner` via `Common.mixed_test`.

| Wrappers under `Mixed` | Consumers under `Curve` | Open under `Mixed.Jet` |
|---|---|---|
| `certificate_fast_absent`, `certificate_fast_present` | `fast_mixed`, `fast_first` | `exclude_fast` |
| `certificate_linear_absent`, `certificate_linear_present` | `linear_mixed`, `linear_first` | `exclude_linear` |

All entries in the table still have `sorryAx`. So do `Full.regular` and `QS.ClockCurveExclusion.proof`. I reproduced the [named lists](checks.txt) exactly. The former reaches eight open names, the two exclusions and six inherited (`ordinary_partner`, `ordinary_table`, `first_unit`, `first_zero`, `finite_unit`, `finite_zero`). The latter reaches 23, including 21 inherited.

## What the extraction establishes

I compared [Scaled.Check](../../lean-pressure/QS/Lib/ClockMixedPoleOrder.lean), [the normalized rows](../../lean-pressure/QS/Lib/ClockMixedJetRows.lean) and [Eight](../../lean-pressure/QS/Lib/ClockMixedJetEight.lean) with [X242's dictionary](../X242/shortcut.md#input-dictionary-for-the-finite-check).

* The guards give nonzero \(n,t\) with \(t^2=g\). Factoring out \(n^2/t^d\) preserves both signs of \(t\). Slot 39 supplies the missing weights. The cosine and sine factors retain the returning terms with opposite signs, including the third cosine through order six. Neither the solve nor the residuals divide by the first amplitude.
* The geometric sum \(U\) inverts \(z=t j.Z/n\) modulo \(s^7\). Euler differentiation preserves that modulus. This gives the reflected Laurent equations with \(b/2\) in the shape term and leaves the middle coefficient free. Fixing tilt and phase gives \(\delta P=m\delta z\). The two rows for \((\delta z,\delta y)\) are Q and C except at order three, where H replaces Q. [Regular.nonzero](../../lean-pressure/QS/Lib/ClockMixedJetPivot.lean) covers both roots of each quadratic. The only contribution of \(I=nI_4\) through order two is \(-48I\) in mix, giving pivot \(-4\) after division by 12. The solved current enters all subsequent evaluations.
* The [order-four correction](../../lean-pressure/QS/Lib/ClockMixedJetStep.lean) resolves the discrepancy recorded in [NOTES](NOTES.md). Multiplying by \(U^2\) includes the linear coefficient of \(U^2\) times the unused third quadratic coefficient. This matters for polynomial equality before imposing \(Q_3=0\). On an actual solution the lower coefficients vanish, so `System.leading_quad` preserves the pivot.

**No generated intermediates are needed for this extraction.** [Code](../../lean-pressure/QS/Lib/ClockMixedJetCode.lean) evaluates the existing three lists directly. [Symbol](../../lean-pressure/QS/Lib/ClockMixedJetSymbol.lean) uses the constant and order-\(m\) difference with the product rule for jets agreeing through \(m-1\). `Tracks.checked` connects the checked packed forms to those differences. [Current](../../lean-pressure/QS/Lib/ClockMixedJetCurrent.lean) filters the same expressions by vanishing order. The closed tests use `decide +kernel`. No new generated family, size or memory split, or external trusted computation appears here.

## Verdict on both open lemmas

**Exact, plausible and strictly smaller in scope.** Each asserts that its profile quadratic and the eight scalar residual equations have no common solution over \(\mathbb C\). The free inputs are \(D,W,E,F,R,c\), with no jet, undetermined current or amplitude condition left. The callers use \(D=L, F=n^4, c=c_{12}\), retain \(W,E\) and take \(R\) from the extraction. This covers \(A=0\) and allows arbitrary complex \(E\) and \(c\) on either profile.

I reran the [comparison](compare.py) and the unified branch of [X242's independent projection calculation](../X242/review/projection.py).

```sh
SW_MEM_GB=5 swarm/sw run X258 swarm/X258/compare.py
SW_MEM_GB=5 swarm/sw run X258 -c '
import sys
sys.path.insert(0, "swarm/X242/review")
from projection import check
for case in (3, 1):
    check(case, unified=True)
'
```

The first output matched [compare.txt](compare.txt) byte for byte. All 16 polynomial comparisons agreed coefficient by coefficient. This tests the Python transcription of the recurrence. The second run recovered the constant shifted pivot and the three minor degree pairs \((37,25),(38,25),(36,24)\) modulo 65519 and 65449 respectively for fast and linear. In both fields the scaled Sylvester determinants had degrees 1248 and 1184 with gcd 1.

The [handoff](projection.md) correctly keeps both exceptional values. The shift \(E=\tau+R/2\) makes the \(Q_3\) pivot for \(R\) independent of \(A\). Moving a column factor to its vector entry preserves annihilation even when the factor vanishes, and the constant entry stays 1. This applies to the \(F^3\) and highest \(W\) columns. Of the two scaled determinants \(P_1,P_2\), only the first needs to retain its degree bound \(37\cdot25+38\cdot25-25^2-2=1248\). In a reduced relation \(UP_1+VP_2=0\) with \(\deg V<1248\), coprimality gives \(P_1\mid V\), hence \(V=U=0\). The measured 1184 supplies no characteristic-zero degree assertion.

I reviewed the [exact minor evidence](../X242/review/unified.txt) without recomputing the characteristic-zero determinants. The remaining Lean work is to connect the recurrence to the polynomial matrices, certify the minors, factors and degree bounds, and prove the reductions and coprimality lift over a ring admitting the prime maps. The Python checks supply evidence only.
