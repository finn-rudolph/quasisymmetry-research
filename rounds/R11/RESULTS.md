Last updated 2026-11-27 17:02 by the record drafter of round 11 (Claude Opus 5.5), with the referee's corrections

# Round 11: what we understand now

Grades in the words of `rules/COMMON.md`, quoted from the REVIEW verdicts named ("v6" = verdict 6 of that lane's
`swarm/<ID>/REVIEW.md`; "X49 R2 v5" = verdict 5 of `swarm/X49/REVIEW_2.md`; "I95C v1" = verdict 1 of
`swarm/M88/review/I95_CHECK.md`). "mod p" names its primes; a result on a plane, line or sample is not a result for
all parameters, and a unit modulo two primes excludes no point over Q by itself (the system (65521 * 65519) x = 1 is
`[1]` at both). Facts by 8-hex id (`swarm/sw facts show <id>`); I.., U.. are entries of `rounds/R11/IDEAS.md` (X57
carried the open ones into round 12's file with their numbers; Sec. 4 names round 12's entries); K.. are lessons
(`knowledge/INDEX.md`). Sources read at
commit 82f4f53 (27 Nov 16:25), while the cleanup agents of the close and X57 were running. Round 11 opened on 24 Nov
17:24; its close began on 27 Nov 16:2x (`rounds/R11/LANES.md`). Every lane is refereed except X43 (the (ii-a) plane
at 65521), which is paused and outlives the round (its bulletin CLAIMs are unrefereed, and nothing below rests on
them), and the library lane M109 (tested, no referee). The prior-art checks of M93, M107, M108 and X43 have no
referee.
Prior-art checks and X44's strategy note (`rounds/R11/STRATEGY.md`) are cited as unrefereed where no short referee
read them; their odds are judgments.

**In one paragraph.** Round 11 decided every open finite input of Theorems 1 and A0 modulo two primes and proved part
of one over Q, but none for all parameters over Q. (1) Mod 65521 and 65519 (CLAIM): (AX)(i) at stage 11 on all of g0
s0 != 0, the (ii-a) first target at stage 10 in every piece, and (AX0)(i) at stage 10 on its whole domain, the last in
minutes. Both theorems now wait only on characteristic 0. (2) Over Q, (AX0)(i) holds on h = 0 and off a curve D(h, s)
= 0 (exact, in model J); the one-prime lift and the Cramer circuits both stop at the corner h = s = 0, where s divides
every Cramer determinant of the raw rows (proved). (3) For (AX)(i) the one-prime lift at 65521 closed the finite
g0-edge pointwise (an implication from CLAIM inputs); its corners, the s0-edge and parameter infinity are open, and
of the four boundary units tested with three parameters one answered, the g0-edge unit ran out of memory at 380 GB,
and
the two order-8 units at 128 GB and at 192 GB weighted (their plain 380 GB reruns are still running). (4) Why stage 10
works
is one identity, S v = L F, which puts every common zero of F1..F4 into E_T (and its analogues on s = 0 and g = 0);
why stage 10 is empty on E_T is not known. The edge g0 -> 0 of (i) is (AX0): its bounded limits are (AX0) stage-9
jets, and Z_0 (two primes, CLAIM) closes it there as an implication (bb37a100). (5) The picture changed: deciding the
systems is no longer the problem; the passage to
characteristic 0 is. The known methods stop where several directions escape together, and in the drafter's reading
this is near the symmetric jets s = 0, which solve the systems (Sec. 1.4).

## 1. Where (AX) and (AX0) stand, and why

### 1.1 What each theorem still needs

Theorem 1 [c288533e] (vacuum, stellarator-symmetric, elliptic axis) is proved as an implication from (AX) at finite
stages [71997388], needed only on D_ell [6394de0d]; its open hypotheses are (AX)(i) at some finite stage per point
[f785685f] and the (ii-a) first target [f55883cb]; the (ii-a) second target and (ii-b) are proved [dc3f3ff7,
cefabb8d]. Theorem A0 [881d8f5d] (W restricted to the symmetry line has a simple zero at the crossing) is proved as an
implication from (AX0) [67940337], whose part (ii) is exact over Q [ec5ecdc5]; its one open hypothesis is (AX0)(i) at
stage 10 [ea4faafd] over Q. Both need only a C^1 normalised witness now (e3a277c0, X53 v1, ACCEPTED (proved); applied
to Theorem 1 in v4, to A0 in v3); the finite inputs are unchanged.

