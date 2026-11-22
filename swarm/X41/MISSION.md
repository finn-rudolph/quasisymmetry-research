Last updated 2026-11-22 11:25 by the brief writer of X41 (Claude Opus 5.5)

# X41: the symmetric family as the boundary of (AX)(i) at s0 = 0: resonant backgrounds and the tangent cone (I3)

You are lane X41 (Codex). Rules: `rules/COMMON.md`, `rules/LANE.md`.

Model: Astra (`gpt-6-astra`, effort ultra). Cores 12-15 (`swarm/.state/X41.cores`), 3 GB per process; `SW_MEM_GB` up
to 6 for one run at a time when a run needs it (free memory on the workstation is short: prefer 3 GB). Kind:
**exploration lane**. There is no required result. `result.md` records what you tried, what you observed and what you
suggest, with evidence words, and has a section **"What this says about the structure"**.

The aim of round 10, in the user's terms: understanding first, aimed at the bottleneck of Theorem 1, (AX)(i) on the
exceptional set Z of generic validity (fact fc3ae9bc) inside the elliptic region D_ell (fact 6394de0d). There is no
known structural route (K71). Small exact computations that test a structural claim are welcome; campaigns are not.

Read `PRIOR_ART.md` first. Its first test changed the question, and this brief is built on what it measured.

## Working style

- Think as long as the problem needs; there is no fixed time limit. Do not stop at a first pass.
- Create `NOTES.md` at once, with a status line at its top. Write your ideas and results into it repeatedly, as they
  come: each idea with your reasons for and against, each computation with its file and evidence word. A successor
  must be able to continue from `MISSION.md` and `NOTES.md` alone.
- Run `swarm/sw sync X41 <TAG> "<one line>"` after each notable idea or result.
- The sub-questions below are a map, not a checklist. Follow a better lead when you see one and say why in `NOTES.md`.

## The question

As agreed by the orchestrator and the user (I3 of `rounds/R10/IDEAS.md`, from `rounds/R8/panel/answer_opus.md`
Sec. 5): in the adapted variables (M31 `theorem.md` 1.1) the symmetric jets form the linear space
L = {s0 = s_j = nr_j = ni_j = 0}, a_n free (M27 Fact 1). With s0 an unknown, (i) and (ii) are one system. Let J be the
linear part of the stage-L conditions in x = (s0, s_j, nr_j, ni_j) along L, a matrix over Q[h0, g0, a_n]. Where J is
injective no non-symmetric stage-L jet is near L. Z contains s0 = 0, so this studies the part of Z near the symmetric
family: which jets with s0 != 0 can approach L, at which stage that is excluded, and by what mechanism.

