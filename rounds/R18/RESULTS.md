Last updated 2026-12-07 22:59 by the record drafter of round 18 (Claude Opus 5.5), with the corrections of
`RESULTS_REVIEW.md`

# Round 18: what we understand now

Round 18 runs from the merge 032ceac (7 Dec 15:38) to ad58daa (7 Dec 22:13). Aim (`rounds/R18/aim.md`): a more
conceptual proof of (N) [2f15dd88], with less casework. S3's strategy note (`rounds/R18/strategy/strategy.tex`, not
refereed) mapped the casework and proposed S3-1 to S3-7; the lanes are in `rounds/R18/LANES.md`. Grades come from the
reviews: "M158 v1" is verdict 1 of `swarm/M158/REVIEW.md`, "A4" an addendum item, "P1" a proposed graph text of
`swarm/M162/REVIEW.md`. New facts of this round's merge are cited by id (table in Sec. 4 of
`rounds/R18/RESULTS_REVIEW.md`). M163 (independent, still running) is not part of this record.

**In one paragraph.** Three pieces of computed casework now have a reason. At h_F != 0 the pole table's 210 strata
(M137) are the Newton-Puiseux fan of five raw rows plus one modification where a Frenet quadrupole cancels (M158).
X89's three cases at the collision point q are the vanishing orders 10, 12, infinity of one boundary function
[80f59c90], and N = 0 [866bc8b6] has a complete 9-page text (M165); the cases mean the first two coefficients of the
axis profile against free fall, log|B| affine in Boozer time (M162) [6f16da08]. The 2198-fibre census inside
[0e11e0c0] is a four-row elimination (M164). The threefold half of (T) needs only the nine h_FFFF-free rows (M160)
[cce31876]. Where the proof resists: on surfaces the faces decide almost nothing (M158); entry A stays (M164)
[af4f3f91]; the four-jets at p_u, p_v are profile-free only up to a coordinate change with no known short form (M159,
M162) [9075784b]; the curve closings with nine rows are open (M160) [bb93df15]. M149-b's identity in S3's form is
excluded at level 4 by a certified helix (M161) [5f4242d9]; variants with weights vanishing at the helix, Dulac-type
coefficients and level 5 stay open. No accepted fact was shown wrong.

## 1. What changed in the picture

### 1.1 The forced splits are Newton polygons; what lay below them collapses (M158, M164, M165)

- **Curve ends at t = 0** (M158 v1-v6, ACCEPTED, exact, independently re-derived). At h_F != 0 every place over t = 0
  of an invariant curve lies in one of the 14 leaf cells of [58f63063] (types (i), wall, (ii), (iii), M137's leading
  data). Five raw rows decide: slope row, C3, raw W11 and the polarized pair W30, W31 of W12, W21; H30, H40 cut
  nothing. 140 of 161 cells fall by finite algebra; the 7 cells where a quadrupole c or d cancels are decided by
  taking it as a coordinate. Still by hand: the face lemma, chart cover, cross-chart step, one line per leaf, and
  X75's arclength lemma for type (ii) (v5). A checked program, not a certificate (v9: no fan chart kind). The 13
  closing certificates PASS under M155's checker; the checker (format M155/1) at commit 4534478 is now ACCEPTED (M155
  add. A5) [dc6ef8d6].
- **Surfaces do not become such a table.** With free residues at a tangent prime the same faces exclude only part of
  R.0 (M158 v8, CLAIM); the hand proofs stay. This is R17's "rigid versus free residue" (M154 v4) in computed form.
  Moving entry A to t = 0 would need two new cases, Lo_s and III_s (M164 v3, accepted in outline; [af4f3f91]):
  entry A stays.
- **(G) by elimination** (M164 v1, ACCEPTED). H30 is monic in z, W31 modulo H30 splits off the conic generator rv - u,
  and the other branch dies by two resultants coprime over Q(r); over Q(r) the four rows generate the radical ideal of
  the two points (referee). Census, Bezout bound and cofactor route go; it serves X84's eight rows and M160's seven.
