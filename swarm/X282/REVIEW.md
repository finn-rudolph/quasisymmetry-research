# X282 proof review · Statement 25

**ACCEPTED** at `bc6674fa2c2e9d5dce76a0a4d31346df24dafc4c`. Both assigned lemmas are closed. Relative to `f0828ee`, [StationaryEnd](../../lean-pressure/QS/Lib/ClockEndBalanceStationaryEnd.lean#L61) changes only two imports and the two proof bodies. Both local hypothesis lists and conclusions are unchanged. No frozen file changed.

## Joint check and application

* Compared the failed `b5cfcce` test with the [repair](../../lean-pressure/QS/Lib/ClockLeadingMatchComparison.lean#L61). The inputs, multipliers, combination, target and all six guards are unchanged. Each chart checks packed validity, 48-slot support and the weight bounds \(4,4,2\) for adjusted \(C_{42}\), \(N\) and \(M\). `Slots.equation` consumes each guard. The row specialization drops only terms vanishing on the actual disk inputs. The derivative subtractions and inverse checks precede projection.
* The [old residuals](replay.txt) contain \(a(1+s)\) and \(a\), respectively. Bounded spin reduces \(s^2\) before \(sa=-a\). Fast spin uses \(a=0\) on both sides and reduces signs after the spin relation. [Data.valid and Data.read](../../lean-pressure/QS/Lib/ClockLeadingMatchRead.lean#L48) justify both rewrites in the same environment. `Gives.checked` requires both packed checks, so the equality transfers to the original expressions. The joint proof uses `decide +kernel`. The replay is diagnostic only.
* [Third projection](../../lean-pressure/QS/Lib/ClockLeadingMatchApply.lean#L39) uses both halves of `verified`. At bounded signed speed \(-3/4\) both first components retain weight two through subtraction. Only their residues vanish. Fast spin uses the given absence and nonzero limit, excludes \(rs=1\) by the speed alternatives and obtains \(2t^2=4-9rs\) from `fast_unmatched`. Both charts give \((1-3s)l+9(s-1)m=0\).
* At negative half speed, regularity and `forbidden` exclude the second pair. Matching forces \(b=l=m=0\). Twice the bounded comparison \(-15a=0\) plus one twelfth of `reverse_eq` (\(444a-432=0\)) gives \(7a-36=0\) without assuming \(a\ne0\).

## Evidence and scope

I matched [verification.txt](verification.txt) to job 33357121 at `d894257` and the cached StationaryEnd and Edge build logs at `4fa415c`. Both revisions and the reviewed commit have pressure tree `e6338cb2c2ddfb6a69bb98c279ba61525fc7786f`. All 17 axiom outputs match, including both roots and their stationary and fast consumers. Only `propext`, `Classical.choice` and `Quot.sound` occur. No rerun was needed.

Neither proof depends on an open lemma. I found no mathematical gap or proposed statement change. The four [bounded integer tests](../../lean-pressure/QS/Lib/ClockEndBalanceBounded.lean#L68) and six [ordinary-place lemmas](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean#L136) remain open separately at this revision. ORCH retains the combined check. I ran no package audit or comparator.

`Lean: QS.ClockCurve.Curve.Rates.third_projection_raw, commit 4fa415c46e1f8ce5857d78fc8b6f9b84a42795a2, check passed`

`Lean: QS.ClockCurve.Curve.Rates.Stationary.negative_half_raw, commit 4fa415c46e1f8ce5857d78fc8b6f9b84a42795a2, check passed`
