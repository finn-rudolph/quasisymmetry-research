# Lean proof lane X124: the regular leaves' twelve lemmas (R20, K4b continued)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements:** the frozen `RegularSlope`, `RegularBoundedCentre`, `RegularSubwall`, `RegularWallMoving` (light,
`swarm/X98/REVIEW.md`). X113 and then X117 (both merged) reduced them to twelve named `sorry` lemmas in `QS/Proofs/`
(namespace `QS.TStar.RegularChartPoint`); your task is to prove them. Their list, sources and what each needs:
`swarm/X117/result.md`; the proof referee's verdicts (all twelve accepted) and grouping by kind of work:
`swarm/X117/REVIEW.md` §3, in particular §3.4. The earlier review `swarm/X113/REVIEW.md` covers the inherited ones.

**The natural-language proof:** the sources each lemma names (`swarm/X78/`, `swarm/X75/regular_position_prime.md`,
`swarm/M154/subwall.md` and its `lane/`, `swarm/X83/`), `swarm/M176/K4_sheet.md` §§2.4-2.6 and §4 (the raw Frenet row
↔ chart row dictionary). You may use every frozen statement through its `X.proof`, and every merged lemma (X109's
place lemma, X111's `QS/Lib/` and proofs among them its specialization lemma, the checkers with their proved soundness
theorems `Cert*Sound`, `EightRowsAreFour`).

**Order** (the referee's §3.4): first the raw-row ↔ chart-row dictionary, stated once as a lemma (K4 sheet §4: "one
stated lemma, shared with K2"); it serves the four face transfers (`even_polar_remainder`, `other_polar_remainder`,
`slope_trace_face`, `slope_mixed_face`) and then `wall_normal_rows`; then `moving_amplitude_eliminants` (X111's
specialization lemma may give the coprimality over ℚ(b)); then the five congruence charts of `RegularBoundedCentre`;
last `bounded_leading_profile` (X75's "S varies" argument).

**Decisions already taken:**
- The named lemmas are not frozen: you may restate one (smaller, exact) or split it, and say so in result.md. State
  the dictionary so that K2's curve lemmas can use it too, and put it in `QS/Lib/`.
- Never edit a frozen file. If a statement is false as frozen, report it (`URGENT:`); prove the rest. A step you cannot
  close stays a named `sorry` lemma with its exact statement and source, for a proof referee.
- Kernel only: nothing from `lean/README.md`, Forbidden. Data comes from a generator in `lean/gen/` recording the
  source sha256, into `QS/Data/` with register rows; lint it for the hash pitfall. A checked identity must not hold for
  any data.
- A check that needs more than about 8 GB runs on the cluster: write `MEMORY: CLUSTER CHECK <commit>` with the
  module names in your status line. Memory is not a design constraint (`lean/README.md`).
- Running beside you, each in its own worktree: X121 (the surfaces' five lemmas), X122 (`GermCellII`), X123 (the
  hierarchy's two lemmas), and X118's statement referee (an Opus agent, on your cores). None of you writes another's
  files.

**Small proofs:** the proof is the task.

**Setup:** cores 8-11, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X124` (branch X124), time limit 4 h
from the start your log gives.
