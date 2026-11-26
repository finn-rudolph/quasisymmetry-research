Last updated 2026-11-26 14:24 by the prior-art checker of M103 (Claude Opus 5.5)

# M103 brief: the Cramer rule on the wall g = 0 (R11 I85, U37)

**Recommendation: no lane.** The prior-art check answered the question with its first test (`PRIOR_ART.md`, Answer and
Sec. 4). This file says so, gives the short referee's brief, and sketches the one follow-up that the user may want.

## The question (orchestrator and user, 26 Nov)

1. What is the Cramer rule on g = 0, and is it proved?
2. What does it localise Z_0 to, and does that explain the census and M97's `[1]`?
3. Is U37 (q + 4hs small at some (AX0) jets) explained by it?

## What the check found (pointers, not restated)

1. **The rule.** At every (AX0) stage-9 jet with h s != 0: w S (1, -1)^T = L F, with w = q + 4hs = -2 e3_3. This is
   M96's identity (6cde18ab) with g = 0. F4 stays and F5 is absent.
   - The proof is M96's Theorem 1, with three inputs re-checked at g = 0. Two are exact on the Q-model
     (`prior/g0_columns.txt`); the c >= 2 step rests on 584ee5f0 and on M97's identities.
   - Point tests: 25 orbits at p = 101, 103, 109, 65521, six of them on V (CLAIM).
   - Two premises of the question were wrong and do not matter: "[x^5 z] joins the left kernel", and "I83's chart is
     needed".
2. **The localisation.** Z_0 ⊂ V ∪ P: V = {e3_3 = 0} is finite on the curve; P = {(1, -1) in Pi} is expected empty.
   - On V ∪ P, L F = 0, so Z_0 is two conditions on a finite set. That is why the `[1]` was to be expected (a count,
     not a proof).
   - Z_0 is `[1]` at two primes anyway (M97, CLAIM).
3. **U37.** At class-1 ends S along the arc tends to S(y0 + t k1), t = -30 c'/kappa_6, not to S(y0). The ends are of
   two kinds:
   - (1, -1) in ker S(y0 + t k1): 52560-, 29225+;
   - y0 in V, with v -> 0 like g: 50437-, 73837-. These are M97's q + 4hs ~ 1e-5.
   Numerical. "q + 4hs -> 0 on the curve" is refuted.

## The short referee (Opus, fresh context, `rules/REFEREE.md`; about two hours; cores of the orchestrator's choice)

Read `PRIOR_ART.md` and `prior/`, then:
1. **Lemma 2 at g = 0, with k0.** Rerun `prior/g0_columns.py` (exact, seconds) and read the lemma from it. Candidate:
   a note on 75e0c575.
2. **Theorem 1 at g = 0.** Read the proof (PRIOR_ART Answer item 1 against `swarm/M96/theorem.md` Sec. 3). Check the
   c >= 2 step independently if you can, for example with the M96 referee's `review/ref_identity.py` adapted to
   g = 0 at one point. Candidate: a new fact "Cramer rule on the wall g = 0" with the corollary Z_0 ⊂ V ∪ P (exact
   if the proof stands; CLAIM for the point tests, one engine).
3. Rerun `prior/g0_cramer.py` at two or three points, including one of V (minutes).
4. **U37.** Rerun `prior/u37_k1.py` on one end of each kind (about 5 min) and grade Answer item 3. Candidate: a note
   on b5b9aa4b (numerical).
5. **Ideas file.** Proposed for `rounds/R11/IDEAS.md`: I85 "answered", U37 "explained (numerical)", both not to be
   carried over, pointing to `swarm/M103/PRIOR_ART.md`.

Standards: `rules/COMMON.md`. One engine for the point tests: say so. Kill only your own processes. No cluster job is
needed.

## The follow-up the user may want (not recommended now; the user's choice)

**Z_0 in characteristic 0 through V ∪ P** (PRIOR_ART Sec. 6, the idea).
- **Kind:** a target lane, on Opus.
  - Deliverable: either Z_0 over Q on h s kappa_6 != 0, by showing that F has no zero on V and that P misses Z_0, or
    the measured size of V and P that rules this route out.
  - Stop criterion: the deliverable, or V's degree measured and the step over Q priced as too heavy.
- **What we learn if it works:** (AX0)(i) at stage 10 on h s g_1 != 0 exactly in M40's model (M97's implication,
  unrefereed). That is an input of Theorem A0 (ea4faafd) that the two-parameter plane route cannot reach (M97
  result Sec. 7 item 4).
- **If it fails:** the size of V and P, and the rule as the reason for Z_0 mod p.
- **First step (cluster, about an hour):** run "core + e3_3 = 0 + guards" at 65521 in M97's weighted x2 form, which
  gives deg V. Then P: an odd core of M40's model at g = 0.
- **Risk:** K23. Thousands of points with large coefficients would make the step over Q as heavy as the plane.
- **Required reading** if launched: PRIOR_ART Sec. 5, plus `swarm/M97/cluster/README.md` (Z0W) and K23, K63, K67,
  K70, K84.
