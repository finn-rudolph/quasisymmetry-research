# Review lane X252 · Publication choices for generated Lean algebra

Review the pressure formalization at 2880494. Read `rules/COMMON.md`,
`rules/lean/PROOF_LANE.md`, all of `lean/README.md`, and
`lean-pressure/README.md`. This is advice for a user decision.
Do not change either Lean project, any generators, the build system
or any other lane. Write only `swarm/X252/result.md` and, if useful,
a short inventory or notes in this directory. Report to ORCH.

## What to review

Inspect X209 and all other explicitly generated families in
`lean-pressure/QS/Proofs/`. Use the actual generators, imports,
manifests, module headers and declarations. Include mixed files,
bulk tables and generated proofs. Identify any uncertainty about
the inventory. Consider the unmerged X225 continuation and any
other pending families separately. Check X250's suggestion for 23
at 1117717. Distinguish demonstrated savings from conjectures.

## Deliverable

Recommend a small number of concrete choices for a short paper and
website. An agent should be able to trace the mathematical argument,
the exact checked identity, generator and how it is used. Readers
can verify once on an academic cluster with a few hundred GB.
There is no line-count or workstation-memory target. Keep changes
proportionate. Reuse existing measurements and identify any decision
that actually depends on X240 or further timings. Preserve all
frozen statements, standard kernel checking and the final comparator.

For each significant family give the simplest sensible disposition,
examples by path, what can move mechanically to QS/Data, what must
stay or be separated, what might be omitted by simpler mathematics
and what is best left alone. Check the actual register and import
constraints. Identify blockers, real risks, dependencies on ongoing
work and the order of any changes. Distinguish cleanup now from
cleanup after the mathematics. Finish with a recommendation, alternatives
and the specific decisions for the user. Do not do the cleanup.
No builds, cluster jobs, comparator or performance redesign.

## Setup

Astra xhigh, cores 6–7, 3 GB, up to 1 hour from 2026-12-15 14:25 EST.
