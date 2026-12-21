# Rigidity of quasisymmetric MHD equilibria

This Lake project concerns a smooth scalar-pressure equilibrium with nested
magnetic tori around a closed field line. Pressure may be constant. The
[mathematical overview](../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex)
specifies the hypotheses and the [formalization plan](../rounds/R24/formalization/)
tracks the main arguments. The [dependency diagram](DEPENDENCIES.md) groups
the 44 companion statements. The [calculation index](CALCULATIONS.md)
connects the large computations in 23, 13 and 14 to their uses and
generators. The [register](STATEMENTS.md) records the status
of each formal statement, definition and data file.

## Independence

The package `qsPressure` builds against Mathlib with the pinned toolchain.
It has its own Lean sources, compiled modules, caches and register. The other
package in [lean/](../lean/) formalizes the vacuum theorem (N). Both use the
module prefix `QS`. Keep their build directories and search paths separate.

When porting an elementary definition or a genuinely general lemma, record the
source module and revision, inspect its dependencies, and review it again here.
No proof or generated data from the vacuum obstruction is a prerequisite.
The check scripts and planted test cases are shared via relative links.
The Lean build itself needs only this package and its dependencies.

## Work in this project

Use the [Lean conventions](../lean/README.md) and [lane rules](../rules/lean/)
with the following paths in pressure worktrees.

- Write in `lean-pressure/` and the assigned lane directory. Leave `lean/` intact.
- Run `swarm/sw lean-pressure <ID> lake build QS.Proofs.X` for a proof
  or name several affected modules in the same command.
- To prepare a careful review, run
  `swarm/sw lean-pressure <ID> check.sh blind QS/Statements/X.lean -o swarm/<ID>/review/blind`.
  File arguments are relative to this package. The output path starts at the checkout root.
- A fresh checkout requires cached Mathlib modules. Use
  `swarm/sw lean-pressure <ID> lake exe cache get` once before the first build.

## Large calculations

The paper and companions explain the mathematics. A fresh agent should
be able to trace a claim from a companion to its proof without reading
tables of coefficients or old lane reports.

- Before expanding a family of cases, check whether a common argument
  can replace them. Flag concrete simplifications for implementation
  and keep the same mathematical target.
- Keep small calculations with their proof. For a large new family the
  proof writer states the precise finite lemma and proves its application.
  A separate certificate writer receives its inputs, guards, source,
  intended use and first test. Reuse one result across branches.
- In `QS/Proofs/`, give the mathematical identity a named lemma and
  make its inputs and its use in the argument clear.
- Keep bulky generated tables and closed checks in `QS/Data/`, with a
  reproducible generator in `gen/` and the command and hashes in the
  register. Point from the lemma to the check and generator. The proof
  must connect the checked identity to the actual mathematical inputs.
- Use the simplest representation that works on an academic cluster.
  Send large builds there. Local
  memory limits govern scheduling. Report a large target with its
  pinned revision and exact cached build command. Reuse the matching
  build artifacts in a private cache and let Lake check freshness.
- Start by checking each mathematical identity directly. If it exceeds
  a workstation allocation, try that check on the cluster before
  splitting it into smaller computations. Keep a mathematical input together.
  There is no project file size limit. Avoid generating intermediate tables
  when Lean can evaluate the defining expression directly.
- Use roughly 256 GB as a guide for a quick review of cluster calculations.
  A straightforward check using a few hundred GB is acceptable. For example,
  the user approved X271 at 364 GB. Keep the simplest verified proof and
  continue its applications. Look for an easy simplification or natural split,
  especially one that also saves time. Do not complicate a proof or delay it
  to meet a memory number.
- When a cluster check takes more than 15 minutes, ask its author whether
  there is a simple way to speed it up. Separate the cost of the calculation
  from its imports and queue time. Keep the existing proof available and
  measure a promising small change on the same target. Skip elaborate work.
- Compare changes on the same target. Record inputs, elapsed and CPU times
  and peak memory. Distinguish reservations from actual use and overlapping
  jobs from individual checks. For substantially larger peaks without a simple
  fix, report the measurements and choices to the orchestrator for a user
  decision. Leave substantial optimization until a measured bottleneck warrants it.

## Proof checks

For this package the following workflow supersedes the end checks in
the generic proof writer and proof referee instructions.

1. Writers use the standard cached Lake build for affected modules,
   their dependencies and relevant tests. Check the affected roots with
   `#print axioms` and report the targets, revision, results and any
   remaining named obligations. Distinguish inherited obligations from
   new ones.
2. Refer new open lemmas, mathematical gaps, changes of meaning and
   unfamiliar certificate methods to a fresh reviewer. Review the
   evidence and repeat only the targeted checks needed to resolve doubts.
3. The orchestrator batches compatible work and runs one incremental
   `swarm/sw lean-pressure ORCH check.sh` on the combined revision
   before merging. Check the frozen hashes, axiom audit and dependency
   report. Investigate unexpected changes before accepting the batch.

## Checking the two top theorems

To check only `QS.PressureRigidity` and `QS.Rigidity`, build their proofs and witnesses rather than the default
target `QS`, which builds all 4,771 modules:

~~~sh
lake build QS.Proofs.PressureRigidity QS.Proofs.Rigidity QS.Proofs.Rigidity_witness \
  QS.Proofs.AngularRigidity_witness_resonant QS.Proofs.AngularRigidity_witness_varying \
  QS.Proofs.ForceFreeProfile_witness
~~~

The witnesses of 41 and 43 serve as those of `QS.PressureRigidity`. Then `#print axioms` should list only
`propext`, `Classical.choice` and `Quot.sound` for `QS.PressureRigidity.proof`, `QS.Rigidity.proof`,
`QS.Rigidity_witness.proof`, `QS.AngularRigidity_witness_resonant.proof`,
`QS.AngularRigidity_witness_varying.proof` and `QS.ForceFreeProfile_witness.proof`. The statement files should
match their sha256 in the [register](STATEMENTS.md).
- This builds 4,385 modules and saves about 10 h of CPU against `lake build`, mostly the witness
  `CubicExampleRows` of 20 and 26.
- The wall time and the peak memory stay the same: a critical path of about 8.3 h, through 25's `FiveShape` and
  `FiveCompare`, and the 673 GiB recorded for `FiveCompare`. These are estimates from records, not a measured clean
  build ([census](../rounds/R25/lean_redundancy_census/README.md), 21 Dec 2026).
- `check.sh` is the full audit: register hashes, forbidden constructs, the axioms of every declaration. It builds
  everything.

## Review and completion

Write the mathematical statement in `statements/X.md` before encoding
`QS.X`. State hypotheses, conclusion and conventions in ordinary mathematical
prose, with graph and source references. Include examples or witnesses where
appropriate. Discuss Lean implementation choices in the lane report.

An independent reviewer first reconstructs the mathematics from comment-free
files, then compares it with the sources and English account. The
orchestrator records a faithful review and freezes the reviewed files by
SHA-256. A separate writer proves them.

During development, a passing check can still list named unfinished proofs.
A theorem is complete only when its dependency closure passes the axiom audit
with just `propext`, `Quot.sound` and `Classical.choice` permitted.
