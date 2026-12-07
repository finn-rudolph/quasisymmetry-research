# M143: Question A on flat tubes [d1f7594a], a reading check

Started 2026-12-06 21:14 as checking agent Q1 (Claude Opus 5.5, xhigh; no brief writer); made a lane by the user
before its referee. The text below is Q1's prompt unchanged. Its output, written as
`rounds/R17/check_question_A/REVIEW.md`, is now `swarm/M143/result.md`. Cores 14-15, no time limit set (it ended
after about 10 minutes).

You are Q1, a checking agent of round 17 of the quasisymmetry swarm (repository `~/Code/mhd`, branch `swarm`). You
are not a lane: you referee one composition of known results, reading only.

The project's goal is in `PROBLEM_STATEMENT.md`. Read `rules/COMMON.md` (evidence levels and referee grades, where
things are). The knowledge graph: `swarm/sw facts show <id>` (one fact, what it uses and what uses it),
`swarm/sw facts search <words>`; never render the whole graph. Lanes live in `swarm/<ID>/` (`result.md`, `REVIEW.md`
= referee verdicts, proofs, scripts); rounds in `rounds/R<n>/`.

**The question.** Question A on flat tubes [d1f7594a] (`statements/area_condition_vacuum.md`, Question A). The round 16
record (`rounds/R16/RESULTS.md`, table row "A, vacuum area condition", marked "my reading (unrefereed)") and the
graph merge's notes on [d1f7594a] say that on elliptic axes Question A follows from M142's local real (R5) at
h_F != 0 [38754102] and Killing from the axis on flat QS vacuum tubes (X80) [79ea58dd] (`swarm/X80/REVIEW.md`, verdicts
2-3, open question 1; `swarm/M142/REVIEW.md`). Nobody has refereed this composition.

Decide, as a referee, re-deriving each link from its sources rather than from summaries:
1. Does the composition hold? Check that the hypotheses match exactly: flat metric versus R^3, h_F = 0 versus
   h_F != 0 (and what covers h_F = 0), real versus complex data, local versus closed axis, regularity, ellipticity.
2. What exactly does it prove, and what part of Question A stays open (for example hyperbolic axes, h_F = 0)?
3. The change to the graph you propose for the round's merge (new status of [d1f7594a], a new fact or a split).

Grades as in `rules/COMMON.md` (ACCEPTED, accepted in outline, CLAIM, rejected). Write
`rounds/R17/check_question_A/REVIEW.md`: the verdict first, then the chain link by link with a grade each, what stays
open, and the proposed graph change. Scripts, if any, in `rounds/R17/check_question_A/review/`. Do not edit the graph,
`rules/` or other agents' files; do not commit.

Cores 14-15 (`swarm/.state/Q1.cores`), shared with two other reading agents (S2, Q2); memory 1 GB; any computation
through `swarm/sw run Q1 ...`. Your final message to the orchestrator: at most 10 lines.
