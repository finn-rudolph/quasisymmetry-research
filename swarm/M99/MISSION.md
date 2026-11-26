Last updated 2026-11-26 10:25 by the prior-art check of M99 (Claude Opus 5.5)

# M99 brief: the stage-10 footprint of the shear chain at the wall g = 0 (U35 with U36's remainder)

**Status: proposed, conditional.** The prior-art check (`swarm/M99/PRIOR_ART.md`) answered U36's question at the
numerical level and recommends no lane for U36 alone. This brief is for the one question that remains. It is shared
with U35, so launch only if the user wants the "why", and only after M97 (I82, U35's footing) has reported. If M97
settles U35, cut items 1-2 below to the exact check of the k0 identity and the formula for rho.

## Question

Along E_T(R) into the wall g = 0 the stage-9 jet escapes along the shear chain k(g) = k0 - (30 g / kappa_6) k1 + O(g)
(68342c39, 0d44ccda). M99's first test found the following (numerical, 300-bit midpoints, seven ends):
- At g = 0, k0 moves, among the nine z-type rows of Phi_6, only x^5 z. That is SB's row, which every l_i annihilates.
  So all five functionals are blind to k0, identically in the low jet.
- At first order in g, k(g) moves only x^5 z and x^3 y^2 z. Hence F1..F4 stay finite (U35), and F5, the only
  functional on z^1 rows, gets the residue Res F5 = -2240 h s rho delta, rho = lim (1/g) d_(k(g)) [x^3 y^2 z] Phi_6
  (U36).

**Why is the chain's footprint at stage 10 confined to these two z^1 rows?** What is rho? What happens on the class-3
arc (three links, e5_1 ~ 1/g), where F5 still has only a simple pole?

## What is known (pointers)

- The chain, its kernel vectors and kappa_6 = 30 g'(x0): 68342c39, `swarm/M94/theorem.md` Sec. 1-3,
  `swarm/M94/review/ref_kappa6.py` (k1 over Q(y_lo, h, s)).
- Escape orders and Proposition P (C = lim g^2 e7_1 = -delta in M99's normalisation): 0d44ccda; the classes:
  b5b9aa4b.
- M63's free-block table, the z-exponent triangularity, l1..l5, Omega: `swarm/M63/result.md` Sec. 2-5; f306189d,
  584ee5f0. SB's column -336 g x^5 z is the chain's next link.
- The z^1 rows are the axis derivative of the z-free stage-9 conditions (M63 Sec. 3, 5). M96's Lemma 1 (T1): the
  level-8 odd block lives on the z-free stage-9 rows, and only F5 lives there (`swarm/M96/result.md`, `theorem.md`).
- The numbers and the script: `swarm/M99/PRIOR_ART.md` Sec. 2, `swarm/M99/prior/res5.py`,
  `swarm/M99/prior/res5_*.txt`.
- A hand count (heuristic, PRIOR_ART Sec. 3.4): a shear x^n e_y changes u.grad F by x^n d_y F, so its stage-10
  column has x-degree >= n - 2. That puts k0 on x^5 z only, and k1 on x-degree >= 3. It leaves x^3 y z^2 and
  x^3 z^3 unexplained.

## What is wanted (an exploration; no required result)

1. **Exact columns.** Compute the columns of k0, k1, e8_3 (and of d_g of k0's column) on the nine z-type rows of
   stage 10, over Q(y_lo, h, s) or at random rational points with two engines. This is M63's `e7_indep.py` one
   generation further, the first step U35 names. Then decide:
   - the k0 identity at g = 0;
   - the vanishing of the first-order footprint on the seven rows read by l1..l4 and on xy^4z (which l5o reads);
   - a formula for rho (expected rational, with denominator kappa_6).
2. **A reason.** A hand derivation in the style of M94's Fact 2, one stage up: x-degree, the compensations, M63 Sec.
   3's re-centring identity. Is the vanishing on x^3 y z^2, x^3 z^3 forced (an identity of the shear), or a
   cancellation between the k0', k1 and e8_3 terms? Test whether M96's block (T1) is the same structure seen from the
   odd side.
3. **Class 3.** The three-link chain (e5_1, e6_2, e7_1) with the quadratic level-5 terms of Phi_6: why the pole of F5
   stays simple (36387-, `swarm/M94/jetF_36387_minus_400.txt`; only three good points, |g| >= 1e-3).
4. **Consequence, if items 1-2 succeed.** Write the wall reduction exactly. Near the wall,
   F5 = 2240 h s rho (g e7_1) + (continuous), and F1..F4 are continuous. Stage 10 at bounded low jet then reduces to
   Z_0 (I82) off {rho = 0}. Say what {rho = 0} is: a curve on the boundary pieces? Does it meet E_T(R)?

## What we learn

- If it works: one statement explains U35 and U36 together. Stage 10 sees the wall only through the z^1 layer, and
  F5 is the escape speed. The heuristic reduction of M94 Sec. 4 to Z_0 becomes exact off {rho = 0}, and the I83
  chart gets its stage-10 rows.
- If the confinement is a cancellation with no reason: an exact identity (computer-assisted) and the knowledge that
  the regularity is algebraic accident at this stage. That is still enough for I82's footing. Say it plainly.

## Kind, model, resources

- Kind: **exploration lane** (the user's choice; a target lane would fit only for the exact check of item 1 alone).
- Model: **Fable** (explanatory; `rules/ORCH.md`, Models), effort xhigh. Fallback Opus.
- Cores: 4 (cores 4-7 if M88 is still paused; otherwise the orchestrator's block). Workstation suffices: one
  symbolic stage-10 column computation (minutes to an hour), arb reruns of `res5.py` (seconds per point). No cluster
  need is foreseen. If a symbolic run with (h, s) and the low jet symbolic exceeds the workstation, send it to the
  cluster rather than fitting it.
- No time limit (lanes have none).

## Required reading

`rules/COMMON.md`, `rules/LANE.md`; `swarm/sw facts show` 68342c39, 0d44ccda, b5b9aa4b, 9c93afb9, f306189d,
c6e4bc52, 584ee5f0; K91; `swarm/M94/theorem.md`, `result.md` Sec. 1-4, `REVIEW.md` verdicts 4-7, 10-11;
`swarm/M63/result.md` Sec. 2-5; `swarm/M99/PRIOR_ART.md`; `swarm/M96/result.md` Sec. 0, 4, 6 (and its referee's
verdicts when available); M97's result on I82/U35 when available.

## Standards

- Evidence words of `rules/COMMON.md`. The k0 identity and the row confinement are polynomial identities. Make them
  exact (symbolic, or rational points with two independent engines, the second written from the definitions as M63's
  `e7_indep.py` was). Arb midpoints are numerical, not intervals.
- Keep the normalisations explicit: k with e7_1 = 1, lambda15 . w2 = 1, so that C = -delta.
- Do not redo M96's anatomy or M97's census. Cite them, and say where this lane's statement and theirs meet.
- Every computation through `swarm/sw run M99 ...`; at most two heavy processes at a time (memory note of 26 Nov).
