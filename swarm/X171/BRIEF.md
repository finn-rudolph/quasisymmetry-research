# Lean statement lane X171 · Rigidity of smooth quasisymmetric equilibria

Read `rules/lean/STATEMENT_LANE.md`, the shared conventions in `lean/README.md` and
the pressure project guide in `lean-pressure/README.md`. In all pressure work use
`lean-pressure/` for the project and `swarm/sw lean-pressure X171` for its commands.
The existing `lean/` tree is read-only. The two projects have independent builds.

## Assignment

Write the four public statements 41–44 of
[the companion register](../../rounds/R24/formalization/companions.md#public-results).
All four and their definitions receive careful review. The files are
`QS/Statements/<Name>.lean`, `statements/<Name>.md` and the prescribed proof
stubs under `QS/Proofs/` in the pressure project.

| Name | Main sources |
|---|---|
| `QS.AngularRigidity` | [9bf982ee](../../knowledge/graph/9bf982ee.md), X162/proof and REVIEW, X164/audit and REVIEW |
| `QS.PreferredHelicity` | [9bf982ee](../../knowledge/graph/9bf982ee.md), [5a3f3149](../../knowledge/graph/5a3f3149.md), X162/geometry §§1 and 5 and REVIEW item 13 |
| `QS.ForceFreeProfile` | [9bf982ee](../../knowledge/graph/9bf982ee.md), X162/force_free and X164/audit and REVIEW |
| `QS.PressureRigidity` | Combined public result under the same hypotheses, for final comparison |

Use the [contract](../../rounds/R24/formalization/README.md) and
[overview](../../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex), pp. 1–2.
Where there is a genuine ambiguity, report the scope and the interpretation
supported by the reviewed proof. Check that all four statements fit together.
A proof of the final result must need no additional mathematical hypothesis.

## Decisions

Write paper-quality English first. A reader should be able to use the statements
without learning Lean. Explain any encoding and alternate readings separately in
the lane report. The general smooth result includes constant pressure and uses the
joint angular convention. No theorem of (N) is an input. Audit any selective port
of general code, including provenance, imports and the hypotheses it uses.
Keep the public definitions small and self-contained. Avoid importing proof code,
computational machinery or the private intermediate formulations of the proof.

Give precise witness statements, including the resonant and varying-pressure tests
in the planning document. Small proofs are limited to elementary checks of the
definitions. Leave the mathematical witness proofs and main proofs to Opus.
Run `swarm/sw lean-pressure X171 check.sh`. Commit named pressure files in your
worktree and use `swarm/sw sync X171` for your lane files. Leave a clean checkout.
An independent fresh Fable reviewer will translate the statements back from
Lean before reading this brief, the English and the source material.

## Setup

Astra xhigh, 12-15, 2 GB, worktree `~/Code/mhd_wt/X171`. Time limit
4 hours from 2026-12-13 23:39 EST.
