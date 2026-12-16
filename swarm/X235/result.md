# X235 pressure axiom audit

**All 88 proof roots agree with the ordinary check.** None of the 52 marked
proved reaches an unfinished proof or a forbidden axiom. The other 36
reach exactly the named unfinished proofs in the ordinary raw output.
Three subordinate declarations have incomplete ordinary summaries. All
the omissions are permitted axioms.

| Frozen roots | Only the three standard axioms | Also `sorryAx` |
|---|---:|---:|
| Main | 27 | 17 |
| Witness | 25 | 19 |

Each root reaches `Classical.choice`, `propext` and `Quot.sound`.
[Per-root results](evidence/roots.json) give the exact axiom sets, named
dependencies, sizes and closure digests. The [54 existing open declarations](evidence/obligations.md)
are all theorem bodies in pressure Proofs. The table links to their exact
statements and gives immediate callers. There are 127 root-to-placeholder
links. **`QS.PressureRigidity.proof` remains open**. Its 110,443 names
include [ten direct users of `sorryAx`](evidence/pressure-paths.json),
two in CoreZero, DefiniteCircle itself and seven transverse path lemmas.

## Scope and method

[Commands and traversal argument](AUDIT.md) · [ordinary PASS](evidence/check.txt) ·
[export](evidence/export.txt) · [comparison](evidence/compare.txt) ·
[pinned files](evidence/pinned.txt).

The base was `61c1d5c5a7e85b769ac54a44618a68ae09e2c19c`, pressure tree
`514edc280f3f5a0ead456a98793a6a0161177846`. Both projects, checker links,
settings and generated proofs are unchanged. The ordinary incremental
check passed with all 136 frozen hashes, 2,446 project files, zero
forbidden hits and 72,909 AX rows. X230 used an earlier tree. Its open
BinormalMixedRigidity, BinormalSliceRigidity, PropagateRotation and
ZeroPairingJoin main roots are now closed.

Separately, Lean 4.36.0 imported the private data with extension
initialization off. The audit followed types and values across all
module boundaries, including opaque definitions, private names and
inductive cycles. Of 608,041 distinct names in 8,536 imported modules,
132,018 were reached from the proofs, including 14,836 private names.
The base graph had 4,597,994 distinct directed edges and 1,687 nontrivial
strongly connected components. Component propagation agreed with a fresh
walk per target on **every visited set** and both sets of findings. All
references resolved. No reached declaration was unsafe or partial.

Adding the extra declaration fields, source mutual lists and every
alternative body in turn left **each root's set of names unchanged**.
No nontrivial source mutual lists or mutual inductive groups occurred
in these closures. Of [152 repeated names](evidence/duplicates.json),
all are theorems. Among 300 additional occurrences, 297 compared equal
to the selected entry in Lean and gave identical edge batches. The
[three different alternatives](evidence/variants.json) were two proofs
of `QS.PressurePlace.Face.amplitudes.eq_24` and one of
`QS.ZeroMoment.fderiv_field_tangent`. Each has exactly the same three
allowed axioms as its selected proof. No root or statement was ambiguous.

## Why the ordinary summaries differ

Among 57,789 reached project names, the [three differences and their paths](evidence/differences.json)
fit Lean's use of an empty in-progress result on a cycle. Once a partial
answer is cached for one member it can also be reused by a caller.

* [Ring](../../lean-pressure/QS/Lib/ParticularAlgDisk.lean#L16) and
  `Ring.mk` reach exactly the same 12,160 names. The ordinary arrays give
  none and all three standard axioms respectively. The fresh sets both
  contain all three.
* [Frame.Weak](../../lean-pressure/QS/Proofs/ZeroJoinHighBounds.lean#L48)
  and its projection `Weak.b` report only `propext`. Both also reach
  `Quot.sound` through `Weak.mk`, `Frame.V`, composition of additive
  homomorphisms and functional extensionality. The constructor reports
  both. The projection inherits the omission from the structure.
  This affects dependencies of five roots including PressureRigidity,
  each of which already reports `Quot.sound`.

[Planted controls](evidence/controls.txt) passed in both import orders.
X230's bare constructor misses `sorryAx` in AX, while the fresh walk
finds the private theorem via the tagged constructor. The external
`QS.outside` leaves the ordinary PROOF list for `QS.D.proof` empty
despite its AX flag. The fresh walk finds it. The closed control stays
clear. An extra same-name test gave opposite AX and chosen-body results
when swapping which module supplied the first owner and last proof.
The union caught the unfinished alternative in both orders. The mutual
test distinguishes constructor references from group membership.
Opaque values and mutual definition lists were exercised. A missing
name stopped the export with exit 1. An earlier run of the extra test
needed a public import in its temporary module, corrected before rerun.

## Cost and limits

[GNU time and file boundaries](evidence/timing.txt), cores 2–3, 5 GiB
scope. Wall times include shared waits. RSS is the maximum for a process
in each command, in KiB.

| Command | Wall s | User + system s | Peak RSS |
|---|---:|---:|---:|
| Ordinary check | 2062.98 | 936.23 | 3,837,920 |
| Private export and file hashes | 2147.44 | 381.72 | 3,025,000 |
| Closure checks and comparison | 14.72 | 14.63 | 450,552 |
| Successful controls | 193.47 | 15.02 | 1,889,004 |

The ordinary check waited about 943 s before work directory creation.
Its generated audit took about 947 s to output. The private export
command spent about 1,537 s before the driver started. From driver
start to Lean return took 591 s, then 19 s for hashes. Different
workloads and page residency preclude a benchmark conclusion.

This is an internally checked dependency audit of a development
snapshot. It trusts the compiler, imports, private checked declaration
data and expression traversal. It covers the syntactic closures of the
88 proofs and two controls, excluding unrelated bodies and code
generation artifacts. Tests are built separately by the ordinary check.
The export records a digest of the manifest of 25,608 olean parts.
File ages are consistent with the same imports for both checks, without
a contemporaneous stock manifest. No clean build, kernel replay, target
comparison or mathematical review was performed. No new proof,
placeholder, mathematical GAP or frozen-statement change. No cluster
work remains.
