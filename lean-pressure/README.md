# Rigidity of quasisymmetric MHD equilibria

This Lake project concerns a smooth scalar-pressure equilibrium with nested
magnetic tori around a closed field line. Pressure may be constant. The
[mathematical overview](../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex)
specifies the hypotheses and the [formalization plan](../rounds/R24/formalization/)
tracks the main arguments. The [dependency diagram](DEPENDENCIES.md) groups
the 44 companion statements. The [register](STATEMENTS.md) records the status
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
- Run `swarm/sw lean-pressure <ID> lake build QS.Statements.X` for a module.
  Use `swarm/sw lean-pressure <ID> check.sh` to check this package.
- To prepare a careful review, run
  `swarm/sw lean-pressure <ID> check.sh blind QS/Statements/X.lean -o swarm/<ID>/review/blind`.
  File arguments are relative to this package. The output path starts at the checkout root.
- A fresh checkout requires cached Mathlib modules. Use
  `swarm/sw lean-pressure <ID> lake exe cache get` once before the first build.

## Review and completion

Write the mathematical statement in `statements/X.md` before encoding
`QS.X`. State hypotheses, conclusion and conventions in ordinary mathematical
prose, with graph and source references. Include examples or witnesses where
appropriate. Discuss Lean implementation choices in the lane report.

Astra xhigh writes careful statements. An independent Fable 5.2 xhigh reviewer
first reconstructs the mathematics from comment-free files, then compares it
with the sources and English account. The orchestrator records a faithful
review and freezes the reviewed files by SHA-256. Opus xhigh writes proofs.

During development, a passing check can still list named unfinished proofs.
A theorem is complete only when its dependency closure passes the axiom audit
with just `propext`, `Quot.sound` and `Classical.choice` permitted. The final
comparison must check the frozen target separately.
