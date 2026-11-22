Last updated 2026-11-22 11:25 by the prior-art checker of X41 (Claude Opus 5.5)

# X41 prior-art check: the tangent cone along the symmetric family (I3)

Checks: scripts in `prior/` (python-flint over Q for the matrices; msolve and Singular mod p for the degeneracy
sets), cores 12-15, 3 GB per process, 10:25-11:25 on 22 Nov. Logs in `prior/runs/` (`.txt`; J itself as `.json.gz`,
regenerable in 5 s, 30 s and 6 min for L = 9, 10, 11). Every result below is CLAIM unless said otherwise: mod p (65521,
65519), at the parameter points named, one engine (M31's qexp).

## The question, as agreed (22 Nov)

I3 of `rounds/R10/IDEAS.md` (from `rounds/R8/panel/answer_opus.md` Sec. 5): in the adapted variables the symmetric
jets form the linear space L = {s0 = s_j = nr_j = ni_j = 0}, a_n free (M27 Fact 1; M31 `theorem.md` 1.1). With s0 an
unknown, the linear part J of the stage-10 conditions in x = (s0, s_j, nr_j, ni_j) along L is a matrix over
Q[h0, g0, a_n]; where J has full column rank no non-symmetric stage-10 jet is near L; its maximal minors give the
degeneracy set Sigma. Hoped for: an exact statement over Q off an explicit Sigma, Lemma F's level-5 rows at j = 0, 1,
and perhaps why stage 10 decides first (U2). Panel caveat: local; the 536 / 338 stage-9 points away from L untouched.

## Closest earlier attempts

- **M42's prior-art check (round 8)**, `swarm/M42/PRIOR_ART.md` check 3, "Logic", correction 6: J at random rational
  a and nine (h0, g0) has full column rank, 19 at stage 10 and already 16 at stage 9; at h0 = 0 a top-level tail
  (s6, ni7) = (-7, 1) (Lemma F's mode). Its reading: "(B) is correct but only local: neighbourhoods of points of
  L \ Sigma, not uniform in a. It says nothing on the far 536 / 338 sheets ... It holds already at stage 9, so it
  cannot explain why stage 10 is needed"; drop the level-5 motivation; define Sigma modulo top-level tails.
- **M42 (lane)**: (B) was optional and not done (`swarm/M42/result.md` item 4, `NOTES.md` 22:25, REVIEW verdict 11:
  no grade). `swarm/M42/linL.py` (the same J, structure only): no square block-triangular structure, top-level columns
  of each stage have a-free coefficients, lower columns depend on a2..a6; "Sigma needs a fraction-free elimination
  over Q[h0, g0, a]". Nobody computed Sigma.
- **M35** `NOTES.md` item 4 ("Optional B", linearised (AX_p) at level 5): "a tangent-cone statement only"; not done.
- **M27 Lemma F** (`swarm/M27/theorem.md` Sec. 2): the same linearisation about the symmetric family for perturbation
  order j >= 2, where the remainders are of higher X-order, with universal indicial factors (no a-dependence).
  Remark 1: j = 0, 1 need level 5. At j = 0, 1 the remainders are not of higher order, so there the linearisation is
  local in the amplitude (this is why I3 is local).
- **The (ii)-half of J**: M27 Sec. 4 and M31's slices: at s0 = 0 the stage-10 ideal with the a_n as variables is the
  reduced linear ideal (s1..s6, n2..n7) (exact mod p at (1, 6)); hence J without the column s0 has a polynomial left
  inverse there. M64 `result.md` Sec. 3 item 3: at s0 = 0 the a-columns vanish; the symmetric jets are an excess
  component of every stage (Sec. 6, "What it is not").
- **Side touches, not reached**: X39's side question (`swarm/X39/REVIEW.md` l. 228); X40's closure lemma is in the
  a0-direction at smooth crossing fibres, s0 = 0 not covered (fact e6dbe69f; I27 asks for s0 = 0); M65 O1 (U15): real
  curves of H reach s -> 0, limits not examined. Generic validity (fc3ae9bc) puts s0 = 0 into Z; M46's closure
  analysis is at infinity over p0, not at s0 -> 0.

## Cheapest decisive first test: the panel's, run and extended

`prior/jL.py L` builds J from `qexp.QEng(L, sym, sym, sym)` (the panel's `qexp.py --L 10 --s0 sym`) by
differentiation on L; every raw condition vanishes on L (checked). `prior/jrank.py` ranks; `prior/sigma.py` the
degeneracy set over one (h0, g0) as the system {J(a) v = 0, normalisation} in (a, v) (msolve; mode `ii`: column s0
removed; mode `s0`: v_s0 = 1); `prior/ms2sing.py` dimension, degree and primes of its projection to a-space
(Singular); `prior/second.py` the order-t^2 test at points of Sigma.

1. **Structure** (`runs/jL9.txt`, `jL10.txt`, `jL11.txt`). L = 9, 10, 11: 37, 55, 87 raw conditions; 16, 19, 22
   columns (s0, s1..s(L-4), nr2..nr(L-3), ni2..ni(L-3)); a2..a(L-3) occur. Per stage the new top columns have a-free
   coefficients (M42). Cumulative rank by stage at random rational points, exact over Q (`runs/jrank_L10.txt`): 1/4,
   2/7, 6/10, 10/13, 16/16, 19/19 for stages 5-10. Full rank from stage 9 on (M42's finding reproduced). Special lines
   mod 65521 with random a: full rank except h0 = 0 (tail (s5, ni6) at L = 9, (s6, ni7) at L = 10, with v_s0 = 0).
2. **The (ii)-half is injective everywhere** (`runs/sigma_summary.txt`): J without the column s0 has no kernel at any
   a over (h0, g0) = (3, 5), (1, 6), (-2, 7), mod 65521 and (at (1, 6)) 65519, L = 9, 10, 11 (msolve `[1]`). So every
   kernel vector of J has v_s0 != 0: near L, a non-symmetric jet has s0 != 0 already at first order.
3. **Sigma does not shrink to a parameter set at stages 9 and 10** (same points and primes; `runs/sig_*_nodec.txt`,
   `sig_L10_st10_s0_1_6_p65521_dec.txt`):
   - L = 9: Sigma's fibre has dimension 2 and degree 7 in (a2..a6), and a6 does not occur (checked at (1, 6) mod
     65519, `sig_L9_st9_s0_1_6_p65519_GE.txt`): a curve of degree 7 in (a2..a5) times the free a6-line.
   - L = 10: dimension 1, degree 9 in (a2..a7): 9 points in (a2..a6) times the free a7-line (minimal primes, computed
     at (1, 6) mod 65521: four F_p-rational points, a conjugate pair, a triple; a7 occurs in none).
   - L = 11: empty (`[1]`) at the three points and at eleven points on special lines (h0 = 0 twice, 16h0 + g0,
     8h0 + g0, g0 = 4h0, g0 = 2h0, 4h0 + 5g0, 24h0 + g0, and (2, 3), (1, 1), (1, 3)), mod 65521.
   So Sigma_9 and Sigma_10 project onto the whole (h0, g0)-plane: over every tested (h0, g0) there are symmetric
   backgrounds (9 of them at stage 10, a7 aside) at which the s0-direction is free at first order. Sigma_11 projects
   into a proper subset Gamma_11 of the plane. Its projection to the line h0 = 1 by msolve elimination ran out of
   3 GB (SIGSEGV at 2.3 GB after 281 s). **Census** (`prior/sigcensus.py`, `runs/sigcensus_L11_p31.txt`, 633 s): at
   all 930 points of F_31^2 with g0 != 0 (h0 = 0 included) Sigma_11 is empty over the algebraic closure of F_31: no
   hit. Positive control: the same census at stage 10 finds Sigma_10 non-empty at all 930 points
   (`runs/sigcensus_L10_p31.txt`, 274 s). At p = 37 (`runs/sigcensus_L11_p37.txt`, 930 s): 2 hits among 1332 points,
   (1, 19) and (-1, -19) mod 37, a sign pair (K55; rechecked in `runs/sigma_hits_p37.txt`, the (ii)-half still
   injective there). A curve over Q would give about p points; 0 and 2 suggest that Gamma_11 is a finite set of
   (h0, g0) (census evidence at two small primes, CLAIM).
4. **Second order at the resonant backgrounds** (`runs/second_L10_1_6_p65521.txt`; the four F_p-rational points of
   Sigma_10 over (1, 6) mod 65521, a7 random; control at a = (1, 2, 3, 4, 5): kernel 0). At each: kernel of J of
   dimension 1 (v_s0 = 1, full support); rank [J | D_a J v] = 23 = 18 + 5 (Sigma cut transversally by five
   conditions); D_(h0,g0) J v adds nothing (consistent with item 3); b = Q(v, v), the quadratic part along v, lies
   outside the span (rank 24). So a branch x = t v + t^2 w + ..., a = a* + O(t), (h0, g0) = const or + O(t), is
   obstructed at order t^2. Not tested: scalings a - a* ~ t^(1/2) along Sigma (the a7-line, and the (h0, g0)
   directions), where the obstructing component of Q(v, v) can vanish at isolated points and the Newton polygon
   continues to third order.
5. **Where the 536 stage-9 sheets go as s0 -> 0** (`prior/closure.py`, `runs/clo_L9_1_6_p65521.txt`): saturation of
   the raw stage-9 system at (1, 6) by s0 (21 unknowns, msolve `-e 1`): no answer, SIGSEGV at 2.4 GB after 321 s
   (3 GB limit). Needs more memory (not tried with 6 GB) or a better formulation.

## Reading: what is answered, what is mis-posed, what is left

- **The logic is right but local.** F(a, x) = J(a) x + O(|x|^2) with F(a, 0) = 0, so where J(a*) is injective the
  stage-L variety equals L near (a*, 0). Not uniform near Sigma or as |a| -> infinity (a ranges over C^(L-4)).
- **Mis-posed at stage 10.** "No non-symmetric stage-10 jet near L for all (h0, g0) outside Sigma" does not exist at
  first order: Sigma_10 lies over every (h0, g0). The first-order deliverable exists at stage 11 (Gamma_11 proper,
  apparently finite by the census), which Theorem 1 accepts (any finite stage per point, fact 71997388).
- **U2 is not explained this way.** Near L, first order decides at stage 11, not at 9 or 10; at stage 10 the
  decision near L is of second (or higher) order at nine backgrounds per (h0, g0), and already at stage 9 J has full
  generic rank (M42). This is a refined near-L picture (stage 9: a curve of resonances, stage 10: nine points,
  stage 11: none), not the reason the global problem first decides at stage 10.
- **Lemma F at j = 0, 1.** Unlike j >= 2 (universal indicial factors), the low block depends on the background
  a2..a(L-4) and drops rank exactly on Sigma_L: 3 conditions at stage 9 (in a2..a5), 5 at stage 10 (in a2..a6). The
  "indicial table at j = 0, 1" is a resonance condition on the symmetric background. Whether the 5 at stage 10 are
  M63's five functionals (fact f306189d) linearised in s0 along L is open (heuristic guess).
- **What generic validity already says.** By algebraicity, a branch of stage-L jets leaving L over a FIXED (h0, g0)
  puts all but finitely many s0 of the vertical line over (h0, g0) into the stage-L exceptional set (its component
  projects onto a cofinite set of s0). Generic validity (fc3ae9bc, proved) therefore already excludes such branches at
  stage 10 for (h0, g0) off a proper, non-explicit closed set; item 4 is consistent with that. A branch along which
  (h0, g0) moves would give a curve or surface of Z ending on s0 = 0; generic validity does not exclude it.
- **How much of Z ∩ D_ell a local statement near L can address (the panel's caveat, made precise).** Only the germ of
  Z' (the part of Z over s0 != 0) at the plane s0 = 0 reached by jets that converge to finite points of L. Near
  s0 = 0, D_ell lies over g0 (g0 - 4h0) >= 0, and a local result covers at most a neighbourhood of the plane there,
  of non-explicit width. Untouched: the
  interior of D_ell; sheets that converge to the 338 non-symmetric (ii-a) jets at s0 = 0 (by continuity those are the
  (ii-a) first target's business); sheets that escape to infinity (in a or elsewhere) as s0 -> 0. A failure, by
  contrast, is global: an explicit branch leaving L gives an explicit curve or vertical line of stage-L failures
  through D_ell's boundary, where (i) is closest to failing.

## What is new in the proposal compared with the earlier attempts

The degeneracy set itself (never computed; this check computed its fibres mod p at stages 9-11), the resonant
symmetric backgrounds, the higher-order analysis there, and the explicit Gamma_11. M42's check had the generic rank
and the h0 = 0 tail only.

## Expected failure mode

- Exactness over Q with (h0, g0) symbolic: direct elimination to Gamma_11 on one line already exceeded 3 GB; it needs
  the per-stage structure (top columns with a-free pivots first, fraction-free, as `linL.py` suggests), minors or
  resultants of the five (stage 10) / seven-plus (stage 11) residual conditions.
- The higher-order analysis on Sigma_10 is a Newton-polygon problem on a 3-dimensional set ((h0, g0) and a7) and may
  split into cases; the scaling a - a* ~ t^(1/2) along Sigma is the first one to settle.
- Uniformity in a: a separate analysis as |a| -> infinity (sheets that run off along L).
- Even complete, the result is local and decides no open part of (i) on D_ell; its value is the structure of the
  boundary s0 = 0 and the location of near-failures.

## Required reading for the lane

- This file and `prior/` (scripts and logs).
- `rounds/R8/panel/answer_opus.md` Sec. 5; `swarm/M42/PRIOR_ART.md` (check 3, "Logic", correction 6),
  `swarm/M42/linL.py`; `swarm/M27/theorem.md` Sec. 1-4 (Fact 1, Lemma F with its indicial table and Remark 1, the
  slices of Sec. 4); `swarm/M31/theorem.md` Sec. 1 (variables, Fact E, the symmetric jets).
- `swarm/M64/result.md` Sec. 3 (items 3, 5, 6: s0 = 0, the stage-8 function, Omega_0) and Sec. 6 (count model);
  `swarm/M63/result.md` Sec. 1-5 (five functionals; the s = 0 case and Omega_0).
- Facts: `swarm/sw facts show` fc3ae9bc (generic validity), 6394de0d (D_ell), 73f54d5f, f306189d, 892a2711, e6dbe69f,
  71997388; `swarm/sw facts render --topic` for Q2's structure group.
- Knowledge: K7, K9, K20, K45, K63, K67, K71, K72 in full; `knowledge/attempts.md`, section (AX)(i).
- `rounds/R10/IDEAS.md` I3, I27, U2, U12, U15.

## Recommendation

**Launch changed**, if the user wants this kind of understanding now; otherwise do not launch (the user decides,
below). The question as posed is largely answered by this check: first order does not give a parameter statement at
stage 10 (Sigma_10 projects onto the plane), it does not explain U2, and it is local. What remains is sharper and
new: (A) the exact resonance conditions (Sigma_9, Sigma_10 over Q(h0, g0)) and their meaning (Lemma F at j = 0, 1;
M63's functionals?); (B) the exact first-order local theorem at stage 11 off an explicit Gamma_11 (apparently a
finite set of (h0, g0), by the census); (C) the
higher-order (Newton-polygon) analysis on Sigma_10, which either proves the local statement at stage 10 off an
explicit set or finds explicit branches leaving L; (D) optionally, where the stage-9 sheets go as s0 -> 0.

Changes against the question, and why:
- Stage: the first-order theorem is aimed at stage 11 (where it exists), stage 10 is handled at higher order.
- Sigma is defined by kernel vectors with v_s0 = 1 (equal to all kernel vectors, by item 2), which also removes the
  h0 = 0 tails.
- "Why stage 10 decides first" is dropped as a goal (item 3; M42) and replaced by the near-L stage pattern.
- The scope statement (what a local result can address of Z ∩ D_ell) is part of the brief, so a local theorem is not
  read as (i) on any region.

For the user to decide:
1. Whether to launch at all: the payoff for (i) on Z ∩ D_ell is limited to the germ of Z at the boundary plane s0 = 0
   reached through L (a failure found would be explicit and global, a success only local).
2. Stage 11 for the exact local theorem (first order closes there), stage 10 only at higher order.
3. Item (D), the s0 -> 0 degeneration of the stage-9 cover, overlaps the stage-9 cover geometry (M68's check) and the
   s0 = 0 part of I27: give it to one lane. The brief keeps it optional and tells X41 to read M68's files first.
4. Memory: the saturation of item 5 needs more than 3 GB (6 GB untested); the brief allows one 6 GB run at a time.