**How the prior-art check re-posed it** (`PRIOR_ART.md`, items 1-5; all CLAIM: mod 65521 / 65519, at (h0, g0) = (3, 5),
(1, 6), (-2, 7) and on special lines, one engine):
- J has full column rank at generic points of L from stage 9 on (M42's check, reproduced exactly over Q).
- Without the column s0, J is injective at EVERY a (stages 9, 10, 11): every kernel vector has v_s0 != 0. So define
  Sigma_L = {(h0, g0, a) : J has a kernel vector with v_s0 = 1}; this also removes the top-level tails at h0 = 0.
- Sigma_9 over each tested (h0, g0): a curve of degree 7 in (a2..a5) times the free a6-line. Sigma_10: 9 points in
  (a2..a6) times the free a7-line ("resonant backgrounds"). Sigma_11: empty at every tested point, so its projection
  Gamma_11 to the (h0, g0)-plane is a proper subset (not yet computed; a direct elimination on the line h0 = 1 ran out
  of 3 GB). A census found Sigma_11 empty over every point of F_31^2 with g0 != 0 (h0 = 0 included) and non-empty at
  only 2 of the 1332 points of F_37^2, the sign pair (1, 19), (-1, -19) (`PRIOR_ART.md` item 3; the same census at
  stage 10 hits every point): Gamma_11 looks like a finite set of (h0, g0).
- Hence the panel's deliverable "no non-symmetric stage-10 jet near L for (h0, g0) outside Sigma" does not exist at
  first order: Sigma_10 lies over every (h0, g0). At first order the local statement first holds at stage 11, which
  Theorem 1 accepts (any finite stage per parameter point, fact 71997388).
- At the four F_p-rational points of Sigma_10 over (1, 6) mod 65521 (a7 random) the kernel is 1-dimensional,
  [J | D_a J v] has rank 18 + 5 (Sigma is cut transversally by five conditions), D_(h0,g0) J v adds nothing, and the
  quadratic term Q(v, v) is outside that span: a branch with a - a* = O(t), x = t v + O(t^2) is obstructed at order
  t^2. Scalings along Sigma (a - a* ~ t^(1/2) in the a7- and (h0, g0)-directions) were not tested.
- Generic validity already implies: for (h0, g0) off a proper non-explicit closed set no stage-10 branch leaves L
  with (h0, g0) fixed (a branch over a fixed (h0, g0) would put almost all of the vertical line over (h0, g0) into the
  stage-10 exceptional set). Branches along which (h0, g0) move are not excluded by it.
- The question's promise to explain why stage 10 decides first (U2) is dropped: near L first order decides at stage
  11, and stage 9 already has full generic rank. The near-L stage pattern (a curve of resonances at 9, nine points at
  10, none at 11) is a question of its own.

**Scope, stated so that no local result is over-read.** A statement near L can address only the germ of Z' (the part of
Z over s0 != 0) at the plane s0 = 0 reached by jets that converge to finite points of L. It says nothing about the
interior of D_ell, about stage-9 sheets that converge to the 338 non-symmetric (ii-a) jets at s0 = 0, or about sheets
that escape to infinity (in a or elsewhere) as s0 -> 0. A failure, in contrast, would be global and explicit: a branch
leaving L gives a curve (or a vertical line) of stage-L failures ending on s0 = 0, inside D_ell's closure where
g0 (g0 - 4h0) > 0. Write every claim with its scope.

## Sub-questions (a map)

1. **The resonance conditions, exactly (start here).** Make Sigma_9 and Sigma_10 exact over Q(h0, g0): the 3
   (stage 9) and 5 (stage 10) conditions on the symmetric background (a2..a5, a2..a6) under which the s0-column falls
   into the span of the others. Use the structure (`swarm/M42/linL.py`, `prior/jL.py`: the new top columns of each
   stage have a-free coefficients in Q[h0, g0]; eliminate them first, fraction-free, recording every pivot as a
   guard), not a blind elimination. Questions:
   - What are the conditions as functions of the background? Are they the five functionals of M63 (fact f306189d)
     linearised in s0 along L, or the s0-derivatives of the stage-9 functions? Why 3 at stage 9 and 5 at stage 10?
   - Lemma F's indicial table at j = 0, 1 (M27 `theorem.md` Sec. 2): for j >= 2 the factors are universal; at j = 0, 1
     the block depends on the background and degenerates on Sigma. Write the j = 0, 1 rows (levels 1, 3, 5, at
     stages 9 and 10) in Lemma F's form and say what replaces the indicial factors.
   - What are the nine resonant backgrounds at stage 10? Do they have a meaning as symmetric fields (the free
     function a(X) of M27 Fact 1), and are any of them real for (h0, g0) in g0 (g0 - 4h0) > 0?
