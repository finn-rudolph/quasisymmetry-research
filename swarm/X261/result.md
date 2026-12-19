# X261 · Statement 13 · Integration complete

**Integration pin `34751fe453a2dcd8f96df20c4d9f761a30cc47ab`.** The regrouped
transverse calculations passed both targeted cluster stages. The cleanup
retired 290 historical modules. Every retained Lean source is unchanged
from the successful stage-2 tree at `1c07432`. ORCH owns the joint cached
audit and merge.

**Proof status.** [TransverseKernelRigidity](../../lean-pressure/statements/TransverseKernelRigidity.md)
remains proved except for five inherited named lemmas. The dependency
traversal of `QS.TransverseKernelRigidity.proof` found exactly these five.

| Inherited lemma under `QS.RankTransverse.V` | What remains to prove |
| --- | --- |
| [`Fast.Projective.curves`](../../lean-pressure/QS/Proofs/TransverseAlgFamilies.lean#L43) | Classify all nonstationary projective directions into the three families. |
| [`Path.no_other`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L78) | Exclude the smaller p directions using the vertical, isolated point, tilt and conic tests. |
| [`Path.iso_limit`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L96) | Show that X/p tends to zero on the isotropic family when p dominates. |
| [`Path.fast_center`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L113) | Follow the axis to the invariant section at infinite curvature and reach the fast point. |
| [`Path.fast_grading`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L120) | Construct a positive grading of the completed branch retaining an angular coordinate. |

**Review.** No new open lemma, mathematical gap, change of meaning or
unfamiliar certificate method arose. No fresh referral or frozen statement
change is needed. The existing calculations still use Lean proofs of the
identities and bounds. Python supplies the coefficients and scripts.

## Verification

The [cluster and static record](integration.txt) lists the targets,
timings and axiom outputs. [Job 33577967](INBOX.md) at `fc8f27f` built the
eight transverse inputs. All twelve direct probes used only standard axioms.
The only stage-2 failure was the simplifier limit on the N row. The
[generator correction](result_4.md) changed just two local step limits.

Job 33677465 at `1c07432fa9167d662bc5356fab7c6c22286f4f49` reused
`run-33577967-3`. All seven [driver targets](cluster/targets.sh) passed
in 4 min 55 s of build time. The entire job took 11 minutes with batch
peak RSS 24,697,632 KiB. `Path.zero_bounds`, `Path.bounded_decay`,
`Path.fast_test`, `Path.linear_test`, `Path.lift_test`, `Path.polar_rows`,
`Fast.Rows.rowN` and `Fast.Rows.moments` used only `propext`,
`Classical.choice` and `Quot.sound`.

## Retained calculations

The [calculation index](../../lean-pressure/CALCULATIONS.md#13-transverse-kernel)
connects the recurrence, pole substitutions, Taylor coefficients and local
tests to their consumers. The [generator notes](../../lean-pressure/gen/transverse/README.md)
describe the inputs. The [earlier exact comparisons](checks.txt) cover
the unit cofactors, derivative orders, fast-point equations, cutoffs and
bounds. The large expressions remain for whole substitutions, polynomial
identities and bounds that depend on the weight of each monomial.
The original file divisions and size guard are gone. The direct R43
comparison and N identity stay whole.

Before deletion, [the verifier](verify.py) matched the 290 originals
against `995d776` and found no references in 3,752 retained pressure Lean
files. Fourteen of the 304 original paths now hold regenerated applications.
The deleted files comprised 140 invariant, 12 algebraic and 138 endpoint
modules. All 116 generated outputs reproduced after deletion. The 93 Data
modules and 23 Proofs modules are reachable in the checked target closures.
No generated Data module reaches an unfinished proof. All 93 [draft rows](REGISTER.md)
match the [package register](../../lean-pressure/STATEMENTS.md), including
the updated TaylorRows digest. Section 13 alone changed in the index.
X263, the vacuum project and all frozen files are unchanged.

Reproduce the final static checks from the checkout root with

```sh
SW_MEM_GB=3 SW_THREADS=1 swarm/sw run X261 lean-pressure/gen/transverse.py --check
SW_MEM_GB=3 SW_THREADS=1 swarm/sw run X261 swarm/X261/verify.py
```

No new Lean or cluster run was made for deletion. The only possible
reuse identified for the longer checks was to specialize
`Jet.weightC1_eq` and `Jet.weightN1_eq` at `H = E` in ScaledRows, as
[previously noted](result_4.md). No speedup is claimed.
