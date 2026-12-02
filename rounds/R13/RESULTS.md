Last updated 2026-12-01 22:35 by the record drafter of round 13 (Claude Opus 5.5), with the referee's corrections

# Rounds 12 and 13: what we understand now

Rounds 12 (never closed) and 13, from the last merge 7f3423a (27 Nov 17:03) to 9f60088 (1 Dec 21:29). Lanes:
`rounds/R12/LANES.md`, `rounds/R13/LANES.md`; results in `swarm/<ID>/result.md` or `swarm/<ID>/lane/result.md` (M119:
`lane/RESULTS.md`; M112, M115: `REVIEW.md` only). Grades from the reviews: "M126 v22" is verdict 22 of
`swarm/M126/REVIEW.md`, "X59 R2" is `swarm/X59/REVIEW_2.md`, "fact n" a review's proposed fact n. This record's review:
`RESULTS_REVIEW.md`. Not used below (unrefereed): `STRATEGY.md`, `astra_ultra_assessment.md`, `FORCE_BALANCE.md` (here),
`swarm/X58/strategy.md`, X43's bulletin CLAIMs (X43 dropped 28 Nov), astra-AXp; X64 and X65, which ended after this span
(72cfa65, 1768d50) and are being refereed.

**In one paragraph.** The rounds took the jet route for (AX) as far as exact certificates go, then left it. Mod one
prime the (ii-a) first target holds at every real (h0, g0) with g0 != 0; its exact certificate (CERT21D) was running at
1 Dec 21:45 (Sec. 2). If it passes, Theorem 1 needs only (i) (over pi(E_T(R)) [30948700]), and (i) is exact off an
implicit closed set Z [fc3ae9bc]; what remains are the real points of Z in D_ell, which exact methods reach only on
lines and at points. On 30 Nov the user turned to geometric arguments for (N) and (N_sigma), the conclusions of
Theorems G, G* and 1 without their finite inputs. That route proved them on several open classes and showed that a
proof must use the definiteness of the metric. Its way through the W -> 0 limit closed one sector and ended: the
limit's mechanics does not lift to W != 0 (X63 v1-3); the referees of X62 and X63 recommend stopping, as does X59's
second referee once a_F = a_G = 0 is closed (which X62 did). Its next questions at W != 0, (R4) and where positivity
enters, went to X64 and X65.

## 1. What changed in the picture

### 1.1 The jet route, 27-30 Nov