| Statement (parameters) | Mod 65521 and 65519 (CLAIM) | Proved over Q | Where the route over Q stops |
|---|---|---|---|
| (AX0)(i), stage 10 (h, s, g_1) | whole domain s g_1 != 0 in model J [ec049f39 (M106 v3), 43c16443 (M48 v9); the whole domain M106 v7]; in M40's model through Z_0 (M97 v2) | h = 0 [23824c47] and off a curve D(h, s) = 0 [6957894c] (X47 v1, v2, ACCEPTED (exact), relative to model J) | the corner h = s = 0 (Sec. 1.3) |
| (AX)(i), stage 11 (h0, g0, s0) | all of g0 s0 != 0: W11ALL [0ff527cf] (M88 v1-2) with the plane h0 = 0 [d8c90967] (I95C v1-2) | at stage 10 off a proper closed set Z, not explicit [fc3ae9bc] (M49, M50), and at one point, (1, -2, 3/2) (73f54d5f) | the lift at 65521: corners of the g0-edge, the s0-edge, parameter and jet infinity (Sec. 1.3) |
| (ii-a) first target, stage 10 (h0, g0) | every piece [f55883cb] (`swarm/M84/REVIEW.md` Addenda 24, 25 Nov) | nothing beyond M31's slices | on g0 = 6 one class closed at one prime; the plane: X43's phase 1, paused (Sec. 1.3) |

### 1.2 Mod p: what the round decided

- **(AX)(i).** One weighted run per prime of M60's stage-11 core with h0, g0, s0 symbolic (W11ALL: 14 h 08 and 27 h
  33, msolve peak 161 GiB) is `[1]`; cluster-result checked, inputs regenerated byte for byte (M88 v1), the region and
  the derivation over Z_(p) exact (v2). Its pivots carry h0, so the plane h0 = 0 needs its own core: M88's referee
  found it `[1]` in minutes on the workstation, and a fresh checker regenerated and confirmed it (I95C v1-2).
  Singular, a second solver, also answers UNIT at both primes (`rounds/R11/JOBS.md` 11-27 12:33, 15:58; unchecked
  outcomes, two non-unit controls still running). Stage 11 suffices: Theorem 1 needs some finite stage per point
  (71997388), and the stage-11 rows make the systems cheap (d8c90967, notes). Stage 10 on h0 = 0 (ET0, I39) was given
  up at the cluster's memory limit (`JOBS.md` 11-26 22:55); 344bb284 stays open and is not needed.
- **(ii-a) first target.** The chart-AN plane at 65519 with msolve 0.11.0 (37 h 16) completed the coverage: every
  piece mod both primes (f55883cb, notes). With guard weights the same plane later took 21 min and 12 GB (M104 v3).
- **(AX0)(i).** M48's model J, chart AN with (h, s, g_1) symbolic, covering weights (3, 2, 4) and guard weight 16:
  `[1]` at both primes in 3.5 min and 4.1 GB each on the workstation, where the DRL form had no answer in 84000 s on
  the cluster (M106 v3, v7; ec049f39). Independently in M40's model through Z_0 [98b7cf3a] (M97 v1, CLAIM, cluster-
  result checked) and h = 0 [c4630cbc]; the two models agree on slices only (ea4faafd, `missing`).
