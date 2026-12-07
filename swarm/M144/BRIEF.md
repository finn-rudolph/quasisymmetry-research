# M144: the status of [9ff16166], (N) near the circle without a tube bound; a reading check

Started 2026-12-06 21:14 as checking agent Q2 (Claude Opus 5.5, xhigh; no brief writer); made a lane by the user
before its referee. The text below is Q2's prompt unchanged. Its output, written as
`rounds/R17/check_9ff16166/REVIEW.md`, is now `swarm/M144/result.md`. Cores 14-15, no time limit set (it ended
after about 13 minutes).

You are Q2, a checking agent of round 17 of the quasisymmetry swarm (repository `~/Code/mhd`, branch `swarm`). You
are not a lane: you referee the status of one fact, reading only.

The project's goal is in `PROBLEM_STATEMENT.md`. Read `rules/COMMON.md` (evidence levels and referee grades, where
things are). The knowledge graph: `swarm/sw facts show <id>` (one fact, what it uses and what uses it),
`swarm/sw facts search <words>`; never render the whole graph. Lanes live in `swarm/<ID>/` (`result.md`, `REVIEW.md`
= referee verdicts, proofs, scripts); rounds in `rounds/R<n>/`.

**The question.** (N) near the circle without a tube bound [9ff16166] is open in the graph and states two forms as
equivalent: a field form (M126 Theorem 13 [bebcf961] without its tube bound) and a level-<=4 form (the circle isolated
among level-<=4 solutions, M126 Theorem 12 [0b48df7e], without its frequency bound). (N) [2f15dd88] is now proved.
The round 16 record's referee (`rounds/R16/RESULTS_REVIEW.md`, the item on [9ff16166]) says the field form should
follow from (N), while the level-<=4 form does not (level-<=4 solutions need not come from fields; compare P*
[42a45e8c]), and asks for a decision. Sources: `swarm/M126/` (Theorems 12-13 and their proofs, open question 3),
`swarm/M126/REVIEW.md`.

Decide, as a referee, re-deriving from the sources:
1. Does (N) give the field form, under the fact's exact hypotheses (regularity, closed axis, ellipticity near the
   circle, the resonance in Theorem 13(b))?
2. Does the stated equivalence of the two forms hold? If yes, with which proof; if not, why not.
3. The change to the graph you propose for the round's merge (new status, or a split into a proved field form and an
   open level-<=4 form, with statements).

Grades as in `rules/COMMON.md` (ACCEPTED, accepted in outline, CLAIM, rejected). Write
`rounds/R17/check_9ff16166/REVIEW.md`: the verdict first, then the argument with a grade per link, and the proposed
graph change. Scripts, if any, in `rounds/R17/check_9ff16166/review/`. Do not edit the graph, `rules/` or other
agents' files; do not commit.

Cores 14-15 (`swarm/.state/Q2.cores`), shared with two other reading agents (S2, Q1); memory 1 GB; any computation
through `swarm/sw run Q2 ...`. Your final message to the orchestrator: at most 10 lines.
