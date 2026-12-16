# X214 · Companion 28 after review

**The requested correction is complete. Companion 28 remains open.** At `35756e6edf4d1bf61a4561b75d425a66ca3068ea` I applied the [reviewer's tested fix](REVIEW_1.md#fix-before-integration) to [Loss](../../lean-pressure/QS/Lib/IndependentClockExclusionLoss.lean#L26). Making `shape` an `abbrev` lets Lean infer decidability from the unfolded proposition. I removed the global `Decidable` instance. A byte comparison against the specified edit of lines 26 and 33–35 passed. No other Lean source, frozen file or assumption changed.

## Targeted evidence

Both commands exited 0 at that revision under the pressure workflow at `bb86408`. Lake rebuilt all 12 Loss modules through LossEnd (7679 jobs including cached dependencies).

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X214 lake build QS.Lib.IndependentClockExclusionLossEnd
SW_MEM_GB=5 swarm/sw lean-pressure X214 lake lean scratch/X214LossFix.lean
```

The scratch file imported only `QS.Lib.IndependentClockExclusionLossEnd` and ran `#print axioms` on these 11 declarations under `QS.ClockExclusion`.

| Targets | Axioms |
| --- | --- |
| `Harmonic.q_support`, `c_support`, `m_support`, `n_support`, `second_c` in the same namespace | `propext`, `Quot.sound` |
| `Harmonic.second_q` and `Site.Fibre.{first_leading, second_source, system_of_map, local_system, second_leading}` | `propext`, `Quot.sound`, `Classical.choice` |

No package check, comparator or remote rerun. Keep the main JOBS entries including both OUT records at integration.

## Outstanding obligations

The [prior result](result_2.md), [review](REVIEW_1.md) and [five-comparison handoff](slow.md) remain intact. No mathematical GAP or frozen statement change identified. The ordinary branch passed the prior audit. The main proof still depends on `sorryAx`.

* In [Projection](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean#L48), `first_column`, `second_column`, `opposite_window`, `half_window` and `full_window` need the expansion at both prescribed places, support bounds and extraction of their respective coefficient equations. See the [review's follow-up requirements](REVIEW_1.md#what-the-follow-up-must-prove).
* Companion 27 supplies the inherited admissions `Shell.ten_jets`, `Horizon.h1_velocities` and `Horizon.h1_section` at this checkout.
