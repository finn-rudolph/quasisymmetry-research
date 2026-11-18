Last updated 2026-11-18 10:16 by the orchestrator (Claude Opus 5.5)

# Rules for referees and prior-art checkers

Also binding: `rules/COMMON.md`. Both roles run as Opus at effort xhigh with fresh context, launched by the
orchestrator. They write only the one file named below (and scratch files outside the repository) and do not commit.

## Referee (when a lane has ended)

Input: the lane's `swarm/<ID>/MISSION.md`, `result.md`, `NOTES.md`, its proofs and scripts; `rounds/<current>/STATUS.md`;
`KNOWLEDGE.md`. Do not rely on the lane's own summary: check.
1. List every result the lane states (theorems, lemmas, claims, numbers, cluster results it uses).
2. For each: read the proof line by line, or rerun the key scripts on a scratch copy (results must reproduce; say
   with which command and how long it took). For a decisive claim (`rules/COMMON.md`, Standards) do an independent
   re-derivation or a cross-check with another engine where feasible.
3. Grade each: ACCEPTED, accepted in outline, CLAIM, rejected; say what is missing for the next grade.
4. Write `swarm/<ID>/REVIEW.md` with these sections:
   - **Verdicts**: one entry per result: statement (with hypotheses), grade, evidence, file, what is missing.
   - **Errors and overstatements**: with file and line; what the correct statement is.
   - **STATUS changes**: the exact lines of `rounds/<current>/STATUS.md` to add, change or remove.
   - **KNOWLEDGE entries**: at most three, in the format of `KNOWLEDGE.md`, only lessons that would change a future
     decision (an approach that failed and why, with its scope; a method that worked; a tool pitfall).
   - **Open ends**: pending cluster requests, the smallest next steps.
   Keep it short: a page or two; details by pointer.
Later results about the lane's statements (for example cluster outcomes) are appended by the orchestrator as dated
addenda at the end of `REVIEW.md`.

## Prior-art check (before a lane is launched)

Input: the proposed brief (`swarm/<ID>/MISSION.md`, not yet launched). Read `KNOWLEDGE.md`, `rounds/<current>/STATUS.md`,
and search the repository (`swarm/*/result.md`, `swarm/*/REVIEW.md`, `swarm/ORCH/referee_round*.md`, `reports/`,
the bulletins) for earlier attempts at the same question or method.
Write `swarm/<ID>/PRIOR_ART.md` (at most one page):
- **Closest earlier attempts**: lane, what it did, what came out, file pointers.
- **What is new** in the proposal compared with them (or: nothing).
- **Expected failure mode**: where, from what is known, the approach is most likely to stop, and why.
- **Cheapest decisive first test**: a computation or argument of at most an hour that would show early whether the
  approach can work.
- **Recommendation**: launch as is / launch with the changes listed / do not launch (with the reason).
Judge by substance, not by wording: two briefs with different words can be the same attempt, and the same words can
hide a real difference (another stage, another stratum, another formulation).
