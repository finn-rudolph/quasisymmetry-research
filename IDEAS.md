Last updated 2026-11-27 17:09 by the process check of round 11 (Claude Opus 5.5)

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
  `rules/ORCH.md`); evaluated at round 10's close: M83's one checkpoint corrected its scope three times and caught no
  wrong lemma; M85 (no checkpoint, effort xhigh, 3 h 45) found the family form; the policy stands, with effort xhigh
  by default (24 Nov) and the orchestrator's mid-lane nudges limited to resources (`rounds/R10/IDEAS.md` G1).

## 3. Decided and implemented (one line each)

- Knowledge base `knowledge/` (index, three topic files, attempts ledger, review log; rewrite, do not append; review
  at every close): `rules/ORCH.md`, "Keeping the files clean", "A round's life".
- Fact graph `knowledge/graph/` in place of STATUS.md (data model after Danus; migrated 20 Nov):
  `knowledge/graph/README.md`.
- Per-round IDEAS.md with a ledger, exploration lanes, RESULTS.md as "what we understand now", a process check at
  every close, one home per fact, cluster-result checks, clerk work by script, prior-art check and brief by one
  fresh agent, model policy: `rules/ORCH.md`, `rules/REFEREE.md`, `rules/CLUSTER.md`.

## 4. Baselines of the process check (`rules/ORCH.md`, "A round's life", item 4)

| Measure | Round 8 | Round 9 | Round 10 | Round 11 |
|---|---|---|---|---|
| lanes at a memory wall | 8 of 22 | not recorded | 3 of 12 locally (M83, M85, X41); rule changed 24 Nov | 0 of 25 locally (one workstation OOM on 25 Nov stopped all five agents; capped since); on the cluster 2 at 380 GB (X43, M93's gate) |
| lane-slot use | 54 % (18 Nov 21:26 to 19 Nov 20:52) | not recorded | not recorded | 68 % held, 38 % running (26 Nov 07:30 to 27 Nov 07:30); whole round 51 %, 26 % |
| briefs that repeated earlier work | 5 of 18 | not recorded | 0 known; 8 checks launched no lane | 0 known; checks found overlap in 4 (M96, M102, M106, X43); 13 of 26 checks launched no lane |
| grade drifts found by the record's review | 4 | 1, plus 1 scope omission (`rounds/R9/RESULTS_REVIEW.md`) | 2 (3 facts; `rounds/R10/RESULTS_REVIEW.md`) | 2 (e78f3c05; 190c9e49, older), plus 5 quotes and 1 scope (`rounds/R11/RESULTS_REVIEW.md`) |
| cluster results in the graph without a check | 5 | 0 (`rounds/R9/RESULTS_REVIEW.md`) | 0; but 3 decisive outcomes left unchecked 1.5 days | 0; decisive outcomes checked within about 1 h (M88, M97) |
| strongest model on non-structural lanes | about half of its lanes (M39, M46, M48, M49) | not recorded | 0 (Fable, Astra only on X41, M75, M83, M85) | about 1 h, the user's choice (X44 assessor, X56 check, X57 ideas); 9 of 12 Codex lane-hours ran gpt-6.2-sol, not Astra |

Each close adds its column. Lane-slot use counts agents of every kind on the four lane blocks; "held" counts a paused
lane's block as used (round 8's way), "running" only running agents (Codex: `swarm/.state/codex_<ID>.log`; Claude:
the usage in `LANES.md`). Read the model a Codex lane ran from its launcher log ("session model"), not from `LANES.md`.