- **The collision point q** (M165 v1, v3, ACCEPTED). `swarm/M165/n0.tex` proves N = 0 for rows 0-8 [fa81b4a3], X89's
  theorem as Corollary 2; one command reruns C1-C8. On the velocity boundary the norm of row 1's residual is
  Phi(z,0) = r_0 r_U, the first-layer values of row 1 at the two isolated boundary points; its z-orders 10, 12,
  infinity are X89's cases k != 0 | k = 0 != g | g = k = 0 [80f59c90]. Still computed, and named: the closed fibre,
  the four-jets at p_u, p_v (C5), the face interiors at q (C8). Each boundary point has one special g per line, a
  Möbius function of C/D (the referee's own closed form, CLAIM); that this is why X89 needs a second direction is
  accepted in outline (v8).
- **S3's pattern holds at both boundaries** (strategy.tex §2: the top split is the Newton polygon of the leading
  forms, artifacts sit below it). Of S3's artifacts the census went; entry A (S1) is costly to remove (M164 v3).

### 1.2 h_FFFF does no work in the threefold half (M160)

- N = 0 (v1, ACCEPTED, exact) [fa81b4a3] and the threefold half (T_3), dominance included, at every complex profile
  (v3-v5, ACCEPTED) [cce31876] hold with rows 0-8 (6H03, W12/i, W21/i, orders 0-2). So [6bf976cc](b) holds in a
  stronger form; (a) is no longer used.
- The reason, Lemma H'' (v2, ACCEPTED, exact) [1ca70906]: the h_FFFF-free combinations of the H rows lie in the ideal
  of rows 0-8, so a 9-row invariant S is an 8-row S in which h_FFFF is the function Xi5 = h_FFFF + 4t^2 H22. An
  argument transfers iff it uses the H rows only through h_FFFF-free combinations.
- The distinction is real: Q ≡ 0 over C [8af2d63b] fails with rows 0-8 (v9, ACCEPTED, exact) [cb52114e] (off the
  chart, h_F = 0, non-real; the real part needs level 4 only, so (N) is untouched). "Is Xi5 a first integral of rows
  0-8?" is no shortcut: it is equivalent to the 9-row (T*) on the chart (A4, accepted in outline) [bb93df15].
- With rows 0-8 the surface half goes through in outline except [b400eeac] (v7). Its curve-leaf inputs: alt1
  first-exponent charts hold, five alt1 finite charts close over Q (CLAIM); open are alt1_R1 over Q and alternatives
  2 and 3 (v8).

### 1.3 What g and k mean (M162, M159)

- g = omega_F - 4 and k = 2 l_FG + omega_F omega_G are the first two coefficients of h(1,G) - 2G^2: the profile
  against free fall h = 2G^2/F, i.e. log|B| affine in Boozer time on every field line (P1, ACCEPTED) [6f16da08]. Every
  omega_F occurs for a scaling-invariant profile, so S3-7's scaling guess is refuted. The 4 in C3 is 5 - 1/2 - 1/2 at
  Q = 0 (P2, ACCEPTED) [556a6c5b]. Stellarator symmetry forces k = omega_G = ŵ_GGG = 0, so (N_sigma) through X89 uses
  only k = 0 branches.
- At q the constants come in layers: the boundary carries g; at g = 0 the x-constant part of the first layer
  carries only k; omega_G, h_F omega_G, l_GG only translate (v, eta), and ŵ_GG enters the x-part only in its part
  proportional to c_i, invisible to norms and minors (Q1: v2.1 with Errors (b), A3; ACCEPTED at every position)
  [1955b97f]; at g != 0 the centred first layer carries only k, g, g^2 through radial depth 6 (A2); the second layer
  adds h_FGG, ŵ_GGG at depth 6 (Q2, ACCEPTED at every position, A1) [aa9baea1], and X89's D_* projects them out (P6)
  [f6a438fe]. The faces see only (g, k) because the rest enters above them, not by a coordinate change: h_FGG is a
  modulus of (N_1, D_12) (P7, ACCEPTED) [5161dee3].
- At p_u, p_v the profile terms are not absorbed by the state limit's four-jets (M159 v2, ACCEPTED; only depths >= 7
  go by degree). The profile acts by an h-preserving coordinate change instead (v3, CLAIM; the depth-2 and depth-3
  layers are first-order coordinate changes, exactly over Q at three rational positions, A1) [9075784b]. h_F's is one
  term, a shift of eta by h_F/2 with opposite signs at the two points (A2, CLAIM); omega_G's needs at least 5 monomial
  fields (A3, CLAIM) and comes from no global weight-0 polynomial field (M162 A4, CLAIM). This is the step M165 names
  as resisting.

### 1.4 M149-b: S3's form excluded at level 4 (M161)

