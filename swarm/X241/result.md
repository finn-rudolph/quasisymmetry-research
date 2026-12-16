# X241 · Statement 25 integration

**Import collision resolved in `4fcd4dc`. Statement 25 remains open.** No new obligation or mathematical GAP arose. The [previous report](result_1.md), [independent review](REVIEW_1.md) and [nine disk certificate handoffs](certificates.md) remain unchanged.

## Fix

The two structures generated the same `Slice.Triple.mk.noConfusion` name. In [ClockSpinTriple](../../lean-pressure/QS/Lib/ClockSpinTriple.lean#L11) I moved the spin structure and its operations to `QS.ClockCurve.Curve.SpinJet.Triple`. Both consumers already use `SpinJet`. Opening `Slice` kept the existing scale definitions in scope. The first build resolved `product` to `Curve.product`, so I qualified the original [`Slice.product` reference](../../lean-pressure/QS/Lib/ClockSpinTriple.lean#L147).

This is the only pressure file changed from `fbe4853`. EndBalance retains `Slice.Triple`. No proof argument, frozen file, statement, generated data or certificate changed.

## Targeted verification

The [build and axiom evidence](integration.txt) records both commands at `4fcd4dc859d3ea2a2d1bd4068c83a3004ea820c1`. The cached Lake build of `QS.Proofs.ClockCurveExclusionSpin`, `QS.Proofs.ClockCurveExclusionLocal` and `QS.Proofs.ClockCurveExclusion` passed with 8,321 jobs including cached dependencies. Lake replayed Local and reused all five large EndBalance modules. A single Lean import saw both constructors with their distinct fields.

All 68 declarations in `QS.Lib.ClockSpinTriple` use only permitted axioms. The 19 targeted `#print axioms` checks include exact matches for all eight earlier [X241 results](verification.txt). Names below are relative to `QS.ClockCurve.Curve`.

| Target | Status |
|---|---|
| `NoEarly.order_two`, `Slow.estimates`, `EndPlace.three_fifths` | Proved with only `propext`, `Classical.choice` and `Quot.sound`. |
| `EndPlace.bounded_parameters` | Depends on A, B and C1–C4. |
| `EndPlace.divergent_rates` | Depends on A and D1–D3. |
| `EndPlace.local_type`, `NoEarly.refine_all` | Reach exactly the nine disk lemmas. |
| `Slow.filter`, `Full.filter` | Reach two and thirteen existing admissions respectively. |
| `QS.ClockCurveExclusion.proof` | Reaches [28 existing admissions](integration.txt#L97), including the nine disk lemmas. |

The [named dependencies and reasons](result_1.md#named-dependencies) still apply. A is shared. At bounded signed speed −3/4, [retain the first pair through the subtractions](REVIEW_1.md#L37) before using its zero residue. The review also identifies a [shared calculation for C1–C4](REVIEW_1.md#L64) and a [first common row to certify](REVIEW_1.md#shared-work-still-to-certify).

These are internal targeted checks under the pressure workflow at `bb86408`. ORCH retains the combined check. I ran no package audit or comparator.
