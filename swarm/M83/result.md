Last updated 2026-11-23 20:26 by M83 (Claude Fable 5.2)

# M83 result: from the mod-p UNIT of the (ii-a) first target to a proof

Stopped at the time budget. Evidence words of `rules/COMMON.md`. Nothing here is refereed; checks by two engines
or two charts inside the lane are "internally checked". (ii-a) (fact f55883cb) is NOT proved; no fact changes.
Lemmas and skeleton: `theorem.md`. Memory: `NOTES.md`. Scripts `work/`, logs `runs/` (commands in their headers),
regenerable data `scratch/` (ignored by git).

## 0. Answer to the brief's question

**Is the escape at infinity closable by mod-p checks at one prime, uniformly over the plane, and what else blocks a
proof?**
- **Not by mod-p checks alone, at any point** (an elementary example, written, not refereed: `theorem.md` Sec. 2
  Remark 2; the ideals (tau^2 - p) and (tau^2) agree mod p). Every use of a local length test needs one input from characteristic 0.
- **But the input is small and of a fixed kind**: flatness over Z_(p) of the order-k boundary ideal J_k, which
  depends on the k top weighted pieces of the rows only (k = 1 where "L0 = 0", k = 3 at the place of the gate). It is
  checked by Groebner data on those pieces (`theorem.md` Lemmas F, G, G'), and (T1), the mod-p half, is also a
  statement about top pieces (k + 1 of them); the boundary analysis does not use the UNIT.
- **Uniformly**: off a special locus, yes, per direction. Done for one direction on one line: for w = (2, 3, 1, 1, 1),
  chart nr2, **every parameter point (t, 6) with t algebraic, integral at a place v above 65521 and not congruent to
  0, 1, 2/3, -3/4 is closed** (CLAIM; Sec. 3, item 6; the same at 65519). The place h0 = 31962 of the gate is among
  them.
- **What blocks a proof** (in this order): (1) the list of escape directions (a fan of charts covering all
  valuation vectors) is not computed; (2) the special loci of each direction, where arcs leaving the
  special curve need their own local analysis in mixed characteristic (here the lines g0 = 6h0 and g0 = 9h0, seen on
  three lines; the first is probably a coordinate artefact, the second a change of chart: Sec. 6);
  (3) the same statements over Q(h0, g0) instead of Q(t) (plane-sized exact computations on top pieces); (4) the
  parameter strata (c1)-(c3), not analysed; (5) hypothesis (H0) (the rows over Z_(p)), a finite check not run.
  None of them is known to fail. (2) is where a real wall could be (a degenerating thick component, as M46's O*
  was); the two special lines found so far do not look like one.

## 1. The gate (h0 = 31962 on g0 = 6 mod 65521): answered, CLAIM

Chart of weights (2, 3, 1, 1, 1) (the pole orders (4, 6, 2, 2, 2) are twice these). Files: `runs/gate1_N10_s1v.txt`,
`gate2_N10_s1v.txt`, `gate_ms_N10.txt`, `gate3_N9_*.txt`.
- The L0 > 0 set is the generic boundary structure of the stage-10 rows in this direction (at every t tried, and by
  check 4 at every t but the special values): the top forms
  contain only a2v, s1v, nr2; components C_a (reduced), C_b at (a2v/s1v^2, nr2/s1v) = (-3/16, -3/16) for every t
  (multiplicity 4, curvilinear along a "ghost curve" tangent to the boundary) with an embedded line; multiplicity 5,
  tau^3 in I(t), tau^2 not in I(t). Same leading ideal at t = 31962 as at generic t (Singular and msolve, charts s1v
  and nr2).
- The escaping stage-9 sheet lands on C_b, on the embedded line, at (y_a2v, y_a3v, y_nr2, y_nr3) =
  (-3/16, -7598, -3/16, 12883) (two charts agree). The stage-10 ideal has nothing extra there.
- So it is not an obstruction tied to a component of the drop locus. The reduced-boundary Lemma E cannot apply
  anywhere in this direction; the thick form (Corollary T with J_3) does, and the place is closed by item 6 below.
- Consequence for the plan: the census of escape places of V9 is the wrong unit of account. The boundary zeros of
  the stage-10 top forms exist over every parameter point; the proof treats all of them, direction by direction.

## 2. The lemmas (`theorem.md` Sec. 1-5; complete written proofs, unrefereed)

- Lemma U (what a UNIT excludes). Lemma N (Nakayama step) with Corollary T (thick boundary: theta^k in I + pS and
  S/(I + theta^k) without p-torsion give theta^k in I), Corollary E (M46's Lemma E with L0 = 0 over Z_(p)), Corollary
  R (rigidity along L from the rank of the normal Jacobian). Lemma F / F' (flatness from Hilbert functions; families).
  Lemma G and G' (flatness from a Groebner basis with integral coefficients; G' needs only a monic integral G that
  is a basis of its own ideal, contains J, and has the leading ideal of J mod p). Lemma V (a non-integral zero
  reduces to a boundary zero of a weighted chart). Lemma I (integrality, complete-intersection form, with the
  family version N(Pbar) = N(eta)).
- Corrections to the brief's reading: (a) "L0 = 0" needs no radical: it is k = 1, C = (top forms, tau), and the
  flatness asked is that of the top-form scheme; (b) comparing leading ideals mod p and over Q is NOT a flatness
  criterion without integrality of the basis (counterexample (x(px - 1), p(px - 1)), the same as for the
  integrality lemma); (c) the integrality lemma is not a stratum of the proof: Lemma V sends every non-integral
  zero to a boundary point whether or not the parameter lies on the drop locus.

## 3. Finite checks run (p = 65521, line g0 = 6, h0 = t; all CLAIM)

| # | check | result | files |
|---|---|---|---|
| 1 | stage-10 chart ideal at t = 12345, 777, 31962, 32763 | dim 2, mult 5, tau^3 in I, same leading ideal; msolve = Singular; charts s1v, nr2 | `runs/gate1_N10_s1v.txt`, `gate_ms_N10.txt` |
| 2 | stage-9 limit point at t = 31962 | one embedded point on C_b; two charts agree | `runs/gate3_N9_*.txt` |
| 3 | (n1): rows on nr2 = 0, t an unknown, guards inverted | unit ideal (msolve, Singular) on the line g0 = 6 and on the lines A, B of check 11: stratum (n) void on three lines | `runs/n1_line.txt`, `runs/n1_other_lines.txt` |
| 4 | J_3, J_4 as families over the line (msolve, block order), chart nr2 | same 15 minimal leading monomials; leading coefficients vanish only at t = 0, -3/4, 1, 2/3; same at 65519. So (T1) with k = 3 and the generic leading ideal at every other t0. One engine for the families (msolve); Singular agrees pointwise at the values tried, special ones included; Singular's own family run did not finish in 70 s | `runs/jk_family_N10.txt`, `jk_family_N10_k4.txt`, `jk_family_checks.txt`, `jk_family_sing.txt` |
| 5 | rows over Q (three top pieces) | reconstructed from 8 primes, validated at 4; denominators prime to p. Not exact data (a run of the generator over Q would be). Exact spot check: the four core polynomials over Q without a4v, a5v, a6v (c0, c4, c10, c22) are rational multiples of the reconstructed rows r0, r3, r8, r18 in every term of the three top pieces | `work/recon_rows.py`; `scratch/rows_Q_w23111_K3.json`, sha256 b97e3c46...; `work/h0_spot.py`, `runs/h0_spot.txt` |
| 6 | **Lemma G' over Q(t)**: G from 28 primes; std(G) keeps the 14 leading monomials; all generators of J_3 reduce to 0 mod G (Singular over Q(t)); leading coefficients = products of t, t - 1, 3t - 2, 4t + 3; integer denominators with primes 2, 3, 5, 7, 17, 29, 37, 61, 67, 12756917 | (T2) at every t0 mod 65521 other than 0, 1, 2/3, -3/4, for arcs on the line; with 4: no zero over (t, 6) escapes at v with nr2 of maximal (2,3,1,1,1)-rate, for all such t | `work/recon_gb.py`, `runs/recon_gb_nr2_k3.txt`; `scratch/G_Q_nr2_K3.json`, sha256 1c15655a...; cross-check: G(t0) and Singular's own std over Q of J_3(t0) generate the same ideal at t0 = 7, 31962, 5/2, -1/3, 123/7 (`runs/check_gb_point.txt`) |
| 7 | Lemma G over Q at t0 = 7, 777, 12345, 31962, 5/2, -1/3, 2/3, 1 | (G1), (G2) hold at all eight; at 2/3 and 1 with the special leading ideals | `runs/exact_point_nr2_k3.txt` |
| 8 | special values, whole line mod 251 and 257 | 10 and 17 values for the weighted-homogeneous J_3^h; in the charts on nr2 != 0 only 2/3 (and 1) | `runs/scan_special_small.txt`, `gate1_N10_special251.txt`, `j3_lm_special251.txt` |
| 9 | leading ideals of J_3, J_3^h, J_4^h at five primes, four t | all equal (superseded by 6) | `runs/j3_lm_primes.txt`, `jkh_lm_primes.txt` |
| 11 | J_3 (and J_4 on line A) as families over two more lines mod 65521: A (h0, g0) = (5, t), B (1 + t, 2 + 3t); chart nr2 | the same 15 minimal leading monomials; leading coefficients vanish only on the guards and where g0 = 6h0 or g0 = 9h0 (A: t = 30, 45; B: t = -4/3, -7/6), as predicted from the line g0 = 6. So on three lines the special locus of this direction is the pair of lines g0 = 6h0, g0 = 9h0 | `runs/jk_family_other_lines.txt` |
| 12 | chart nr2 of M72's weights (2, 4, 1, 1, 2), full rows, at t = 12345, 16089 (an escape place with these weights), 31962, 32763 | the same at all four: boundary of dimension 1, multiplicity 7, tau^4 in I(t), tau^3 not: order k = 4, and 16089 is not special either. This chart contains the cone of check 6 and the measured sheet types (2,4,1,1,2), (4,6,2,2,2), (6,11,3,3,4), (2,3,1,1,1); its families J_4, J_5 were not computed (J_2 took 110 s, J_3 more than 1 GB) | `runs/gate1_N10_w24112_nr2.txt`, `runs/survey_chart_nr2.txt` |
| 13 | joint gradings of the top pieces with the parameters (plane rows, supports; exact linear algebra) | the top forms alone are jointly homogeneous with (h0, g0) (two gradings, for both weight vectors); with the first sub-top piece included, only the w-grading is left. So J_k, k >= 2, over the plane is not the scaling orbit of J_k over a line: the plane needs its own computation | `work/joint_grading.py`, `runs/joint_grading.txt` |
| 10 | core over Q: scaling symmetry in (h0, g0, jets) | none (the exponent-difference matrix has rank 10 = the number of occurring variables; exact, sympy) | `work/grading.py`, `runs/grading.txt` |

## 4. What failed, and unfinished runs

- Unfinished (local limits; not results): `runs/n1_plane.txt` ((n1) on the plane: stopped by the lane at 4.2 GB
  after 19 min, 3 threads); `runs/jk_plane_k3.txt` (J_3 over the plane: OOM at the 3 GB cap after 2.5 min);
  `runs/exact_family_nr2_k3.txt` (Singular std over Q with t an unknown: no answer in 23 min; superseded by
  check 6); `runs/jk_sym_N10_s1v_k3.txt` (Singular over F_p(t): killed after 13 min; superseded by check 4);
  `runs/survey_chart_nr2.txt` (other weight vectors: only w = (2, 4, 1, 1, 2), k = 1, 2 done: J_2 != J_1, so the
  order is at least 2 somewhere in that chart; stopped to free memory); `runs/n1_subset.txt` (subsets of rows are
  harder than all 23: stopped); `runs/jk_family_other_lines.txt` (line B, k = 4: stopped by the 900 s limit);
  `runs/jk_family_orders.txt` (other orders of the chart variables: all far heavier than the default, stopped);
  `runs/jk_family_sing.txt` (Singular as second engine for check 4: no answer in 70 s for k = 3 and k = 4).
- First attempt of check 6 with 8 primes: coefficients at the reconstruction bound, verification failed as it
  must; discarded (noted in the log header).
- Not done: (H0) (the generator over Q); the fan of directions; (c1)-(c3); the stage-10 rank along L on the five
  lines (b1f6d4ba) and the mod-p form of 5dcb6653; T3 on the plane. With the ratio-chart formulation the last two
  are replaced by (n1) (`theorem.md` Sec. 6), which holds on the line.

## 5. Pending cluster requests

None registered. Two are prepared in `cluster/README.md` (N1PLANE, JKPLANE), with commands and what each answer
means; the brief allows a request only as the last step of a skeleton, which this is not yet.

## 6. What this says about the structure (heuristic unless marked)

- The stage-10 rows have, in direction (2, 3, 1, 1, 1), a boundary scheme that does not depend on the drop locus of
  the stage-9 cover: the escaping stage-9 sheet at 31962 runs into a thick component that is there for every
  parameter (CLAIM, Sec. 1). Escape of V9 and solvability of stage 10 near infinity are separate questions.
- The two boundary components over Q(t) on g0 = 6, chart nr2 (`runs/top_components.txt`; Singular over Q(t),
  reconstructed rows): C_b: (a2v/nr2^2, s1v/nr2) = (-16/3, -16/3); C_a: (a2v/nr2^2, s1v/nr2) = (-76, 68)/(9t - 6).
  So C_a leaves the chart exactly at t = 2/3 (g0 = 9h0): this special value is a change of chart, not a degeneration
  of the thick component.
- The other special value, t = 1 (g0 = 6h0), is probably an artefact of the coordinates of the chart nr2 (CLAIM
  for the mod-p half): in the chart s1v on nr2 != 0 the family mod p has no root at t = 1 and the leading ideal of
  J_3(1) is the generic one (`runs/jk_family_N10.txt`, `runs/jk_family_checks.txt`), and at t = 1 every boundary zero
  has s1v-coordinate != 0 (C_a = (-76, 68)/3, C_b = (-16/3, -16/3)), so lies in that chart; conversely the extra
  roots of the chart s1v (39/16, a cubic place) are not roots in the chart nr2. If so, the only special line of this
  direction is g0 = 9h0. The characteristic-0 half at t = 1 (check 6 in the chart s1v: about 80 s of msolve per
  prime) was not run.
- The thick component C_b sits at the parameter-independent point a2v = s1v_raw = -(16/3) nr2^2 (leading order, raw
  s1v), for every t and at every prime tried (CLAIM): all 23 rows vanish to order 4 along a formal curve tangent to
  the boundary there. This looks like the trace at infinity of an explicit formal family, as L is at nr2 = 0.
- The special locus of the direction is, on three lines, the pair of lines g0 = 6h0, g0 = 9h0 through the origin
  (CLAIM, check 11). g0 = 9h0 is explained by the top forms, which are jointly homogeneous with (h0, g0) (check 13).
  g0 = 6h0 comes from lower pieces, which are not (checks 10, 13): why it is a line through the origin is not
  explained. Neither line is a drop line of V9 (g0 = h0, 2h0, 3h0, 5g0 = 12h0).
- The p-adic route is alive: where it was tested end to end it closes whole residue discs along a line with
  computations of seconds to minutes on top pieces, at one prime. Its cost is in the bookkeeping (directions,
  special curves), not in the size of the rows.

## 7. New ideas and observations not explained

- (idea) Lemma G' turns "exactness over Q" into verification: reconstruct a small basis of J_k from msolve runs at
  several primes, then check two remainders over Q(t). The same would work over Q(h0, g0), and for (i).
- (idea) (T1) and (T2) use k + 1 top pieces only; the UNIT is needed only for integral zeros. A boundary analysis
  can therefore be run BEFORE a plane UNIT exists (stage 11, or (i)), as a cheap test of whether a p-adic proof
  has a chance there.
- (observation) The linear parts of the rows along C_b have coefficients that factor into t, 4t + 3 (guards) and
  t - 3, 2t - 5, 2t - 3, 2t + 3, 10t - 3, and two factors with roots 15120 and 9530 mod p (3/13 and 18/55 if small
  rationals): the drop lines g0 = 2h0, 5g0 = 12h0 and the lines g0 = 4h0, -4h0, 20h0, (26h0, 3g0 = 55h0)
  (`runs/cb_rows_N10.txt`). Not explained.
- (observation) t = 1 (g0 = 6h0) is special for the stage-10 boundary in the chart nr2, and (1, 6) is T5's drop
  point mod 101 that is no escape place of V9 mod 65521. Not explained.
- (observation) why the ghost curve has length exactly 4 at generic points of C_b and 5 on the embedded line
  y_nr3 = c(t): not explained; c(t) not determined.

## Next steps

1. **Referee `theorem.md` Sec. 1-5** (one referee, about an hour: commutative algebra only), then Sec. 7 item (a).
2. **(H0)**: run the chart generator over Q (port `swarm/M72/prior/chart72.py` to fmpq_mpoly, or keep the
   reconstruction and compare at 20 more primes); 1-2 h, local. Makes checks 5-7 exact.
3. **The plane version of check 6 for this direction**: msolve block-order bases of J_3 over F_p[h0, g0] at about 30
   primes (JKPLANE's run, each more than 3 GB: cluster), reconstruction over Q[h0, g0], verification of (G'1), (G'2)
   in Singular over Q(h0, g0). Gives all arcs through non-special points of the plane. Half a day with the cluster.
4. **The directions**: first the chart nr2 of weights (2, 4, 1, 1, 2) (check 12: order 4, boundary of dimension 1;
   it covers four of the measured sheet types at once): families J_4, J_5 on the line (msolve, block order; needs
   SW_MEM_GB=6 or the cluster), then check 6 for J_4. Then the tropical prevariety of the 23 rows (supports only; gfan or a custom LP enumeration over
   the Newton polytopes; needs a tool, ask the orchestrator), then per cone the chart, k, checks 4 and 6. The
   measured directions (2, 4, 1, 1, 2), (3, 6, 2, 1, 3), (1, 2, 0, 0, 1), (6, 11, 3, 3, 4) and those with v(nr2) >= 0
   (charts with theta = tau y_nr2) first: about 20 min each on a line with the scripts here. 1-2 days in all.
5. **The two special lines** of this direction. g0 = 6h0: run check 6 in the chart s1v (28 primes, about 40 min of
   msolve on 2 threads, then Singular) to confirm that it is a coordinate artefact. g0 = 9h0: C_a leaves the chart
   nr2 towards nr2-coordinate 0; treat it in the chart s1v without the inverse row (theta = tau y_nr2), find the
   order k there, then Lemma N (with Lemma G', or an explicit flat C). This is the test of whether the
   special loci are a wall; do it before 3 and 4 are scaled up. Half a day, local.
6. (n1) on the plane (N1PLANE), then (c1)-(c3).
