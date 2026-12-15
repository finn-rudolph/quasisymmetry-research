# X235 pressure dependency review

**ACCEPTED for the dependency classifications of all 88 frozen proof roots at this commit.**
I found no omitted open dependency or forbidden axiom. Every root reaches
`Classical.choice`, `Quot.sound` and `propext`. Exactly 36 also reach `sorryAx`.
**`QS.PressureRigidity.proof` is open** on [ten named dependencies](evidence/pressure-paths.json)
among 110,443 reached declarations. All ten paths pass through `QS.AngularRigidity.proof`.
There is one [diagnostic defect](#controls-and-diagnostic-defect) on a planted
alternative proof. It stops the comparison before it can report a path and has
no effect on this snapshot.

| Frozen roots | Proved | Open on own proof | Open on other declarations |
|---|---:|---:|---:|
| Main | 27 | 6 | 11 |
| Witness | 25 | 19 | 0 |
| Total | 52 | 25 | 11 |

## Ordinary check and reproduction

I ran `SW_CORES=2-3 SW_MEM_GB=5 SW_TIMEOUT=3600 swarm/sw lean-pressure X235 check.sh`.
The [incremental check](review/check.txt) passed with exit 0 in
[590.77 s](review/check-time.txt) including queue time, with peak process RSS
3,859,440 KiB in the 5 GiB scope. The register has 174 rows, all 136 frozen
hashes matched, and the source scan found zero forbidden constructs in 2,446 files.
The build completed 12,318 jobs with 54 declarations using `sorry`. The ordinary
audit checked 72,909 AX rows. Its [generated script and raw output hashes](review/after.txt)
match the preserved originals. The checker log from its project heading onward
matches [X235's log](evidence/check.txt) byte for byte.

Lean: X235 pressure proof dependency audit, commit b063dca5d6825ce5c765e50047ca64f773bb6770, check passed

I used the [retained graph](review/before.txt) and reran X235's `compare.main()`
through `swarm/sw run X235`, directing scratch writes to a temporary directory
and providing my new check log and the retained modules, targets and graph.
The [comparison](review/compare.txt) reproduced the six committed result files
and the retained metrics byte for byte. It compares sorted raw PROOF lists with
the direct callers, preserving multiplicity before the ordinary display shortens names.
The 127 root-to-obligation links identify exactly 54 distinct theorem bodies in
`QS.Proofs`. I also inspected the raw graph batches for the ID of `sorryAx`.
All 54 direct references are in the selected value batch. None appear in a type,
additional field or alternative body.

Under the shared pressure lock I reran `run.fingerprint` on the retained module
paths with temporary output. The [new manifest](review/manifest.txt) of SHA-256
hashes for 25,608 compiled parts matches the retained one byte for byte. This checks the files
present after the incremental check. The original ordinary run did not record
its own manifest.

## Coverage

I reviewed `b063dca5d6825ce5c765e50047ca64f773bb6770`. The [pressure tree](review/before.txt)
is `514edc280f3f5a0ead456a98793a6a0161177846`, unchanged since `61c1d5c`.
The diff is confined to X235. There is no new project proof or `sorry` lemma to assess,
no mathematical GAP and no proposed frozen statement change. The unfinished theorems in
the controls are deliberately planted in temporary modules.

I compared the [88 registered names](review/statement-roots.txt) with the statement
filenames in Git, the first 88 export targets, the export's project `.proof` inventory
and the [per-root evidence](evidence/roots.json). All agree. The last two targets are
diagnostics for `Ring` and `Ring.mk`. Neither contributes a new name to the combined
proof closures. The [coverage counts](review/coverage.txt) also account for all 2,407
project modules in the audit and 39 test modules in the build.

In [Export.lean](Export.lean), the inventory checks theorem kind and equality of the
type to the statement constant. [compare.py](compare.py) requires one occurrence of
each root and its statement, the expected statement definition module, a proof module
and a unique ordinary root row. It checks the generated import sequence and the module
list embedded in the ordinary audit. This covers both AngularRigidity witnesses and
both ZeroHessianRotation witnesses. PreferredHelicity and PressureRigidity have no
separate witness rows.

## Reading the export

I compared the exporter to the pinned Lean 4.36.0 sources in `src/lean/Lean/`.
The non-module header gives both implicit Init imports and private-level loading
(`Elab/Import.lean`, `Environment.lean`). The diagnostic skips extension initialization.
It requires data and `importAll` throughout, reads `env.checked.get`, and follows names
regardless of module owner. Private prefixes and numeric components remain part of
each Lean name. The ordinary output uses printed names, so the comparison also rejects
display collisions among reached names.

The two base batches implement the declaration cases of `Util/CollectAxioms.lean`.
`Expr.getUsedConstants` visits binder domains, let types, values and bodies, both
sides of applications, metadata bodies, and projection names and operands
(`Util/FoldConsts.lean`). The audit follows theorem, definition and opaque bodies,
axiom types and inductive constructors. Axioms also mark themselves. The additional
batches cover quotient types and Eq, inductive families, constructor parents, recursor
families and rules, and the source mutual lists in `Declaration.lean`. The latter
lists record grouping even when no term mentions the other member.

Every new endpoint gets one queue entry. Processing continues to exhaustion, including
endpoints of alternative bodies. A missing declaration or owner raises an error.
The reader checks the final count, consecutive IDs and edge ranges. In [graph.py](graph.py),
Tarjan's active stack separates back edges from edges to completed components.
All members of a component have the same reachable set. Seeding the entire component
before unioning results from its already processed successors accounts for every exit
from a cycle. Propagating root membership in reverse component order gives the other
direction of the same relation. A fresh depth-first search checks every membership
bit and both the axiom and direct `sorryAx` caller sets for each base target.

## Cycles, imports and name collisions

The base relation covers 132,018 distinct declarations across 4,629 modules, with
4,597,994 edges and 1,687 nontrivial strongly connected components. The largest
component has ten members. Adding the extra declaration fields gave 60 more edges
including 52 self-loops. No nontrivial source mutual list or mutual inductive family
was reached. Unioning all occurrences added a further 101 edges. All four relations
give the same names for each root. No reached declaration was unsafe or partial.

Of these names, 57,789 belong to project modules and 74,229 to imports outside the
project. The 14,836 private names split into 5,268 project and 9,568 external.
The [extra walks](review/probes.txt) include a path from PressureRigidity to the
private `analyticOnNhd_traj` theorem in MagneticTimeAnalytic. Exactly 108 declarations
reach a direct user of `sorryAx`, agreeing with the ordinary AX flags. None is
private, external or in a nontrivial component. I found no ordinary `sorryAx` row
outside the export.

The [three incomplete AX rows](evidence/differences.json) concern allowed axioms only.
I added the Weak declarations as diagnostic roots in memory and ran `Solution.walk`
on the retained graph. The [ordinary rows](review/after.txt) and fresh walks give
the following comparison.

| Name | Ordinary AX | Fresh closure | Names |
|---|---|---|---:|
| `QS.ParticularAlg.Disk.Ring` | empty | all three | 12,160 |
| `QS.ParticularAlg.Disk.Ring.mk` | all three | all three | 12,160 |
| `QS.Meridian.High.Frame.Weak` | `propext` | `propext`, `Quot.sound` | 865 |
| `QS.Meridian.High.Frame.Weak.mk` | `propext`, `Quot.sound` | `propext`, `Quot.sound` | 865 |
| `QS.Meridian.High.Frame.Weak.b` | `propext` | `propext`, `Quot.sound` | 866 |

I also ran [X230's Lean probe](../X230/review/RingProbe.lean) through
`swarm/sw lean-pressure X235 lake env lean --stdin`, adding just the
`QS.Proofs.ZeroJoinHighBounds` import and the three Weak names above to
the input. This [separate walk](review/cycles.txt) reproduced all five
rows with only these two project imports and without the retained graph.

Each structure reaches its constructor and conversely. The projection reaches
Weak and adds itself. In Lean's collector an in-progress name has an empty cached
array. A recursive caller can save an incomplete answer which a later caller can
reuse in the shared export state. This explains how a cycle can also affect a
projection outside it. All three roots using Ring and all five using Weak already
report the missing axioms. The ordinary summaries remain unreliable in general.

I checked `Environment.lean`'s `subsumesInfo` and `finalizeImport` against the
duplicate branch in the exporter. For compatible repeated theorems the first owner
remains in the module index and the last theorem supplies the checked body. The
exporter reads every occurrence, checks the common type, level parameters and
mutual list, verifies the owner and final selection, and emits each body's edges.
Of 565 duplicated names in the full inventory, [152 are reached](evidence/duplicates.json),
all theorems. Of 300 extra occurrences, 297 compare equal in Lean with identical
edge batches. The [three different bodies](evidence/variants.json) affect only
`QS.ZeroMoment.fderiv_field_tangent` and `QS.PressurePlace.Face.amplitudes.eq_24`.

For an additional test, I used the existing `Solution`, `check` and `walk` functions.
I first checked all 90 targets in the union graph. I then selected each of the
two and three possible entries respectively in memory, recomputing the base
relation for each pair. [All six combinations](review/probes.txt) preserve every
root's axiom set, named obligations, visited count and visited-set digest.

## Controls and diagnostic defect

I reran `swarm/sw lean-pressure X235 lake env python3 -Bu ../swarm/X235/controls.py`.
The [controls](review/controls.txt) passed in [116.41 s](review/controls-time.txt)
and matched the original transcript after normalizing timestamps and temporary
paths. The component tests cover all directed graphs with one to four vertices.
An unresolved target caused an export error. In both import orders the fresh walk
found the private placeholder through the tagged constructor even from the bare
constructor, whose ordinary AX list is empty. It found `QS.outside` in module
`Other` despite the ordinary PROOF list for `QS.D.proof` being empty. The closed
control stayed clear. The other tests reproduce first-owner versus last-body
selection, the opaque body, and the difference between direct references and
mutual group membership.

**One error path loses the diagnostic.** I used the existing `controls.compile_fixture`,
`controls.compare` and `compare.check` with [four small temporary modules](review/forbidden.txt).
The log includes the sources and both orders. The root was compiled against the
good theorem. The other proof goes through an external opaque value and private
theorem to `Fixture.forbidden`. With the other proof selected, the ordinary root
AX and PROOF lists are empty but the body walk rejects the forbidden axiom
and prints the complete path.

With the good proof selected, [compare.py lines 136–141](compare.py#L136) iterates
over all axiom IDs in the export, including the axiom reachable only in the union.
The base graph has no root reaching it, so `next` raises `StopIteration`. This
aborts the normal comparison. Calling the existing `occurrences` mode separately
prints the path and rejects the axiom in both orders. A future diagnostic should
look for the witness in the union when the current relation has none.
There is no false pass here. The actual export contains only the four axiom IDs
listed in [coverage.txt](review/coverage.txt), all reachable in the base graph.

## Scope

This review covers syntactic dependencies of the 88 roots under the pinned imports.
It trusts the compiler, checked declaration data and Lean's expression traversal.
I used the retained full export. I ran no clean build, comparator or kernel replay.
Unreached declarations, generated code and the mathematical adequacy of the
underlying statements are outside this verdict.

## Statement status

Each row gives `QS.X.proof` and `QS.X_witness.proof`. An explicit witness suffix
replaces `_witness`. A dash means there is no such statement. **Self** means the
proof itself is the only direct user of `sorryAx` in that closure. A prefix in a cell
stands for every suffix in its row below, with leading `QS.` understood.
The [obligations table](evidence/obligations.md) links each named theorem and lists
its immediate callers. I expanded the table below and compared all 88 names and
their complete lists of obligations with `roots.json`.

| Prefix | Suffixes |
|---|---|
| `CoreZero.Background` | `critical_gain`, `pressure_elimination` |
| `RankTransverse.V.Path` | `bounded_decay`, `fast_test`, `lift_test`, `linear_test`, `norm_algebraic`, `tilt_algebraic`, `zero_bounds` |
| `ParticularAlg` | `fast_branch`, `fast_early`, `fast_pair`, `signed_limits` |
| `PressurePlace.Orbit` | `double_test`, `fast_coeff`, `finite_mixture`, `half_residual`, `linear_coeff`, `linear_test`, `n_projection`, `spin_fine`, `spin_lift`, `spin_test`, `tilt_both`, `zero_one_sided`, `zero_slow` |
| `Quartic.Ellipse.Half` | `pu23_check`, `pv32_check`, `transferRemainder` |

| X | Main | Witness |
|---|---|---|
| ActiveClockField | proved | Self |
| AngularDefect | proved | proved |
| AngularRigidity | `CoreZero.Background`, `DefiniteCircle.proof`, `RankTransverse.V.Path` | `_witness_resonant` proved, `_witness_varying` proved |
| AxialStrength | proved | proved |
| BinormalKernelRotation | proved | proved |
| BinormalMixedRigidity | proved | Self |
| BinormalSliceRigidity | proved | Self |
| BinormalTraceRotation | proved | proved |
| CircleRotation | `CoreZero.Background` | proved |
| ClockCurveExclusion | Self | Self |
| ClosedFrenetCircle | proved | proved |
| CoreActionExtension | proved | proved |
| CubicFirstExclusion | Self | Self |
| DefiniteBoozerDisk | proved | Self |
| DefiniteCircle | Self | Self |
| ForceFreeProfile | `CoreZero.Background`, `DefiniteCircle.proof`, `RankTransverse.V.Path` | proved |
| FormalRotation | proved | proved |
| IndependentClockDimension | Self | Self |
| IndependentClockExclusion | Self | Self |
| JointBoozerAtlas | proved | proved |
| MagneticTimeAnalytic | proved | proved |
| NonzeroPairingJoin | proved | proved |
| ParticularAlgebraicity | `ParticularAlg` | Self |
| ParticularConics | `ParticularAlg`, `PressurePlace.Orbit` | Self |
| ParticularPlaces | `PressurePlace.Orbit` | Self |
| PeriodicMomentRigidity | proved | proved |
| PreferredHelicity | proved | — |
| PressureP6Rigidity | Self | Self |
| PressureRigidity | `CoreZero.Background`, `DefiniteCircle.proof`, `RankTransverse.V.Path` | — |
| PressureRows | proved | Self |
| PrimitiveRanks | proved | proved |
| PropagateRotation | proved | proved |
| QuarticRigidity | `ParticularAlg`, `PressurePlace.Orbit`, `Quartic.Ellipse.Half` | Self |
| RadialTransport | proved | Self |
| RankOneCircle | `RankTransverse.V.Path` | Self |
| RankOneDisk | proved | Self |
| RegularAngularAction | proved | proved |
| ResonantAzimuthal | proved | proved |
| SingularDefectBounds | proved | proved |
| TransverseKernelRigidity | `RankTransverse.V.Path` | Self |
| ZeroHessianCircle | proved | proved |
| ZeroHessianMoments | proved | proved |
| ZeroHessianRotation | `CoreZero.Background` | proved, `_witness_quartic` proved |
| ZeroPairingJoin | proved | proved |
