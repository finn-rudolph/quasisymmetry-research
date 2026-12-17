# X282 · Leading comparisons for statement 25

Both assigned lemmas in [StationaryEnd](../../lean-pressure/QS/Lib/ClockEndBalanceStationaryEnd.lean#L61) are proved with their original hypotheses and conclusions.

| Lemma in `QS.ClockCurve.Curve` | Result | Checked uses |
|---|---|---|
| `Rates.third_projection_raw` | Proved for bounded and divergent spin | `Stationary.third_entries`, `Fast.direct_raw` |
| `Rates.Stationary.negative_half_raw` | Proved for arbitrary first residue at negative half speed | `Stationary.negative_pilots`, `Stationary.speeds` |

No new or inherited open lemma occurs in either dependency closure. No mathematical gap, shared input error or proposed change to a frozen statement. The only edits in StationaryEnd are the two proof bodies and their imports.

## One comparison for both lemmas

Write \(r=\operatorname{ord}(k)/\operatorname{ord}(z)\) and \(s=\pm1\). Divide the first cosine by \(k^2\) and the two cubic cosines by \(k^4\). Their residues in order are \(ina,in^3l,in^3m\). The sine residues are \(-i\) times the corresponding cosine residues for either sign.

Let \(A,N,M\) denote the leading layers of the adjusted \(120 C_{42}\), reduced \(360 C_{43}\) and reduced \(12 Q_3\), at weights 4, 4 and 2. The [comparison](../../lean-pressure/QS/Lib/ClockLeadingMatchComparison.lean) gives

\[
 A-isN-n(9-4r^2+8rs)M
   =24n^3\big((1-3s)l+9(s-1)m-15a\big).
\]

The [operator](../../lean-pressure/QS/Lib/ClockLeadingMatchCode.lean) adds six multiples of the derivatives of \(3Q_2\) through order five and four of \(24C\) through order three, where \(C\) is the reduced \(C_{32}\). It uses the multipliers of weight at least 3 and 2 respectively from [X151](../X151/drop42.txt) with the [bounded corrections](../X151/bound42.py). Choosing the multiple of \(M\) at the last step cancels the cubic profile. This replaces the separate spin eliminations in the [handoff](../X241/certificates.md#a-and-b--leading-third-and-first-matches) with one differential combination. It requires no division by a spin pivot.

* [Input](../../lean-pressure/QS/Lib/ClockLeadingMatchInput.lean) identifies the unrestricted row by `c42_input_of_checks`. At the active pilot slots 31–34 vanish and the displaced strengths at 44–47 remain. The full row has 7,811 terms, of which 7,693 survive this specialization. The other rows come from `u.four_rows`. The two last derivatives are computed in Lean with slots 42 and 43 for the seventh jets. `adjusted_zero` proves the resulting row vanishes on the actual series, including the inverse guards for \(k,n\).
* [Residue](../../lean-pressure/QS/Lib/ClockLeadingMatchResidue.lean) and [Slots](../../lean-pressure/QS/Lib/ClockLeadingMatchSlots.lean) prove the substitution on all 48 inputs. The operator acts before the weight test. In bounded spin both first components retain weight 2 through the subtractions. At signed speed \(-3/4\) their normalized order can be \(H^{2/3}\) for \(H=1/k\), as the [review](../X241/REVIEW_1.md#L35) cautions. Only their residues need vanish. Fast spin uses actual absence of that pair and restores the two cubic limits in the fast pilot. The second pair is absent on both charts.
* [Data.valid and Data.read](../../lean-pressure/QS/Lib/ClockLeadingMatchRead.lean) establish each rule on the curve, including the \(Q_2\) profile, \(s^2=1\), \(i^2=-1\) and \(nn^{-1}=1\). Bounded spin uses \(sa=-a\) and \(2ra=a\). Fast spin uses \(a=0\) and \(2t^2=4-9rs\), where \(t\) is the nonzero limit of \(Y/k\). The speed alternatives exclude \(rs=1\), so `fast_unmatched` supplies the latter relation. Since all three rows vanish and \(n\ne0\), the parenthesis in the comparison vanishes.

In [Apply](../../lean-pressure/QS/Lib/ClockLeadingMatchApply.lean), setting \(a=0\) gives the third projection. In the bounded branch the speed restriction is unnecessary for this deduction. At negative half speed, regularity and `w.forbidden` exclude the second pair, and the matching orders force \(b=l=m=0\). The comparison gives \(-15a=0\). Twice this equation plus one twelfth of `reverse_eq`, which gives \(444a-432=0\), yields exactly \(7a-36=0\). This uses no nonvanishing assumption on \(a\).

The [exact replay](replay.txt) also tests the individual coefficients. At positive quarter speed with \(a=m=0\), \((4A+5nM)/n^3=96l-108\). At negative half speed with \(l=m=0\), \((A+8nM)/n^3=84a-432\). With \(M=0\), division by the row factors gives the requested \((8l-9)/40\) and \((7a-36)/10\).

## Why the first joint check failed

Job 33350317 at `b5cfcce` returned false on the conjunction. [replay.lean](replay.lean) exports the operators, slots and rules. [replay.py](replay.py) replays the original and corrected reductions with exact integer polynomials and checks the pilot values with rational arithmetic. The derivative, support and carry tests passed. Each chart passed each weight guard on the 6,384-term adjusted row and the two existing rows.

| Chart | A maximum weight / terms at maximum | N | M |
|---|---:|---:|---:|
| Bounded | 4 / 601 | 4 / 172 | 2 / 72 |
| Fast | 4 / 883 | 4 / 202 | 2 / 67 |

Both original polynomial comparisons had a nonempty difference. With the check's factor 1152, the exact left side minus right side was

* **Bounded** \(1024n^3a(1+s)(-600-480nI_2-2181i b_{11}+200a)\). After profile substitution the sign degree on terms containing \(a\) reaches seven. Each of five passes of \(sa\mapsto-a\) removed only one sign factor. For example \(s^6a\) became \(-sa\), which the subsequent \(s^2\mapsto1\) could no longer reduce. The correction reduces \(s^2\) first, then applies \(sa\mapsto-a\) once.
* **Fast** \(414720n^3a\). The left side used \(a=0\) while the target still contained \(-1152\cdot24\cdot15n^3a\). The correction applies the same proved rules to both sides, with the spin substitution before sign reduction on this chart.

Both residuals vanish under the original hypotheses. At `d894257` the two reduced differences are literally empty. `Data.read` uses `Gives.rewriteAll` with `Data.valid` on both sides, so the checked equality implies the original equation. All guards are unchanged. The replay is diagnostic only and has no role in the Lean proof.

## Verification and integration

[Verification output and commands](verification.txt) cover the direct kernel test and both targeted downstream builds. Job 33357121 at `d894257` reused cache 33350317. The single [kernel proof](../../lean-pressure/QS/Lib/ClockLeadingMatchCheck.lean) passed both charts. The cached builds of `QS.Lib.ClockEndBalanceStationaryEnd` and `QS.Lib.ClockEndBalanceEdge` passed at `4fa415c` with the same pressure sources. All 17 axiom queries returned only `propext`, `Classical.choice` and `Quot.sound`. The exact replay reproduced [the saved output](replay.txt) byte for byte. The builds report existing unused-argument warnings. No package audit or comparator was run.

The full X257 input and the existing pilot jets supply the necessary data directly. There are no new generated tables, intermediate certificate files or splits. Frozen files are unchanged. Keep the main `rounds/R24/JOBS.md` at integration, where both job requests and outcomes are already registered.