- What a two-prime unit gives toward Q: it excludes the jets that are integral at a place above p with the guards
  units (M83's Lemmas U, S); everything else is the boundary of Sec. 1.3. More primes, or passing different strata at
  different primes, give no proof (STRATEGY Sec. 2; K84).

### 1.3 Over Q: where each route stops

**(AX0)(i)** (X47, X49, M108, X56; I101, I106, I107, I112).
- Proved: piece B (h = 0) by two K65 certificates [23824c47] (X47 v1); piece A off the curve D(h, s) = 0 by one Cramer
  circuit, a 1769-square minor with exact left relations over Q[h, s] [6957894c] (X47 v2). D is a determinant, not
  expanded; nothing is known about its zero set.
- The one-prime lift of piece A at 65521 closed jet infinity over the torus, the bounded s- and h-edges and the
  rank-two sheet of the g_1-edge [d4dedf66] (X47 v4-7, ACCEPTED (exact at 65521)), the integral torus by the mod-p
  unit (a CLAIM-level input, v3), and at the raw (h, s) corner levels 3-6 integral and a single k4v0 pole of any order
  [0e37d935] (X49 R2 v1-2, v5, ACCEPTED (exact at 65521)) and two single-direction pole strata [3618a90b] (R2 v6-7,
  accepted in outline). Then it stopped (X49 R2, "Stopping"): the method closes a stratum with one unbounded direction
  by a chain of graph comparisons and has no step for several; the corner (h, s) is one of four guard corners, and
  parameter poles and mixed infinity are unpriced. Left at the corner: 156 occupied mixed-infinity cones (R2 v8) and
  40 finite centres of Jacobian rank 13 of 14 with an s-tangent (U46).
- Circuits: every g_1^2 circuit shares two curves C_V, C_13 (M108's check, unrefereed), and the exact s = 0 graph puts
  s into every circuit determinant, whatever its support or target (c1729b41: X56 v2, v4 ACCEPTED (exact over Q,
  relative to model J), v3 ACCEPTED (proved)); so I112's corner certificate fails as posed. Open: the guard-stripped
  reading det = h^a s^b u with u(0, 0) != 0.
- Both routes stop at h = s = 0, "where all core rows lie in (h, s), the s = 0 family of raw zeros passes through, and
  that family reaches raw infinity along its free v0 directions" (X49 R2, "Stopping"). The referee's conclusion: a new
  idea must treat the corner as a whole, not stratum by stratum.

**(AX)(i)** (M93's check, X45, X48, X51; I98, I99, I104, I105, I108).
- M93's prior-art check (unrefereed): W11ALL's boundary at jet infinity is non-empty under every one of 57781
  weightings; before corners and blow-ups it has eight pieces, five x-infinity charts of orders 1, 3, 3, 3, 8 and the
  edges g0, h0, s0 -> 0 of orders 3, 4, 8; its estimate for the whole lift is about 5 %. Its cluster gate answered one
  of four units: the g0-edge unit ran out of memory at 380 GB (and at 128 GB with guard weight 4), the two order-8
  units at 128 GB and at 192 GB with guard weight 4; their plain reruns at 380 GB are still running (`JOBS.md` 11-26
  17:01 to 11-27 06:43; no outcome row yet).
- The g0-edge was then closed pointwise, by valuations at one place above 65521. A bounded low jet with h, s units
  either reduces to an (AX0) stage-9 jet, excluded by Z_0, or gives F5 a negative valuation [00066630] (X45 v3,
  ACCEPTED (proved) as an implication from Z_0; its inputs v1, v2, v4); the residue strata kappa_6 = W2 = 0 (an
  order-two obstruction, a twice-normalised Hensel chart) and the single e5_1 pole close [00f9e6e1] (X48 v1-13,
  ACCEPTED as an implication); and through an exact triangular map between M60's and M40's cores [734d261f] (X51 v1,
  ACCEPTED (exact)) so does M93's whole finite g0-edge [420abca6] (X51 v7, ACCEPTED as an implication). The inputs:
  Z_0 (two primes) and residue tests 1adf35ab, d5eeb896, c4cdbab1 (CLAIM at 65521). The integral h0-edge reduces to
  the decided plane h0 = 0 [20033f92] (X45 v12).
- Open (0ff527cf, `missing`; `swarm/X51/REVIEW.md` Open ends): core poles at the g0-edge with x-infinity (B), the
  h-corner's rank-13 locus and its poles (C1, C2a, C2b), the s0-edge and its corner with g0 -> 0 (D), parameter
  infinity (E), raw poles on the h0-edge, x-infinity. X51's samples give positive-dimensional leading supports for B,
  C2b and D in both cores, and D's closure needs a test of "relative s:g and the symmetric family at s0 = 0"
  (`swarm/X51/pricing.md`; CLAIM at one prime, prices heuristic). A second exporter is also missing (K57).

**(ii-a) first target** (M86, X43; I65, I80, I81).
- On g0 = 6 at 65521 the class t = 3 mod v, h0 = 3 included, is closed (3bf648c8; M86 v10, CLAIM at one prime), with
  two new lemmas: Lemma R with lengths [0ccb5a02] (M86 v1, ACCEPTED (proved)) and Propositions K, V [0a191581] (v3,
  v5). Other classes of the line and the strata (c1)-(c3) are open.
- On the plane, X43's phase 1 (paused, unrefereed; `swarm/X43/pricing.md`): several boundary units closed generically
  by structure; the direct runs of the thick units Bs, rtP, utP ran out of memory at 380 GB, Z2P at 192 GB. Its own
  prices: 2-8 lane-days per thick unit, 1-3 lane-weeks per guard wall, 2-5 lane-weeks for the native line h0 = 0
  (heuristic). X44's odds: 15-20 % for h0 g0 (8h0 + g0) != 0, about 10 % for all of f55883cb (STRATEGY Sec. 2).
- The container does not remove it. Theorem 1 holds with no open input for a field whose data at one crossing lie
  outside pi(E_T(R)) cup (pi(E_A(R)) x {0}) [4fdfb117] (M89 v2, ACCEPTED (exact)); but E_A(R) meets D_ell,0 (a
  certified real E_A jet [5b284e96], M92 v1, ACCEPTED (exact)), and E_A, E_T's trace on s = 0, has 1e4-1e5 points
  (outline and heuristic; K88).

### 1.4 Why the passage to characteristic 0 is the wall

1. **The lift is an equivalent problem, not a shortcut.** At a centre above p the exact condition is to lie off V(I :
   (p theta)^oo); on an exact projective cover, passing every chart at p is equivalent to emptiness over Q, and a
   surviving closed centre on an exact chart is a number-field point (029cccaf, X50 v1-3, ACCEPTED (proved); a
   textbook fact, Stacks 00IA). Lemmas cec55bc5, 2e47fe33, 0ccb5a02, 0a191581 and the valuation arguments (K93) are
   sufficient tests of it (K84). The work is the boundary: every jet that reduces to a pole or a vanishing guard.
2. **Cheap edges reduce to decided statements.** The integral h0-edge of (i) lands on the plane h0 = 0 (d8c90967), the
   bounded g0-edge on (AX0)'s stage-9 curve, where Z_0 decides; each closes by a residue unit. An edge whose special
   fibre holds genuine solutions needs an order argument ((T1) at order k, (T2)); it worked for (AX0)'s bounded s-edge
   (X47 v5: s^4 times a unit in I_q, (T1) at k = 5). Drafter's reading: the strata that stop both lifts are where such
   a fibre meets a second degeneration. The symmetric jets s = 0 solve both systems (c1729b41 (a) for model J; for
   (i), s0 = 0 is the domain of (ii)), and they pass through (AX0)'s corner h = s = 0 and (i)'s s0-edge (order 8, M93)
   and corner D (X51). Near them the question is rigidity of the symmetric family against non-symmetric jets, answered
   only at first order and locally (round 10: X41, 812095de, 5dcb6653).
3. **Several directions escaping at once.** Where the escape is affine in one direction (divided coordinates, a unit
   minor, an exact chain), pointwise arguments close a stratum in seconds to hours (X45, X48, X51; K93). Where two or
   more directions escape together, one or two strict steps leave positive-dimensional necessary systems, no finite
   list of charts is known (X49 R2 v8, "Stopping"), and the Groebner runs tried on boundary units of (i) and (ii-a)
   exceeded 380 GB or are unfinished (M93's gate; X43's thick units; that these are strata of the same kind is the
   drafter's reading).
4. **Certificates over Q are large where they exist.** Two parameters need three bivariate certificates; three have no
   method (K67). X47's circuit reduced piece A to a curve in 71 s, but determinants vanish where the zero set meets
   the boundary: s at the corner (c1729b41), C_V, C_13 and s = -h, degree >= 2600 on h = 3 (M108's check, unrefereed;
   about 10 % for thousands of core-hours, judgment).
5. **Structure localises, it does not empty.** Stage 10 is one identity (Sec. 2.1). What is left is three functions on
   the curve E_T, with no further identity known; emptiness there looks generic (K71, heuristic). E_T has more than
   10^4 points over h = 1 [902f1626] and at least 10219 ends at h = infinity (X42 v3; the count exact, its reading in
   outline), so enumerating it, or lifting through it, is priced below 1 % (X42's check; STRATEGY Sec. 2, judgment).
6. **Reality is unused.** Theorem 1 needs only real data in D_ell; for nested fields A0 may need (AX0)(i) only at real
   jets with h != s and a sign condition (I109, X53 v5), though its Killing step uses all (h, s, g_1) (X49 R2,
   "Stopping"). The unit-ideal programmes exclude complex jets; over R no mechanism is known (K66), and a one-prime
   method cannot use D_ell (R10 I69).

The assessors' odds, all judgments: (i)'s lift about 5 % (M93's check), the (ii-a) plane 10-20 % (X43, X44), the
(AX0) lift 15-20 % before it stopped (`swarm/X49/REVIEW.md`, Continuation), the full Theorem 1 "a few percent"
(STRATEGY Sec. 6). Drafter's reading of the walls together: a larger move would have to act on a corner as a whole
rather than stratum by stratum (X49 R2, "Stopping"), on the rigidity of the symmetric family beyond first order, or
on the real and physical scope, which no programme uses; more primes, more strata of the kinds already closed, or
more of E_T do not act there.

## 2. What the round learned about the structure

1. **Why stage 10 works: one identity (M96, M101, M103, X52).** At an invariant stage-9 jet with h g s != 0 the odd
   system has a level-8 block that absorbs the z-free rows, so F5 never enters (75e0c575, M96 v1-2, ACCEPTED (exact)),
   and a 2 x 2 Schur complement gives S v = L (F1, .., F4) (6cde18ab, v3, ACCEPTED (proved; computer-assisted)): every
   common zero of F1..F4 lies in E_T, with no rank assumption (2755f7f2, v5). On s = 0 the rule is q S (1, -1)^T = L'
   (F1, F2, F3), so (ii-a) at s = 0 localises to E_A (634ee970, M101 v1-6, ACCEPTED (exact); the first-target reading
   on E_A accepted in outline, v9); on g = 0 it is w S (1, -1)^T = L F with w = q + 4hs, so Z_0 lies in V cup P
   (53994033, M103 v1-3, ACCEPTED; V finite CLAIM, P empty heuristic, v6-7). X52 read it as the transfer from the even
   obstruction to the stage-9 odd cokernel, lambda(o) = S v with image ker(Q_9 -> coker C_8) (684e7444, X52 v1,
   ACCEPTED); the linear algebra is standard (snake lemma, Stacks 07JW; Schur complements). U2 is partly explained, U5
   for (i) (M96 v3-6); and by count stage 9 is square in both sectors (5 = 5, 28 = 28), stage 10 the first with excess
   (f04ab334, M100 check: counts CLAIM, the reading heuristic; U38).
2. **The edge g0 -> 0 of (i) is (AX0) (M94, M97, M99, X45).** Into g = 0 the stage-9 jet escapes only along the shear
   chain e5_1, e6_2, e7_1 (68342c39, M94 v1-2, ACCEPTED (exact); pole order <= 2 and (N) automatic where h s kappa_6
   != 0, ec538089, X51 v10); the ends are real (AX0) stage-9 jets or poles of order 2 (b5b9aa4b, numerical); F1..F4
   stay finite and F5's residue is 2240 h s rho C (d6cc5cff, numerical) with rho = 3600 P5/kappa_6 (13108f34, X45 v13,
   ACCEPTED (exact)). So a near-failure at the wall with bounded low jet ends on an (AX0) jet with F1..F4 = 0, which
   Z_0 excludes (bb37a100, X51 v10, ACCEPTED as an implication). Physically, g = W(0)/2: the edge is a zero of W on
   the symmetry line running into the crossing, A0's configuration (`swarm/M94/result.md` Sec. 0 items 2, 6), and
   kappa_6 = 30 g'(x0) is A0's simple-zero condition (68342c39; M106 v10, ACCEPTED (exact over Q)). Real (AX0) stage-9
   jets with s != 0 exist (6aa2ca0d: 14 certified, M94 v9, M97 v3; the simple zero enclosed at one of them, numerical
   at the others), so (AX0) needs stage 10.
3. **Containers (M89, M92, X42).** The restricted container (4fdfb117) and its limit (5b284e96, K88) are in Sec. 1.3.
   A weighting never shrinks a zero-dimensional ideal, so E_T's ideal is walled by degree (X42 v1, in outline); asking
   that two functions have no common zero on E_T was mis-posed, since generically they have none, and the real
   statement, 09dced9c, needs no E_T (v2). E_T's conditions lie in the radical of (i)'s ideal on h g s != 0: (i) never
   needs E_T as input (I97).
4. **Closure and dictionaries.** Stage-9 closure adds no condition where the crossing locus has its expected dimension
   (36dd3176, M95 v1, ACCEPTED (proved); the expected dimension measured, CLAIM, v3-5); I27 is closed. The
   identification nr2 = q/2, ni2 = -r/2 is exact for all s0 (e78f3c05, M89 v1). Zero torsion g0 = 2h0 is a boundary
   jump of (ii-a)'s chart N, by a 2 x 2 determinant 8 h0 tau (71ee0c04, M98 v1, ACCEPTED (exact)); that it is the only
   one off the guards is a census (M98 v5, CLAIM); U34 is explained, U31 narrowed.
5. **Pressure by counting (M100, X46).** An expected-dimension count (dual-number Jacobians mod p) targets (AX_p) at
   stage 11 with margins 6 for (i) and 8 for the (ii-a) first target over five parameters; stage 10 cannot settle (i)
   with pressure (028c727c, M100 v5: ranks CLAIM, the target heuristic, accepted as planning). Pressure adds only even
   unknowns at the crossing (67e22ac9, X46 v1, accepted in outline), so no pressure container exists at stage 9 or 10
   (X46 v4: heuristic, one of its two conditions still open; I102 did not work).
6. **The backbone reviewed (X50, X52-X55).** Standard pieces are now cited, not proved (`rules/COMMON.md`, the user).
   New and not textbook: the C^1 regularity of the witness (e3a277c0) and "W is not the zero germ near a
   strict-extremum closed axis" (a3061058, X53 v2, ACCEPTED (proved)). Second jets move at stage 9 even for elliptic
   jets, so (AXG'_9) for curves is refuted (395fa4f1, X55 v1, ACCEPTED (exact)) and Theorem G for curves needs stage
   >= 10. The S_536 monodromy lacks the generic degree bound 536 (13abce5a now partial, X54 v2; I114).
7. **Infrastructure (M90, M91, M104, M105, M109).** Weighting the guard (Rabinowitsch) variables in the Kummer
   substitution cut (ii-a)'s plane from 7 h 22 / 184 GB to 21 min / 12 GB (M104 v3; the time partly a node factor) and
   let (AX0)(i)'s volume close at guard weight 16; g = 4 is the default with a two-weight line check (K70; 4a7cd524,
   M105 v1-3, ACCEPTED). msolve master is suite-gated and fail-closed (M91, K81); qslib.singular (2a76debd, M90); an
   offline Stacks mirror (M109).

## 3. Surprises, and what did not work

Surprises:
- Three-parameter systems are cheap mod p: W11ALL in 14-28 h, where round 10 had priced three symbolic parameters at
  about 200 days on one node at 600 GB (`rounds/R10/STRATEGY_i.md`, Route D; heuristic); (AX0)(i)'s volume in 3.5 min,
  the third parameter costing less than the second, 20-50x below M88's factors (U42; M106 v9).
- The plane h0 = 0 at stage 11 in minutes, found by a referee (I95), while the stage-10 route ET0 ran 34 h on 380 GB
  nodes without an answer.
- The edge g0 -> 0 of Theorem 1's (i) is Theorem A0's configuration, and the edges of the lift that close cheaply are
  those that reduce to decided statements (Sec. 1.4).
- E_A(R) meets D_ell,0: the restricted container does not make the first target unnecessary (M92).
- The exact criterion behind M83-M86's lifting lemmas is a textbook result (X50); the obstruction to a corner
  certificate for (AX0) is a theorem (X56).
- X49's closure of the k3v3 = 0 corner branch was an evaluation error (rank 13, not 14; X49 R2 v3; U46).

What did not work (scope in brackets):
- Route C, Z finite (M87; dropped on cost and payoff, walled at the edges at leading order; I76) [as posed].
- E_T or E_A enumerated, and a route to Q through E_T (X42, M92; I97, I70) [as posed; below 1 %].
- I27 (M95), I86 (M102), I87's premise (M101), I102 (X46), I106 (M108, unrefereed), I112 as posed (X56), I83's chain
  chart (X45: not needed for the bounded stratum, its special fibre stopped at 58 GB) [each as posed].
- M93's gate: the g0-edge unit out of memory at 380 GB, the order-8 units at 128 GB and 192 GB weighted (their 380 GB
  reruns still running) [W11ALL's boundary units with three parameters]; X43's thick units by direct runs (380 GB; Z2P
  192 GB) [(ii-a) plane, 65521]; X49's corner gate, twice [(AX0)(i)'s lift at the raw (h, s) corner].
- ET0, (i) at stage 10 on h0 = 0: charts e24, e32 `[1]` at both primes, main2B at 65521 (M88 v6-9); the full plane
  cancelled at the memory limit [344bb284; not needed for Theorem 1].
- Q2PLANE, the stage-10 second-order class on the normalised resonances: out of memory at 380 GB at 65521, and the
  65519 run cancelled unanswered after 19 h 34 at 740 GB; dropped (the user, 27 Nov 07:51); no weighted variant closed
  its lines (M104/Q2L) [bb4140b9 stays open].

## 4. Open ends

Round 12's `IDEAS.md` (X57; table `swarm/X57/table.md`) carries I65, I89-I92, I103, I109, I110, I113, U44-U46 and
the new I115-I126, U47; round 11's file closes the rest (tried or set aside, with merges into I115, I117, I65). The
entries below are round 12's; open statements of the graph are named by their facts.
- (AX0)(i) over Q: piece A on D(h, s) = 0 (ea4faafd, `missing`), above all the corner h = s = 0 as a whole: I119 (one
  rational identity for a whole guarded chart), I120 (rigidity along the symmetric boundary family), I115 (the
  determinant at the surviving pole's residue direction), I117 (simultaneous poles against the projective closure of
  the boundary family); U45, U46. Also I122 (a regular coordinate at a simple zero of W on a nested axis), I109 (the
  nested scope), I92 (Z_0 over Q through V and P); the dictionary between model J and M40's model; a second checker
  for 6957894c's left relations (`RESULTS_REVIEW.md` Open ends 3).
- (AX)(i) over Q: the lift's open strata (0ff527cf, `missing`: corners B, C1, C2a, C2b, D, E, the s0-edge, raw poles
  on the h0-edge, x-infinity), through I117, I119, I120 and U47; a second exporter (K57); 13abce5a's degree bound
  (I121 takes up its finite bases).
- (AX)(i) and the first target on their real domains: I121 (real jets counted with signatures), I116.
- (ii-a) first target: I65 (X43's plane programme; X43 paused for nr3wt and A2FLAT, then its referee), I118.
- Cluster and checks: d8c90967's two Singular non-unit controls and a short check recording the four Singular runs
  (`JOBS.md` 11-27 15:58); M93's order-8 gate units at 380 GB, still running; 6770bf8b's second leg
  (`RESULTS_REVIEW.md` Open ends 1).
- Pressure: I123, I124, I89-I91, I103, I110; U44. General vacuum: I125, I126, I113.
- Theorems B, G, G*, Q3-Q9: unchanged except the C^1 regularity (e3a277c0) and 395fa4f1.

## Review

Refereed: `rounds/R11/RESULTS_REVIEW.md`.
