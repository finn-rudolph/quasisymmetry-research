Last updated 2026-11-20 10:19 by the orchestrator (Claude Opus 5.5)

# Ideas for later

Ideas that are not part of the current round's plan: parked, with the reasoning at the time. Nothing here is a task
until the user picks it up.

## 1. A quantitative version of the nonexistence result (the user, 19 Nov; parked)

**The user's idea.** Analyticity "doesn't mean anything in practice". Once nonexistence is proved for analytic B, make
a quantitative statement, for example: if a field deviates by X from analyticity (measured by Sobolev norms), it cannot
be quasisymmetric with helicity denominator (M/N or N/M) at most Y.

**Assessment (orchestrator, 19 Nov).**
- Where analyticity enters. For vacuum fields it costs nothing: B = grad chi with chi harmonic is real-analytic, so the
  vacuum theorem (Theorem 1 / Theorem A) covers every smooth field. For pressure (Theorem A_p) it is a genuine hypothesis
  (MHS is of mixed type), used in one step only: Lemma F_p turns "all Taylor coefficients of the deviation from
  symmetry vanish at the crossing" into "the deviation vanishes". For C^infinity fields the method gives infinite
  flatness of the deviation at the crossing; for C^k fields, vanishing to order about k (stage L controls about L
  derivatives). With quantitative analyticity (Gevrey bounds, analyticity radius), flatness plus coefficient bounds
  gives vanishing on a ball of controlled size (standard).
- The link "regularity defect <-> helicity denominator" is not visible in the method: the obstruction sits at a fixed
  jet order (stage 10), and the helicity enters at most as a parameter, not through the number of derivatives.
  It would need its own heuristic.
- The realistic quantitative version is quantitative rigidity from the certificates. An exact certificate
  1 = sum a_i g_i (g_i the stage-10 QS conditions) gives, on any bounded set of jets, max_i |g_i| >= 1 / sum sup |a_i|:
  an effective Lojasiewicz inequality. With Taylor's theorem: if ||B||_{C^12} <= K near the crossing and B is QS up to
  a residual eps there, then the non-symmetric part of the jet is at most f(K, eps). That is the physically meaningful
  form (real devices are only approximately QS).
- Caveats: the constants are probably astronomically small (certificate coefficients of hundreds to thousands of bits)
  unless optimised; it needs exact certificates for ALL parameters (today: (ii-b) all g0 != 0; lines; (i) generically);
  the step from the crossing to the whole torus (unique continuation) is only logarithmically stable quantitatively; a
  good theorem should reproduce the known scaling of approximate QS (Garren-Boozer: achievable to second order near the
  axis, failing at third), not only some eps > 0.
- When: after exact all-parameter statements exist (round 9 or later).

## 2. Knowledge base and file formats

Currently agents write their results in NOTES.md, and we have a single KNOWLEDGE.md. 
- I am not sure whether markdown is the most natural file format for agents to write.
- Is our linear KNOWLEDGE.md still appropriate? It certainly doesn't scale arbitrarily. I don't know how agents handle 
  knowledge, but as a human I would find a tree based structure useful. If I think a topic could be loosely relevant to 
  what I am doing, I can dig deeper into this branch and don't have to pollute my context with details of other topics.
- We need to make sure that nothing relevant gets lost, but still keep KNOWLEDGE.md small and focused. This could favor 
  a hierarchical approach to knowledge organization, where KNOWLEDGE.md is an overview and contains pointers to details, 
  which are stored in other files. KNOWLEDGE.md is already at >700 lines, which feels large to me. But maybe it is still
  tiny to an agent. Is this an issue? Is knowledge organization currently a bottleneck (in the sense that either valuable 
  information is lost, or the context of agents is polluted with facts not relevant to their work)?

### Plan (agreed with the user, 20 Nov; the orchestrator)

Measured on 20 Nov: `KNOWLEDGE.md` 839 lines / 72 KB (about 18-20k tokens), 71 entries; a lane reads about 118 KB
before its brief (KNOWLEDGE, STATUS, PROBLEM_STATEMENT, rules, INDEX). 37 entries came from rounds 1-7, 33 from round 8
(two days). No entry was ever removed (32 commits), though the file says to prune; entries grow by appended "Update"
bullets (K57 has four), K41 is superseded (generic validity of (AX)(i) was proved by M46 + M49) and two updates about
K65 / K67 sit misfiled at the top of section C. Round-8 lanes cite 0-6 entries each, prior-art checks 2-9. At least 5
of 19 round-8 briefs repeated earlier work (M44, M45, M53, M60, X37); every prior-art check caught it. The round-8
drafter found four places where `STATUS.md` disagreed with the reviews (Theorems G, G*, M31's slices, near-symmetry
rigidity). So: the format (markdown) is not the problem; the problems are no pruning, low relevance per lane of what
everyone reads, retrieval at brief time, and drift between summary layers (the same facts in many files).

1. STATUS.md structure (decided). One `###` subsection per statement; inside it short bullets, `####` subsections or
   tables with short cells; no giant lines; grade, scope and pointers only, details in the reviews; rewrite, do not
   append. Template `rounds/template/STATUS.md`, policy in `rules/ORCH.md` ("Keeping the files clean"); templates for
   `JOBS.md` and `BULLETIN.md` too. Next: rewrite `rounds/R9/STATUS.md` into this structure (content unchanged), with
   a fresh check that nothing was lost or changed.
2. `knowledge/` directory (decided). `knowledge/INDEX.md`, always read: one line per entry (number, tags, the lesson
   in one sentence, pointer); tool pitfalls that can silently falsify a result stated in full there, since a lane
   does not open a branch it does not suspect. Topic files, read on demand:
   - (AX)-family mathematics (axis statements, stages, exceptional sets, real jets);
   - other mathematics (near-symmetry rigidity, constructions, the general case, one-torus test, closed lines);
   - exact certificates and lifts over Q;
   - Gröbner bases, msolve and the cluster (formulations, charts, weighted orders, censuses);
   - numerics (real points, certification, searches);
   - process (briefs, referees, evidence, git);
   - `archive.md` (superseded entries, each with what superseded it).
   Lessons only, never results. Migration: one Opus agent splits `KNOWLEDGE.md`; a fresh agent checks that every
   lesson is in the new files or archived with a reason; then `rules/COMMON.md`, `LANE.md`, `REFEREE.md` and `INDEX.md`
   point to `knowledge/INDEX.md`. The migration doubles as the knowledge review of round 8 (item 5).
3. Briefs name the entries a lane must read in full (proposed): the prior-art check, which already searches for them,
   lists them in `PRIOR_ART.md`, and `MISSION.md` gets a line "Required reading".
4. Rewrite, do not append (decided): an entry states the current lesson; history is in git; superseded entries go to
   the archive.
5. Knowledge review at every round's close (decided; `rules/ORCH.md`, "A round's life"): Opus xhigh agents with fresh
   context check the knowledge base against its sources, deduplicate it, clean it up and keep only what is still
   relevant; the orchestrator checks that no live lesson was lost.
6. Check after round 9: do briefs still repeat earlier work (prior-art findings), how much of the always-read layer
   do lanes use (citations), did STATUS drift from the reviews (the next RESULTS review).

An independent assessment of these policies and of round 8's process follows below (Opus xhigh, 20 Nov).
