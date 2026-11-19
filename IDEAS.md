Last updated 2026-11-19 13:51 by the orchestrator (Claude Opus 5.5)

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