2. **The first-order local theorem at stage 11.** Compute Gamma_11 (the projection of Sigma_11 to the (h0, g0)-plane)
   exactly, or a proper explicit curve containing it, and prove: for (h0, g0) off Gamma_11 and the guards, J_11 is
   injective at every point of L, so every stage-11 jet close enough to L is symmetric. The census suggests Gamma_11
   is finite: look for the reason (a combination of the residual conditions free of the a's, or a triangular
   structure in the a's), find its points over Q-bar (do the census hits at p = 37 lift?), and say what happens over
   them (second order, or stage 12). Give the statement with its
   exact hypotheses (h0 = 0 tails, guards, non-uniformity as |a| -> infinity) and its case table (K33). Then: the
   behaviour as |a| -> infinity along L (a weighted compactification of the a-space; the a-free top coefficients
   suggest weights), so that "near L" can be made uniform or the escape along L described.
3. **Stage 10 at the resonant backgrounds: higher order.** The Newton polygon (Lyapunov-Schmidt reduction with the
   1-dimensional kernel) along Sigma_10, with (h0, g0) fixed and with (h0, g0) moving: the order-t^2 obstruction found
   by the check is one scalar function on Sigma_10 (the component of Q(v, v) outside the span); where it vanishes
   (expected: isolated a7 at fixed (h0, g0), a curve when (h0, g0) move), go to the next order with a - a* ~ t^(1/2)
   along Sigma. Outcome either an exact local statement at stage 10 off an explicit set of (h0, g0), or explicit
   branches of non-symmetric stage-10 jets leaving L (then: where do they go, are they real, does stage 11 exclude
   them?). Compare with what generic validity forces (above).
4. **The near-L stage pattern (U2, U12 near L).** Why first order degenerates on a curve at stage 9, at nine points at
   stage 10 and nowhere at stage 11. At stage 9, do the 536 stage-9 sheets of (i) reach L as s0 -> 0 (necessarily at
   points of Sigma_9), and how many? The blow-up chart x = s0 xi turns the stage-L system at s0 = 0 into exactly the
   system defining Sigma_L, so the sheets that reach L are the strict transform at s0 = 0. The direct saturation at
   (1, 6) did not fit in 3 GB (`PRIOR_ART.md` item 5); try the strict transform near Sigma_9, or one 6 GB run.
5. **Links (only where they fall out).** U15 (M65's real curves of H reach s -> 0: are their limit jets on L, at
   Sigma_9, or at the 338 (ii-a) jets?); I27 (closure at the singular fibre s0 = 0, whose excess component is L);
   the (ii-a) first target (sheets that reach the 338 jets are excluded near s0 = 0 by it, by continuity).
   Item 4 and these links overlap the stage-9 cover geometry studied by M68 and the s0 = 0 part of I27: read
   `swarm/M68/` (its `PRIOR_ART.md`, `MISSION.md`, `NOTES.md` when they exist) before item 4 and do not duplicate it.

Not in this lane: cluster runs; plane or line campaigns on CORE10 (K63); censuses beyond the small ones that test a
claim of items 1-3.

## What is known (pointers; read the files, this is a map)

- **The variables and the exporter.** M31 `theorem.md` Sec. 1 (adapted variables, Fact E, sizes), `swarm/M31/qexp.py`
  (`QEng(L, h0, g0, s0)`; numeric (h0, g0) is much cheaper at L = 11). M27 `theorem.md` Sec. 1 (the variables (m, a, s),
  Fact 1: the symmetric family with a(X) free) and Sec. 4 (at s0 = 0 the stage-10 ideal is the linear ideal).
- **Lemma F** (M27 `theorem.md` Sec. 2; fact behind Theorem 1): the linearisation about the symmetric family for
  j >= 2, its indicial table, Remark 1 (j = 0, 1 need level 5), the scripts `swarm/M27/fx1`-`fx7`.
- **M42's touch** (`swarm/M42/PRIOR_ART.md` check 3 and correction 6; `linL.py`; `result.md` item 4).
- **The stage-10 structure at invariant jets**: M63 (facts d23b8cb5, 584ee5f0, f306189d: rank 7, cokernel 5, five
  functionals; the s = 0 case with Omega_0), X39 (facts eaaacfba, 7ba570a5), M64 (facts d3987f71, 892a2711: gauge,
  syzygy, dictionary; `result.md` Sec. 3 items 3, 5, 6 on s0 = 0: a-columns vanish, the stage-8 function, Omega_0 and
  M52's N17; Sec. 6: the count model, "symmetric jets are an excess component of every stage").
- **Generic validity and the closure at infinity**: facts fc3ae9bc, 322e3b60; `swarm/M42/theorem.md`,
  `swarm/M46/theorem.md` (Lemma E: leading systems at infinity, the model for a closure analysis), K53, K56.
- **Closure off the crossing**: X40 (fact e6dbe69f, K72): bounded limits, Smith torsion, "test singular fibres by a
  local deformation analysis, a failed Jacobian test is no exclusion".
- **The prior check's tools** (`prior/`): `jL.py` (J over Q, stored as `runs/J_L<L>.json.gz`), `jrank.py`, `sigma.py`
  (Sigma over one (h0, g0) by msolve), `ms2sing.py` (Singular: dimension, degree, minimal primes), `sigline.py`
  (projection to a line; ran out of memory), `second.py` (order-t^2 test at a point of Sigma), `closure.py` (s0-saturation;
  ran out of memory), `sigcensus.py`. They write `.ms` files into `prior/runs/`; in your runs write such files to the
  session scratch or your own `runs/` and do not keep them (regenerable, often large).

## What is wanted

- Answers to the sub-questions at whatever depth they allow, with evidence words, in `NOTES.md` as you go and in
  `result.md` at the end.
- In `result.md`, the section "What this says about the structure" (graded: proved / exact / CLAIM / heuristic): what
  the resonance conditions are and mean; the stage pattern near L; whether the symmetric family is reached by
  non-symmetric jets at stages 9, 10, 11 and where; the exact statements you could prove, each with its scope against
  Z ∩ D_ell.
- Suggestions: next routes, new ideas, unexplained regularities (for the round's `IDEAS.md` and its ledger), other
  uses of your tools.

## What we learn

- **If it works.** An exact statement over Q: no non-symmetric stage-11 jet near L for (h0, g0) off an explicit
  (apparently finite) set Gamma_11 (and, from item 3, the same at stage 10 off an explicit set, or not); the j = 0, 1 rows of Lemma F's table
  as an explicit resonance condition on the symmetric background; and the stage pattern near L. For (i) on Z ∩ D_ell
  this removes one way Z could reach the boundary plane s0 = 0 (through L), nothing more.
- **If it fails.** Explicit branches of non-symmetric jets leaving L at resonant backgrounds: an explicit curve of
  stage-10 (or stage-11) failures ending on s0 = 0, which shows where (i) is closest to failing and gives a target
  list (reality, D_ell, the next stage) for later lanes.

## Standards

- Evidence words of `rules/COMMON.md`. One parameter point mod p is a CLAIM about that point; samples never speak for
  all parameters (K20). A statement "for all (h0, g0) off Gamma" needs (h0, g0) symbolic (or an argument) and every
  pivot recorded as a guard (K19, K58).
- A claim that would change a fact of the knowledge graph needs a second, independently written engine (for example
  e50, `qslib/engines/pcross.py`, or M27's `fx` scripts for the linearisation) or a hand proof a referee can follow
  (K57). At least the rank statements of items 1-2 should be rechecked with a second exporter at one point.
- Keep "near L" and "for all jets" apart in every statement, and "explains" and "decides" apart. Give every reduction
  its case table and implication directions (K33).
- Tool pitfalls: `knowledge/INDEX.md` (lint every msolve input with `python -m qslib.msolve lint`; `-e` output read with
  `elimination_ideal()`; msolve under `ulimit -v` needs `OMP_NUM_THREADS`, which `swarm/sw run` sets; Singular reading
  errors; kill only your own processes, by PID). Mod-p kernel tests with a random normalisation can miss kernels lying
  in its hyperplane (probability about degree / p): repeat with a second normalisation or prime before relying on one.

## Limits and stop criterion

- No cluster. One heavy process at a time on cores 12-15; 3 GB, or 6 GB for a single run when needed (say so in
  `NOTES.md`). Write only inside `swarm/X41/`. Logs `.txt`, nothing over 2 MB.
- Stop when the sub-questions are explored as far as you can take them, or when your context is nearly used. Then
  write `result.md` and sync with a final line.

## Required reading

- `PRIOR_ART.md` (this lane) and the scripts and logs in `prior/`.
- `rounds/R8/panel/answer_opus.md` Sec. 5; `swarm/M42/PRIOR_ART.md`; `swarm/M27/theorem.md` Sec. 1-4;
  `swarm/M31/theorem.md` Sec. 1; `swarm/M64/result.md` Sec. 3 and 6; `swarm/M63/result.md` Sec. 1-5.
- Facts (`swarm/sw facts show <id>`): fc3ae9bc, 6394de0d, 71997388, 73f54d5f, f306189d, 892a2711, e6dbe69f.
- `knowledge/INDEX.md` and the entries K7, K9, K20, K33, K45, K57, K63, K71, K72 in full; `knowledge/attempts.md`,
  section (AX)(i).
- `rounds/R10/IDEAS.md`: I3, I27, U2, U12, U15.
