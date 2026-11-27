Last updated 2026-11-26 20:47 by the orchestrator (Claude Opus 5.5)

# X44: the strategy assessor of round 11 (Astra; the user, 26 Nov)

You are X44, an **independent strategy assessor**, not a lane with a target. The user asked for a reassessment of
the project's strategy after 26 Nov, in the role round 10's strategy assessor had (`rounds/R10/STRATEGY_i.md`, 23 Nov,
written by Fable, unrefereed). You run as a Codex session (Astra, gpt-6.2-astra, effort xhigh) through
`swarm/ORCH/codex_lane.sh`. The rules apply to you as to a lane (`rules/COMMON.md`; `rules/LANE.md` for files, syncs
and the end), with the differences below.

## What to write

`rounds/R11/STRATEGY.md`: a step back, in the form of `rounds/R10/STRATEGY_i.md`, that a physicist and the
orchestrator can act on. Then `swarm/X44/result.md`: five to ten lines pointing to it (the launcher stops when this
file exists). Scripts and logs of any small test go into `rounds/R11/strategy/`.

## The questions

1. **Where the Goal stands** (fact 8ecf4f4c; `PROBLEM_STATEMENT.md`). For each main implication in the graph
   (`swarm/sw facts render --index`, section "Main implications": Theorem 1 c288533e with its container forms 30948700
   and 4fdfb117; Theorem A0 881d8f5d; Theorem A_p 190c9e49; Theorem B 0aaac2d6; Theorem G 6493f896; Theorem G*
   d9e8e3c6; the near-symmetry rigidity entries): which hypotheses are open, at which evidence level the best partial
   results stand (proved, exact, CLAIM mod p at one or two primes, census, heuristic), and the cheapest decisive next
   step for each. Say which theorem, if completed, would do most for the Goal.
2. **Theorem 1 over Q.** As of 26 Nov evening, (AX)(i) at stage 11 holds mod 65521 and 65519 on its whole domain g0 s0
   != 0 (facts 0ff527cf, d8c90967; CLAIM, cluster-result checked; two controls still on the cluster) and the (ii-a)
   first target f55883cb is decided mod both primes piece by piece (X43's prior-art check, `swarm/X43/PRIOR_ART.md`).
   What is missing is characteristic 0. Rank the routes with honest odds and prices:
   - M93's one-prime lift of the three-parameter UNIT (`swarm/M93/PRIOR_ART.md`, about 5 %; its cluster gate is
     running: one unit of order 3 closed in 74 s, the others ran out of memory at 128G and run again at 380G with
     guard-weighted twins; `rounds/R11/JOBS.md` M93/GATE rows);
   - X43's plane programme for (ii-a) (Astra lane, phase 1, paused for cluster answers; about 10-20 %);
   - I92 (Z_0 over Q through the finite sets V, P), I98 (a p-adic reading at the g0-edge), I67;
   - routes ruled out today: the container curve E_T (X42, I97: walled by degree), E_A (M92, X43);
   - anything else you see.
3. **What changed since round 10's note.** Its Sec. 4 priced Route D at about 200 days; W11ALL took 14-28 h per prime.
   The stratified Cramer rules (6cde18ab, 634ee970, 53994033, 2755f7f2) explain stage 10 structurally; the lifting
   lemmas (cec55bc5, 2e47fe33, 0ccb5a02, 0a191581) are proved; guard weights cut plane runs 2-20x (K70, M104,
   f254848b; M105 running). Say which of round 10's verdicts (its Sec. 0-5, the "Stop doing" list) still hold.
4. **The other theorems' hypotheses.** Which became cheap with today's tools: (AX0) (Z_0 98b7cf3a, 319e2825; the I96
   check M106 is running), (AX_p) (M100's count 028c727c: stage 11, margins 6 and 8), (AXG), (A*_L)? Price the
   cheapest decisive step for each.
5. **Recommendation:** the next lanes (at most 4 at a time, the user's rule), each with its question, kind, model and
   expected price; and a short "stop doing" list.

## Sources (read selectively; the graph is the authority for statements and grades)

- `knowledge/INDEX.md`, `knowledge/attempts.md`, `swarm/sw facts render --index` and `show <id>`.
- `rounds/R10/STRATEGY_i.md` (the note you update), `rounds/R10/container_theorem.md`.
- `rounds/R11/LANES.md` (every lane and check of round 11 with its outcome), `rounds/R11/IDEAS.md`,
  `rounds/R11/JOBS.md`, `rounds/R11/BULLETIN.md`.
- The lanes' `result.md` and `REVIEW.md` you need (`swarm/M*/`, `swarm/X*/`).

## Standards and limits

- Evidence words as in `rules/COMMON.md`. Cite facts by id, lessons by K.., ideas by I.., ledger entries by U...
  Separate what is established from your judgement; give odds as judgements, with their reason.
- Small tests are allowed when they decide a point of the assessment (at most about an hour each, cores 4-7, every
  computation through `swarm/sw run X44 ...`; at most two heavy processes at a time, the workstation has 15 GB and is
  shared). Mark them **[checked]** with their level (mod p, one engine, unrefereed: CLAIM). No cluster jobs; if one
  would decide a point, specify it in the note for the orchestrator.
- Do not edit `knowledge/`, `knowledge/graph/`, `rounds/R11/IDEAS.md`, `JOBS.md`, `LANES.md`, `rules/` or other
  agents' directories. New ideas go into a section of the note; the orchestrator moves them.
- Never touch `reports/notes.md`. Never write cluster user names, cluster home paths or e-mail addresses. Times from
  `date`.
- Commit with `swarm/sw sync X44 INFO "..."` at the end (it commits `swarm/X44/`; for `rounds/R11/STRATEGY.md` and
  `rounds/R11/strategy/` leave them uncommitted, the orchestrator commits them after reading).
