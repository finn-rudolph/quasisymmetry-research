Last updated 2026-11-26 13:35 by the prior-art checker of M101 (Claude Opus 5.5)

# M101 brief: the face s = 0 (R11 I84, I87) -- no lane recommended

## The question and why there is no brief for it

The question (orchestrator, 26 Nov): what M94's chain method and M96's stratified Cramer rule say on the face s = 0;
for (i)'s container edge (E_T(R) as s -> 0) and for the (ii-a) first target (f55883cb) on E_A (4fdfb117); whether a
Cramer-type identity holds there and what it localises the (ii-a) problem to.

The prior-art check answered it (`swarm/M101/PRIOR_ART.md`, Answer items 1-4; `prior/`):
- I87's mechanism does not exist: at s = 0 the level-7 combination o7_1 + 6 o7_2 - 20 o7_3 + 6 o7_4 equals
  -1920 h (e_311 - e_131) plus z-free rows (exact), so Z stays in col C for h != 0, M96's Lemma 2 holds at s = 0, and
  Pi is constant on the free families there; the proposed t-term vanishes identically.
- The identity at s = 0 is q S (1, -1)^T = L' (F1, F2, F3)^T with L' = [5 kappa_104, 4 kappa_113, 3 kappa_122]
  wherever h g Omega_0 != 0: F4 and F5 drop out because e_311, e_131 and e_302 - 3 e_122 lie in col C at s = 0
  (exact, Bareiss over Z[jet, h, g]), so kappa_311 = kappa_131 = 0 and kappa_302 = 3 kappa_122; checked at 54
  orbits, 2703 jets, 8 slices, 3 primes (CLAIM, M40's engine).
- It localises (ii-a) to E_A with three functions (F1 = F2 = F3 = 0 forces E_A), which 4fdfb117 already does with
  stage 10; E_A's completeness stays the wall (K88). No new route to f55883cb.
- I84: answered in substance by M92 and K45 (no rank drop at s = 0 in the chart that holds e7_0; E_A ends are
  regular; no Lemma L analogue); what is left (the Gamma ends, CORE10's row orders at s -> 0) bears on no route to
  Theorem 1.

Writing a lane brief around a settled question would repeat this check. Recommendation: no lane; a short referee
grades the check (`PRIOR_ART.md` Sec. 6), and I84, I87 are not carried over.

## If the user still wants work here (optional, small; not recommended as a lane)

- **Kind**: target lane. **Model**: Opus (an evaluator and checks, no new structure to find). **Cores**: 4.
- **Deliverable**: (a) the locus Omega_0 = 0 on the s = 0 cover (rank C = 25 there? the general form of the identity
  with the G-term and l5o); a hand reading of why levels 6-8 carry e_311 and e_302 - 3 e_122 at s = 0;
  (b) `theorem.md`: M96's Lemma 2 and Theorem 1 at s = 0, h g Omega_0 != 0, with the corollary
  F1 = F2 = F3 = 0 => E_A;
  (c) stage 10 at the certified real E_A jet 5b284e96: F1..F5, Omega_0 and L' F' = 0 there (needs a stage-10
  evaluator in floats or balls at s = 0 in the chart that holds e7_0; CORE10 and M70's cores are invalid there, K45).
- **Stop**: when (a)-(c) are done or one of them is shown out of reach locally.
- **What we learn**: (a)-(b) write the check's exact statements as theorems and settle the locus Omega_0 = 0; (c) is the first test of the identity at an
  E_A jet and the first stage-10 test at a real point of the (ii-a) container (expected: the first target holds
  there; it decides one point, not pi(E_A(R))). If it fails: a real (ii-a) stage-10 jet in D_ell,0, which would
  matter for Theorem 1 (extremely unlikely: f55883cb is decided mod p at two primes everywhere).
- **Required reading**: `PRIOR_ART.md` Sec. 5. Standards: `rules/COMMON.md`, `rules/LANE.md`; every run through
  `swarm/sw run`; cited outputs as `.txt` in git.
- **Limits**: no cluster need foreseen; lanes have no time limit.