A degree-free obstruction lemma (v1, ACCEPTED) and a real degenerate helix with beta = 0, h_F = -1.797, certified by
interval Krawczyk (v2, ACCEPTED, exact) [5f4242d9] exclude, at the helix's constants and at any degree, every identity
Df + sum lambda_j D^j R_0 = w|a'|^2 with coefficients regular at the helix and w != 0 there; so none is uniform in the
constants (v3). Not excluded: weights or right sides vanishing at the helix, Dulac-type coefficients, identities over
the function field, level 5 (v3 (a)-(d); [47cc635d], [79b92cce]). The user closed M149-b (commit 7a40109, 17:05;
LANES.md says 17:08).

### 1.5 Wrong or overstated

- S3: "the helix test cannot show that no identity exists" (strategy.tex l. 329-335) is wrong at level 4 (M161 v4);
  the scaling guess for omega_F = 4 is wrong (P1); route 2's first test (four-jets profile-free by degree alone)
  fails (M159 v2); §3.1's "g^2 coefficient" of C3 is the g0 gb0 coefficient in raw variables (LANES, Open items).
- M159's brief writer: "only the colength survives, by a cancellation among eight constants" is rejected; it is the
  second-order term of a coordinate flow (M159 v3; the flow is CLAIM, mod two primes).
- M160: the referee's "every 8-row argument transfers at once" holds only where Xi5 is constant on S (A3), and the
  referee's Next step 3 is withdrawn (A4); the lane's "even a yes leaves the 9-row surface half open" is not accepted
  (A3).
- M155 REVIEW's S = 4 branch is now formally withdrawn (add. W), as R17 had already recorded from M157.
- Small: M164's "exact, measured" for stopped runs (v2); M165's pointer to `n0.pdf`, not in git (Errors 1); M162's
  mirror parity and Q1's scope (Errors (a), (b)). Q3: the Gemini run G1 brings nothing new (LANES).

## 2. What the theorems still need

| Statement | After R18 | Open input | Where it lives |
|---|---|---|---|
| (N) [2f15dd88], (N_sigma) [7f470209] | proved | none mathematical; for the aim: surface half, curve closings, C5 | rows below |
| N = 0 [866bc8b6], [fa81b4a3] | proved; text for rows 0-8 | hand reasons for the closed fibre's lengths 7, C5, C8; one direction | M165 REVIEW open questions 1-4; X89 REVIEW open questions 1, 2, 4; [9075784b] (four-jets), [80f59c90] (one direction, closed form), [ba7a3d99] (seven generators) |
| [6bf976cc] | (b) holds with nine rows; (a) obsolete | none | M160 REVIEW, Relation to the graph |
| 9-row (T*) on the chart [bb93df15] | threefold half proved; surfaces in outline | M155-format certificates (E-form) for the six alt1 finite charts (five close over Q as exact runs, CLAIM), alt1_R1 over Q, alternatives 2, 3; second engine for the surface reruns | M160 REVIEW open question 1, Next step 1 (M160-b dropped) |
| Curves [58f63063], [c398917b] | split at h_F != 0 computed | fan chart kind; type (ii) without the arclength lemma | M158 REVIEW v9, open questions 1-2 (M158-a dropped) |
| Surfaces [0e11e0c0] | census replaced | a surface table (differential faces); Lo_s, III_s (uniformity only) | M158 REVIEW open questions 3-4 (M158-b dropped); M164 REVIEW open questions 1-2; [af4f3f91] |
| Faces at q | layers, meaning ACCEPTED ([1955b97f], [aa9baea1], [f6a438fe], [5161dee3], [6f16da08]) | hand reasons for Q1(a), Q2's depth 6, the lowest weights, the minors' k-face at weight 35 | M162 REVIEW addendum, open questions |
| (P), M149-b | S3's form dead at level 4 [5f4242d9] | variants (a), (b); level-5 first-power identity; periodic orbits near the helix | M161 REVIEW open questions 1-3; [47cc635d], [79b92cce] |
| Unchanged since R17 | | W = 0 axes [b43e3abd]; complex (R5) [4033d044] at K Kb Q Qb = 0; [1728231a], pressure, Lean (parked) | R17 RESULTS Sec. 2 |

## 3. Observations across lanes

1. **R17's observations 1-4 are answered or located** (R17 RESULTS Sec. 3; its fifth is about process). (1) X89's
   radial family and M146's all-large boundary are one grading with every constant at positive depth (S3; M159 v1,
   ACCEPTED) [0d40f6e8]; [090c104e] stays open. (2) omega_F = 4 has one source, C3's |g|^2 coefficient, and a meaning
   (Sec. 1.3). (3) The S = 4 alarm came from D_e's pivot c_0d_0 (M157); in the fan c_0d_0 = 0 is exactly the
   cancellation of a Frenet quadrupole, the fan's only non-generic cells (M158 §7, heuristic per v10; v6), and with
   the solved W11 the referee's fan keeps 59 survivors instead of 45 in one chart. (4) Few rows: nine for N = 0, four
   for (G), five for the curve split.
