Last updated 2026-11-24 16:57 by the IDEAS cleanup agent of round 10's close (Claude Opus 5.5)

# Proposal: a shorter top-level `IDEAS.md` (for the user to decide)

The current file (317 lines) is mostly the 20 Nov knowledge-base plan, its independent assessment and the decisions
taken on it, all implemented since. Proposed: keep what is live (the open long-range idea, open governance items, the
process check's baselines); implemented decisions become one line each with a pointer. The full current text stays
in git (`git show 068acae:IDEAS.md`).

## Proposed text (about 45 lines)

```
Last updated <time> by the orchestrator (Claude Opus 5.5)

# Ideas for later

Longer-range and governance ideas that are not part of a round's plan; nothing here is a task until the user picks
it up. Decided policies live in `rules/`; history in git (`git show 068acae:IDEAS.md` for the 20 Nov plan, the
assessment of round 8 and the decisions on it).

## 1. A quantitative version of the nonexistence result (the user, 19 Nov; parked)

- Idea (the user): once nonexistence is proved for analytic B, say quantitatively that a field X away from
  analyticity (Sobolev norms) cannot be quasisymmetric with helicity denominator at most Y.
- Assessment (orchestrator, 19 Nov): for vacuum analyticity costs nothing (B = grad chi is analytic); with pressure
  it enters only in Lemma F_p. No link "regularity defect <-> helicity" is visible (the obstruction sits at a fixed
  stage). The realistic form is quantitative rigidity from an exact certificate 1 = sum a_i g_i: max |g_i| >=
  1 / sum sup |a_i| on bounded jet sets, so an approximately QS field has a small non-symmetric jet. Caveats: tiny
  constants, exact all-parameter certificates needed, only log-stable continuation to the torus; it should reproduce
  the Garren-Boozer scaling.
- When: after exact all-parameter statements exist.

## 2. Governance: open items

- Memory tier between the workstation and the cluster (assessment of 20 Nov, rec. 1): deferred by the user (ideas,
  not memory, are the main limit); local runs may now use the free RAM (`rules/COMMON.md`, Setup). Reopen if lanes
  hit memory walls again.
- G1, long uninterrupted lanes against checkpointed lanes: decided 23 Nov (no time limits, no checkpoints; K74,
  `rules/ORCH.md`); the evaluation at round 10's close: <one line from the process check>
  (`rounds/R10/IDEAS.md` G1).

## 3. Decided and implemented (one line each)

- Knowledge base `knowledge/` (index, three topic files, attempts ledger, review log; rewrite, do not append; review
  at every close): `rules/ORCH.md`, "Keeping the files clean", "A round's life".
- Fact graph `knowledge/graph/` in place of STATUS.md (data model after Danus; migrated 20 Nov):
  `knowledge/graph/README.md`.
- Per-round IDEAS.md with a ledger, exploration lanes, RESULTS.md as "what we understand now", a process check at
  every close, one home per fact, cluster-result checks, clerk work by script, prior-art check and brief by one
  fresh agent, model policy: `rules/ORCH.md`, `rules/REFEREE.md`, `rules/CLUSTER.md`.

## 4. Baselines of the process check (`rules/ORCH.md`, "A round's life", item 4)

| Measure | Round 8 | Round 9 |
|---|---|---|
| lanes at a memory wall | 8 of 22 | not recorded |
| lane-slot use | 54 % (18 Nov 21:26 to 19 Nov 20:52) | not recorded |
| briefs that repeated earlier work | 5 of 18 | not recorded |
| grade drifts found by the record's review | 4 | 1, plus 1 scope omission (`rounds/R9/RESULTS_REVIEW.md`) |
| cluster results in the graph without a check | 5 | 0 (`rounds/R9/RESULTS_REVIEW.md`) |
| strongest model on non-structural lanes | about half of its lanes (M39, M46, M48, M49) | not recorded |
Each close adds its column.
```

## Section by section

| Section of the current file | Proposal | Reason |
|---|---|---|
| Header | kept, shortened | points to git for the history |
| 1. Quantitative version | kept, 22 -> 9 lines | open long-range idea; substance kept |
| 2. The user's question on formats | removed | answered: `knowledge/`, the graph |
| 2. Plan of 20 Nov, items 1-6 | one line (Sec. 3) | implemented; STATUS plan superseded by the graph |
| 2. Assessment: policies 1-6 | removed | evidence behind decisions already taken |
| 2. Inefficiencies a-h of round 8 | removed | their numbers live on as baselines (Sec. 4) |
| 2. Recommendations 1-10 | rec. 1 an open item | 2-8, 10 in the rules; 9 replaced by "no hard limits" |
| 2. Decisions 1-5, a-m | three lines (Sec. 3) | implemented; the rules hold them |
| 2. Round-8 baselines | kept, as a table (Sec. 4) | the process check compares against them |
| 2. "Still to do" 1-3 | removed | done 20 Nov |
| 2. Proposal: knowledge graph | one line (Sec. 3) | implemented 20 Nov; `knowledge/graph/README.md` |
| (new) R10 G1 | one line (Sec. 2) | R10's file moves open governance entries here |

Open for the user: the round-9 values of four baselines were not recorded in a file (only the two in
`rounds/R9/RESULTS_REVIEW.md`); the process check of round 10 needs them, or compares with round 8.
