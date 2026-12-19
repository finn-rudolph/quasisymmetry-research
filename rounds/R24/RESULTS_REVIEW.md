# Round 24 close · Review of the record and graph

18 December 2026 · Record referee

**ACCEPTED with corrections to the record.** The one-torus examples are analytic in physical space. The
general analytic pair and shear questions remain open. The smooth isodynamic extension is a reviewed
mathematical result outside the frozen pressure statement. The last merged Lean audit covers 32 proofs
and 34 witnesses. Verification continues after the close.

I checked the 63 changed reviews from `7ed0637` to `b011df0` and read the eleven additional reviews at
`5d9d712` for context only. The pressure package at `b011df0` differs from the audited `1210782` only in
its README. No private result changes the merged count.

## Corrections for the record writer

Lines refer to [rounds/R24/RESULTS.md](RESULTS.md) as submitted, SHA-256
`5e1849413816693359bbf5b90ad4d66d2bdbfa6aa40df0e8ec22307a881f4be8`.

1. **Lines 22–26.** Keep the existence question open. From “A plane reflection” through “leaves convergence
   open” give the domain of the mirror test and the scope of the density conclusion.

   > Let the vacuum field extend across the boundary of a compact invariant solid torus. A plane reflection
   > preserving the solid and reversing the field excludes such a selection on any filling leaf.
   > Suppose an analytic invariant torus meets a potential section in one circle fixed pointwise by an
   > iterate of the one-turn return. Nowhere-zero return shear fixes the section angle density of any
   > smooth regular filling up to normalization. [M188](../../swarm/M188/REVIEW.md#proposed-graph-text)
   > obtains a formal invariant of the one-turn map to all normal orders. Convergence remains open.

2. **Lines 39–43.** The two radii are in a prescribed chart. The zero test concerns the strengths of the
   regular homogeneous solution and its forced square. Use [X169 R1–R3](../../swarm/X169/REVIEW.md#pressure-near-the-rotating-cylinder).

   > In [X169's one-turn pressure chart](../../swarm/X169/pair.md) assume smooth convergence to the rotating
   > cylinder in the stated gauges. Use the chart’s $S$ spacing even on pressure plateaus. Let the limiting slope
   > $\lambda=r\partial_r\log(a_0(r^2/2)^2)$ be nondecreasing in $[0,0.63]$. QS of one helicity on the
   > outer boundary and one inner regular level forces rotation, with no lower bound on separation or inner
   > radius. The linear strength can have many zeros. For each exceptional mode $p=1,2,3$ the strengths
   > of a regular nontrivial mode and its forced square cannot both vanish at two distinct positive radii.

   Keep the arbitrary-helicity estimate and the reference to both pressure regimes. In line 44 link
   [the size estimate](../../swarm/X169/escape.md#4-a-size-consequence-at-finite-differentiability-order).

3. **Lines 49–50.** Replace “joint analyticity in space and the small parameter through zero” with
   “joint analyticity of the scaled chart and parameters through $u=0$”. This is the branch hypothesis of
   [X169 F2](../../swarm/X169/REVIEW.md#force-free-rapid-spin-and-the-disk-question). Retain the distinction
   from [M187's spatial analyticity](../../swarm/M187/REVIEW.md#important).

4. **Lines 58–59.** Replace the sentence beginning “One nonclosed line” with “One nonclosed line eliminates
   the transported remainder. In the definite Hessian case this leaves the particular P6 test.” The
   [reduction](../../swarm/M189/REVIEW.md#L139) retains the separate singular-rank arguments.

5. **Lines 69–79.** Cite the audit and witness totals at the integrated revision. The dependency diagram
   describes the mathematics. The lane table includes private reports and does not give the total of 44
   targeted witness checks. In line 69 use “The last merged audit
   at `1210782` (merge `f2f4386`, recorded at `b011df0`) verified”. In lines 76–77 use the following before
   the list of pending checks.

   > Targeted checks including unmerged work passed for [25](cluster_out/X270_clock/clock_33517375.txt)
   > and all 44 witnesses as recorded at `b011df0`. These checks
   > leave the merged totals unchanged.

   The two historical references are lines 95–98 and 125–128 of
   `git show b011df0:swarm/ORCH/WORKING_MEM.md`. The [application log](cluster_out/X299_application/application_33527830.txt)
   covers witnesses 20, 21, 22 and 26. The 25 named open dependencies of the public proof are in 13, 20 and 25.
   [X261/combined](JOBS.md), the final integrated check and the pressure comparator remain pending.
   Lines 81–82 correctly report the [unsuccessful optional replay of (N)](N_comparator.md#verdict).
   Statement match and the axiom whitelist passed. None of the six kernels accepted the export.

## Graph and theorem corrections made

I checked 83 new facts, 46 changed facts and the layout, including the untracked files. All 88 added
evidence entries have matching verdicts. I retained the statements, identifiers and grades.

- In `175b00be` I made transversality explicit in the first-variation result. In `6d354fd3` I restricted
  the two-zero test to the regular nontrivial modes of [X169 R2](../../swarm/X169/REVIEW.md#pressure-near-the-rotating-cylinder).
  In `9d82e1fc` I kept congruence as the extra hypothesis of [P5](../../swarm/X169/REVIEW.md#planar-lines).
  Whether common speed implies congruence is a separate question.
- In `07dbe8a0` I attached the sign test for a mirror to resonant QS with nonzero shear
  ([X170 C5](../../swarm/X170/REVIEW.md#c-one-torus-its-embedding-and-its-neighbors)).
- In `68049543` I named the Puiseux lemma still open at the [M227 repair](../../swarm/M227/REVIEW.md#gap-and-repair).
  I dated the layout for this close.
- In [KNOWN_THEOREMS.md](../../statements/KNOWN_THEOREMS.md) I cited `2edd558b` and `fa467271` for
  circular sections and generic inner curves, clarified both analytic pair questions, restored the full
  size bound of X169 R9 and added the regularity pointer `e3a277c0` for the nonzero-$W$ argument.
  The [resonant-axis theorem](../../swarm/X140/REVIEW.md#L38) now has its own entry, distinct from (N)
  and the vacuum collar theorem. The file has 199 lines.

The [M187 interior correction](../../swarm/M187/review/interior.md) is in the evidence for both
constructions. Fix the cutoff first and, on the phase branch, the small nonzero parameter before taking
large odd $m$. The common-period proposal and the separate M188, M189 and X186 referee extensions
remain unproved here. The [Gardner exclusion](../../swarm/X170/REVIEW.md#b-exact-families-and-physical-space-restrictions)
stays in the regular tube. The mirror exclusion requires $M(M\iota-N)\ne0$. At an isodynamic join the
[initial rotation](../../swarm/X186/REVIEW.md#relation-to-the-graph) must preserve both field and leaves.
The zero-norm qualification in `c85d154f` agrees with [X180](../../swarm/X180/REVIEW.md#the-zero-norm-clause).
The warning in `dd58d814` retains [X165's check of the repeated symbols](../../swarm/X165/REVIEW_1.md#L123).
The M120 paths in `84837dc3` and `7be14893` match the [archive](../../swarm/ORCH/HOWTO.md#archived-certificates),
[manifest](certificates.sha256) and [copy log](cluster_out/ORCH_M120archive/M120archive_33300879.txt).

**For ORCH.** No correction needed in [OPEN_QUESTIONS.md](../../OPEN_QUESTIONS.md). The numbered
questions are intact. The status notes distinguish smooth shells from analytic selections and keep both
analytic pair versions and the shear question open.

`swarm/sw facts check` reports 850 facts and zero errors. The two warnings predate this round.
Superseded entries `b5a0c4ca` and `dc6ef8d6` still cite the superseded M152 checker.