2. **Every new argument avoids h_FFFF**: M158's five rows (H30, H40 cut nothing), M164's H30, W30, W31, H41, M162's
   "only 6H03 carries k in the next layer" (P3). *My reading, unrefereed:* the fan's rows are field rows or rows of
   0-8, so its case split holds for 9-row curves, and the 9-row (T*) [bb93df15] at h_F != 0 needs the closings of
   the leaf cells and a second engine for the surface reruns, M160 v10's list. So far h_FFFF is shown to be needed
   only in Q ≡ 0 over C (H22, M160 v9) [cb52114e]; it may work at alt3 places, whose first-exponent identity pivots
   m_FGG from an H row so that Xi5 may have a pole there (M160 v8, "a real gap"), and in the t = 0 closings that use
   H40, the only polarized row carrying Xi5 (M160 v2, Important).
3. **Unexplained: how the profile enters at the three limit points.** At q the omega_G layer is a translation (M162
   Q1, A4); at p_u, p_v it is a coordinate change with no short or global polynomial field (M159 v3, A3; M162 A4);
   h_F is one eta-shift at p_u, p_v and trivial at q (M162 `result.md`, M162-a item 4, CLAIM). M159 A3's candidate:
   the field induced by D's velocity-leading part. This is X89 REVIEW open question 1 and M165's resisting step.
4. **Rigid versus free residue from both projections.** At a tangent prime of the (t, x) projection the faces decide
   almost nothing (M158 v8); at the (t, s) prime X is frozen and S moves, and t = 0 costs Lo_s, III_s (M164
   `part2.md`). The one proposed route to a surface table, differential faces (M158 open question 3), was dropped.
5. **The dilation explains part of the second direction** (*my reading*). Lines with equal C/D are equivalent up to
   weights (M162 REVIEW, Tools) and g has weight 0, so a special g depends on the line only through C/D; why it is
   Möbius (M165 REVIEW, headline and v8, CLAIM) is not explained.
6. **Small canonical certificates beat tracked cofactors**: M164's elimination over Q(r) where liftstd hit the memory
   cap; M158 v9 (recompute decisions in the checker); M159 v2 (one F_p rank bounds the generic rank, so mod-p
   non-memberships are effectively exact); M165 REVIEW (a 1-s first-order solve at each split boundary point).
7. **beta = 0 helices may be Q8's lead** [4b1dee36] (M161's brief writer; M161 open question 1). With one row the
   test bracket is the scalar beta; with all rows it is a vector, and M149's second-order system was inconsistent at
   six helices (R17 Sec. 1.5).
8. **Process.** Self-reported clock times are not real: M164 (Errors), M162-a (A5), and M158's and M162's result.md
   headers (16:32-20:30, 18:09-21:09; last commits 17:48, 19:31, my check). Transcripts lack command lines (M160
   Errors 5, A5). On 2 GB, M160-a's one-coordinate slices and M164's lifts did not finish.

## 4. Also in this round

- **Agents.** S3 (strategy): no gap; (N) about 64 pages as written plus about 55 machine steps, about 45 case leaves,
  about 30 without artifacts (unrefereed; not recounted after the lanes). Follow-ups: M158 (S3-1), M159 (S3-2, no
  brief), M160/M160-a (S3-3), M161 (S3-4, no brief), M164 (S3-6), M162/M162-a (S3-7); S3-5 is for the merge. M155-a
  closed the checker's fail-open rules; M165 was X89-a; Q3 copied nothing from G1. M163 runs into R19.
- **Candidates.** X89-a became M165, M145-a M160; M155-c went into M158 (except its rows 6 and 8). Dropped by the
  user: M149-a, M148-a, M158-a, M158-b, M160-b; closed: M149-b; parked: M151-a, M153-b; still listed: T-a.
- **Rules.** ORCH.md: no history rewrite without the user's go (600ea0f). Suggested from this round: clock times from
  `date` in lanes (Sec. 3 item 8); a qslib README line that `qslib.singular.run`'s max_rss_gb only polls (M160
  Important). For the merge: `rounds/R18/LANES.md`, "Open items carried over".