- **Clean statements, the same wall.** Agents given only a self-contained statement (the user's experiments)
  re-derived in two hours or less what the graph had, with little new: the (ii-a) first target exact at stage 15 off
  an implicit closed set [dfb7c033] (M112 addendum v4-5, ACCEPTED, new); (AX0) exact at stage 9 generically, new only
  at that stage (M115 v6-7 [71150cf1, bbc9d5c5, 074c2da5], ACCEPTED); (i) at stage 10 at four exact points, one on
  h0 = 0, with Z inside an explicit hypersurface (M119 v2-6 [f8db61a8, 344bb284, fc3ae9bc], ACCEPTED). Each stopped
  at the real exceptional set (M119, "What it answers").
- **Hidden gradings make lines cheap.** A weight variable kappa for M112's stage-15/17 equations (M120), eps = kappa^2
  of weight 2 for M119's stage-10 numerators (M123 v4 [dde531f1]), then Dixon lifting, give certificates that a
  standard-library checker verifies (M120, "Tools"; [30c53de1, 920606a2]). Exact, all ACCEPTED: the (ii-a) first
  target at stage 15 on all of h0 = 0 [1656a3b7] (M120 v1), at stage 17 on g0 = -2 h0 and g0 = 8 h0 [c7ef351f]
  (v2-3), on the plane for two sub-families of jets (v4, v6; notes of [7be14893]); (i) at stage 10 on eight lines
  through the origin [5be0037f] and four affine lines [7773d0ac, 0ffe66e9, 1de2d8ff] (M123 v1-2), at stage 17 on three
  lines, two in h0 = 0 [84837dc3] (M120 v7-9).
- **Two parameters:** for (i) an exact plane would need Macaulay matrices of about 200k x 200k (M123, "Short answer";
  an estimate), out of reach in this form; for (ii-a) the universal identity exists mod one prime first at degree 21,
  three above the lines (M120 addendum, CLAIM [7be14893]), and CERT21D is its exact certificate.
- **Wrong:** M123's brief premise "no grading", from M121's first test: it holds only without a homogenising
  variable, and M121's own premise stands (M123, "What it answers", premise check; Errors 5). The universal identity
  at the line degree 18: mod p there is none at 18-20 (M120 v11, CLAIM); it first exists at 21 (addendum, CLAIM).

### 1.2 The geometric route, 30 Nov - 1 Dec

M125 was dropped after ten minutes; M126 ran overnight, X59-X63 followed on 1 Dec. The target is (N) [2f15dd88]
(`statements/N_closed_axis.md`): the closed-axis conclusion of Theorem G [6493f896] / G* [d9e8e3c6] without (AXG'_L) /
(A*_L); (N_sigma) [7f470209] is that of Theorem 1 [c288533e] without (AX) (M126, "Relation to the graph").

- **(N) and (N_sigma) on open classes:** near nondegenerate Killing axis jets (M126 Thm 5, v8 [07a01a20]), for
  quadrupole-free arcs (Thm 6, v5 [5c076437]), near symmetric helical Killing jets in the symmetric class (Thm 7, v12
  [fca6d7dc]), for analytic families from an axisymmetric field (Thm 8', Cor. 7.7, v16 [eb26a91d]), all ACCEPTED; near
  the circle for fields bounded on a fixed tube (Thm 13, v22 [bebcf961], in outline, new); with no bounds, near every
  noncircular analytic closed embedded spherical curve (X60 v6 [545314ce], ACCEPTED, new), in neighbourhoods that
  shrink at the circle.
- **Positivity must enter:** in R^{2,1} a pair with closed axis and h_F < 0 exists (M126 Thm 2, v2 [1120cdc4],
  ACCEPTED). The loop identity (S4.1) [4e61c220] is correct, but its equivalence with (N) is a restatement (v6; section
  "The loop identity", (1)).
- **The reduced problem:** levels <= 4 are three real ODEs and one conserved function (M126 Prop. 7.1, v9
  [7f4c1a9f]); whether they have real non-Killing solutions is (R4) [da2ce361] (M126 open question 1).
- **The degenerate axis** (`statements/degenerate_axis.md`). Every periodic solution with a_F = a_G = 0 is a circle (X62
  v7 [409e2084], ACCEPTED), by X59's dilation drift (X59 v6 [bc616f4f]) and a transcendence argument (X59 R2 v8; X62 v2
  [642cf922, 379126e2]). The first equation alone has noncircular closed solutions (X59 fact 8 [21721278]: the referee's
  families solve it exactly; their closure is numerical), so level 3 alone cannot decide. Open: (a_F, a_G) != 0 apart
  from special classes [7e947c5b] (X62, "What it answers"; ellipse images and spheres are circles for all seven
  constants, X62 v15, v12 [4bdb6ed3, 59fe5345]), in particular the stellarator-symmetric limit a_G = d_FG = 0, a_F != 0
  [a385a5cf], where noncircular closed returns of the reduced system fail only the real equation (X61 v3 [15ea52c8],
  numerical, ACCEPTED) and a finite search found nothing (v5 [e113248d], CLAIM).
- **Where it ended.** At W != 0 level 3 carries a work term whose curvature is c u^2 times the hyperbolic area form,
  c = W_0/4 [bfab2817], and, where M != 0, no finite-order local first integral [7fe43306] (X63 v1-3, ACCEPTED; the
  deformation and energy-rate parts of v3 in outline): X59's mechanics is an artefact of the limit. A limit theorem
  gives (N) only for small W with bounded constants, and only after a bound-free scaling step at level 4 that nobody
  has (X60 open question 3 [15799ba1]). Stop: X59 R2 ("Progress or patchwork?", after one elimination lane that X62 made
  unnecessary), X62 (Next steps 2), X63 (Next steps 1-2: attack (R4) directly).
- **Wrong:** the variational and integrable lead (the system is overdetermined, X62 summary); "a level-3 sign criterion
  survives" (be3d255): it is level 2 and holds on a closed field line of any vacuum field (X63 v6, Errors 1 [db986b4a]);
  X59's first target, accepted in outline [6fe77f98] but soft under its C^11 hypothesis (X59 Summary, "What it
  answers"). The X59 and X62 briefs pointed the wrong way for these reasons (their "What it answers").
- **Round 3 again.** M126 re-derived near-axis results that were in the graph only through Q8 (M126, "Relation to the
  graph"); this close entered them, with edges both ways: M23 Thms 2-3 [5b666e97] (M126 Thm 4, Prop. 7.1 [64f35a61,
  7f4c1a9f]), Lemma 4 [b353ee87] (Thm 5 [07a01a20]), Lemma 5 [999338b7] (Thm 6 [5c076437]), X28's near-circle
  transform [cfe5763e] (Prop. 7.8(d), Thm 9(i) [58c23834]).

## 2. What the theorems still need

| Theorem | Open input | State | Where it lives |
|---|---|---|---|
| 1 [c288533e] | (ii-a) first target at finite stages [97361f4f] ([f55883cb], stage 10, stays open as stated) | exact on h0 = 0, two lines, generically (Sec. 1.1); everywhere with g0 != 0 at stage 17 mod p (CLAIM [7be14893]) | CERT21D (31130767, running at 1 Dec 21:45, 25 h 52 of 48 h; ba53b1a); if it passes, the container form [30948700] has no open input (M120 addendum, "What it means" 2; `swarm/M120/PROOF_B.md`) |
| 1 | (i) [f785685f] | exact off an implicit Z inside an explicit hypersurface [fc3ae9bc], on lines [5be0037f, 7773d0ac, 0ffe66e9, 1de2d8ff, 84837dc3] and points [f8db61a8, 344bb284]; the real points of Z in D_ell undecided; two planes mod 65521 [ee476e90] | all of h0 g0 s0 != 0 mod p at stage 10: FAMILIES chart_h1 failed, not resubmitted (M123 open question 1); a route to open sets, untried: M123 Next steps 3; h0 = 0 [344bb284] |
| A0 [881d8f5d] | (AX0)(i) on D(h, s) = 0 ([ea4faafd]'s `missing`; the part off the curve is [6957894c]) | unchanged; M115's stage-9 facts [71150cf1, bbc9d5c5, 074c2da5] leave it so (M115, Short answer) | M108's review; `rounds/R11/RESULTS.md` Sec. 1.3 |
| A_p [190c9e49] | (AX_p) [5120c321] | unchanged | astra-AXp, no review |
| (N) [2f15dd88], (N_sigma) [7f470209] | themselves (the conclusions of G/G* and 1 without (AXG'_L), (A*_L) and (AX)); partial | proved on classes: the parts of [2f15dd88] and [fca6d7dc] (Sec. 1.2); (R4) [da2ce361] and thin tubes [9ff16166] open | (R4): M126 open question 1, X64; positivity: M126 v2 [1120cdc4], X60 Next steps 4, X65; Thms 12-13 to ACCEPTED [0b48df7e, bebcf961]: M126 Next steps 2; level-4 regularised limit [15799ba1]: X60 open question 3; the near-axis form: Q8 [4b1dee36]; degenerate axis [7e947c5b], stellarator-symmetric limit: X62 open question 1 (stopped) |

## 3. Observations across lanes

1. **Why small systems decide (unexplained).** A 29-equation subsystem at stage 15 decides in minutes what full stage-10
   systems decide only at great cost (M112, "Ideas and unexplained observations" 6: "are hard"); M119's rank deficiency
   is exactly the length at infinity (M119 open question 4); the universal degree is the line degree plus 3 in two
   models and in the real system, mod p (M120 open question 2, addendum); module span and ideal differ at bounded degree
   (M123 open question 6). One structure at infinity may explain all four (the held lane "theory of the cokernel at
   infinity", `rounds/R13/LANES.md`).
2. **Two gradings, never compared.** Is M120's kappa the scaling of M123's eps = kappa^2? M123 asks to check first
   (open question 5, Next steps 4: one hour); if not, degree 21 may not be the lowest for CERT21D's statement. M127
   (launched 1 Dec 21:53, 7dd095c) checks it.
3. **No exceptional set on any family tested** (exact on lines and rays; on planes and cones mod p, M123 Errors 1;
   M120 and M123, "What it answers"): on the jet route the obstacle is the size of certificates, not the geometry.
4. **Symmetric jets are where every method weakens.** The symmetric jets of (AX) and (AX0) contain exact helical Killing
   fields (M119 v8; M115 v8). Within levels <= 4 every symmetric Killing jet has a first-order deformation (M126 Lemma
   7.2, v11): by M126's referee, that is why the stage-11 injectivity at symmetric jets [5dcb6653] must use higher
   levels ("Relation to the graph"); Thm 7 needs jet order 12, not 11 (M126 fact 5). In round 11 s entered every Cramer
   determinant over Q[h, s] of (AX0)(i)'s model J at stage 10 [c1729b41] (X56 v3; guard-divided columns not covered).
   Here the stellarator-symmetric limit with a_F != 0 is the one stellarator-symmetric degenerate-axis case left (X61;
   X62, Important), next to the non-symmetric sector (a_F, a_G) != 0 [7e947c5b].
5. **One hyperbolic plane.** M126's level-2 curve (Thm 3), X59's mu and X60's limit curve are one curve in H^2 (X60,
   "Tools and techniques"); X63 develops it (v7). Ellipticity is a rotation centre there (X60 Next steps 4; X63 v8),
   and X63 open question 2 is the one named place where X63's criterion (10)-(13) could meet levels >= 3.
6. **Overdetermination, not integrability.** The limit's "integrals" came from overdetermination (X59 R2, Summary and
   Important, with v11's mod-p evidence, CLAIM; X61 v1, heuristic; X62 Summary), made a proof by transcendence (X62
   v2). At W != 0 levels <= 4 are a determined flow on nine dimensions plus one constraint (M126 v9 [7f4c1a9f]; X63
   Summary): X64 asks whether the prolonged constraint leaves the Killing family.
7. **Level 2 is free; level 3 is not enough.** Level-2 sign criteria see only what linear dynamics excludes (X63,
   "What it answers"); level 3 admits noncircular closed limit curves (X59 fact 8 [21721278], closure numerical) and
   loses rank on hyperbolic geodesics (X60 open question 2), though it decides near noncircular spherical curves (X60
   v6 [545314ce]). The decisive content is at level 4: Phat in the limit (X59, "Important"), (R4) at W != 0.
8. **The circle and high frequencies.** X60's neighbourhoods shrink at the circle, Thm 13 needs a tube bound, X59's
   first target is open in weak norms (X59 open question 4; at a_F = a_G = 0 the circle is isolated in C^0 [9b6d2132]
   and the sector is settled [409e2084]). No result covers a neighbourhood of the circle without bounds (M126 open
   question 3 [9ff16166]; with bounded multipoles but no frequency bound, X59 open question 5); whether X60's
   neighbourhoods and Thm 13 combine uniformly is X60 open question 5.

## 4. Also in these rounds

- The new process from 28 Nov (M116, M118); the knowledge base replaced (M117), then lessons dropped (29 Nov); this
  close entered M117's list of results outside the graph (`swarm/M117/RESULTS_NOT_IN_GRAPH.md`; groups Q5 class (b),
  Q6 exceptional data, Near-axis (round 3), Degenerate branches, Early constructions, (W)); resumable cluster tools
  (M122, M124).
- M93's gate ended: the g0-edge, ni3-vertex and s0-edge units of W11ALL's lift ran out of memory at 380 GB (M93 v6;
  `rounds/R12/JOBS.md` 11-27 17:39, 22:23). On 30 Nov a 727 GB core dump filled the scratch quota and failed
  CERT21D's first run, FAMILIES at 65521, five LINES and PLANE2 (`rounds/R13/JOBS.md` 11-30 19:40).
- The short reviews of M93, M107, M108, X43's check and M109 already made the graph changes they propose (31c0dfc);
  this merge added M93's CLAIM measurements as [5adf6cb4].
