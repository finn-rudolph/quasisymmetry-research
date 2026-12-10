# Lean proof lane X117: the regular leaves, continued (R20, K4b)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements:** the frozen `RegularSlope`, `RegularBoundedCentre`, `RegularSubwall`, `RegularWallMoving` (light,
`swarm/X98/REVIEW.md`). X113 (merged) reduced them to 18 named `sorry` lemmas in `QS/Proofs/` (namespace
`QS.TStar.RegularChartPoint`); your task is to prove those lemmas. Their list, sources and what each needs:
`swarm/X113/result.md`; the proof referee's verdict, recomputations and grouping by kind of work:
`swarm/X113/REVIEW.md`.

**The natural-language proof:** the sources each lemma names (`swarm/X78/`, `swarm/X75/regular_position_prime.md`,
`swarm/M154/subwall.md` and its `lane/`, `swarm/X83/`), `swarm/M176/K4_sheet.md` §§2.4-2.6. You may use every frozen
statement through its `X.proof`, and every merged lemma (X109's place lemma, X111's `QS/Lib/` and proofs, the
checkers of kinds 2, 7, 8, 10, 11 with their proved soundness theorems `Cert*Sound`).

**Order:** cheapest first, as the referee grouped them: the identities on existing face data (`subwall_linear_forms`,
`unit_amplitude_faces`, `four_amplitude_profile`, `four_amplitude_slope`, the algebra halves of
`interior_mixed_face` and `singular_pivot_face`); then the resultant steps (kind 7a); then the exact congruence
charts of `RegularBoundedCentre` (new certificates in the existing kind-10 regular format, after clearing 1/c, 1/d
with the frozen clause-T clearing); last `bounded_leading_profile` (X75's "S varies" case, a new argument) and the
polar face transfers (new data with an integral remainder).

**Decisions already taken:**
- The named lemmas are not frozen: you may restate one (smaller, exact) or split it, and say so in result.md. The
  referee's suggestions are yours to take: a four-row hypothesis in the polar remainder lemmas removes
  `RegularSubwall`'s use of `EightRowsAreFour`; `endpoint_mixed_resultants`, `flat_mixed_order` and
  `constant_amplitude_gcd` may be restated as the computed congruence.
- Never edit a frozen file. If a statement is false as frozen, report it (`URGENT:`); prove the rest.
- Kernel only: nothing from `lean/README.md`, Forbidden. Data comes from a generator in `lean/gen/` recording the
  source sha256; lint it for the hash pitfall. A checked identity must not hold for any data.
- A check that needs more than about 8 GB runs on the cluster: write `MEMORY: CLUSTER CHECK <commit>` with the
  module names in your status line. Memory is not a design constraint (`lean/README.md`).
- Running beside you, each in its own worktree: X112 (the threefolds), X115 (Theorem A, `EightRowsAreFour`). None of
  you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 8-11, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X117` (branch X117), time limit 4 h
from the start your log gives.
