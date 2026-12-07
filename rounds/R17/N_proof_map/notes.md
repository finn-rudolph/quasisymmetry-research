# S2 working notes (round 17, proof map of (N))

- `walk_graph.py` walks assumes + depends_on of the status-carrying evidence from 2f15dd88; output `walk.txt`
  (28 facts, Singular as a tool among them). Run: `swarm/sw run S2 rounds/R17/N_proof_map/walk_graph.py`.
- Four read-only surveys (sub-agents of S2, internal): bottom layer (M126, X73, X75, M137, X64), surface half + dim
  bound (X88, X84 surface, X83, X78 wall, X75), threefold half without the intermediate node (X78, X84), the
  intermediate node 5e09f856 (X84, X86).
- Raw-row trust base: all tree work starts from X64 `polys/C3.txt` and X73 `brief/res_L45.json` (940 KB). Levels <= 4
  confirmed term by term by M126's referee (M126 REVIEW verdict 4); level 5 by X73 REVIEW verdict 0 at seven random
  rational points (exact) plus the helical family (M132). Referees' "own engines" reuse these raw rows with their own
  charts (X84 REVIEW "Evidence, own": "raw rows X64 C3.txt, X73 res_L45.json"). Soft spot for formalization, not a gap
  by COMMON.md's exporter standard.

## Survey B (surface half + dim bound), digest
- bd5c8b3e (X88, mixed): hand (I), (III) [proof.md l.154-156], (IV)/(V) logic; computer: state limit 24 forms in P^4,
  Singular std over Q (136 lead monomials, HP 4n+72, 19.6 s), referee own engine 319 s + Macaulay ranks mod 1000003.
  Hand ~105 lines of proof.md (158). Only X78's threefold ramification sweep uses the bound 23. N = 0 would make
  (IV)/(V) unnecessary.
- beca9ab9 (X88 sec. 3, mixed): two conics a = 0 and a finite scheme in a = 1; Singular ideal equalities over
  Q[U,V,E,G], HP 4n+26 / 4n+30; ~53 lines.
- 0e11e0c0 (X84 surface, mixed): (i) t, x independent: pole-order comparison at generic t = 0 prime of (t,x)
  projection -> 1acb4528 / b400eeac / Newton-polygon certificate (python-flint); (ii) x algebraic: prime over s = inf,
  slope +-1 by X73 one-slope; varying ratio: census of 2198 integer fibres, each a Singular GB, vs Bezout 13^3 = 2197
  (185 s) -- replaced a Q(r) basis that timed out; (iii) first transverse layer: 3x3 determinants (series to deg 12).
  Hand ~128 lines. Verdicts X84 REVIEW v1, REVIEW_3 add. 4. Lane headers still say CLAIM.
- 1acb4528 (X83 wall.md l.1-57, mixed): resultants degrees up to (151,18), Bezout identity; 9x9 minor; flint+sympy
  1-9 s; referee Singular resultants. Only place using h_F != 0.
- 0d12eb98 (X78, mixed, heaviest of surface half): ~250 lines hand (7200 words) + X75 inputs; log-jet certificates
  (Singular unit ideal, 51 eq, 30 unknowns), C8 split into amplitudes; X75 alt1_jets.py Q-basis [1] checked by the
  X75 referee only mod 65521, 65519 (X78 referee's own std ran out of memory) -- soft spot. C8 (constant centre) and
  X83 (varying centre) attack the same wall by different methods.
- a5f03b8f (X78 regular_center.md, 40 lines, mixed): t-adic recursion to n = 3; uses X75 regular_position_prime.md
  (X75 v9 CLAIM, re-derived by X78 referee). Graph note stale (calls 5(a) CLAIM).
- b400eeac (X75 orbit_closure.md l.191-197 + arclength.md, hand): standard foliation theory (transverse divisor ->
  Puiseux leaf disc); substance in c398917b / 58f63063.

## Survey D (intermediate node 5e09f856), digest
- Step 0 affine pair (X84 R3 v3): c = Ul + c0, d = Vl + d0, 16UV = U + V - F0. Then ~27 leaves (A1-A5 X84 R3 v6
  V1-V5; B1-B5 equal rates r = 1; C1-C10 F0 != 0, K0 = 0; D1-D6 K0 != 0 points). All ACCEPTED after addenda.
- Computer leaves (eliminations): C1 ordinary chart (degree-35 resultant gcd, degree-30 number field, mod-65521
  determinant witness, length-30 scheme; V6 Jacobian minors bidegree ~(18,18)); C4 (U = 0, V = 0: degree-10 ideal,
  rank test in Q[h]/(q)); C7 (open second factor: rank over Q(r), determinants of degree 59, 61); C8 (exceptional
  fibre: blow-up, degree-8 lex basis); A3, A4, A5 (GB [1] over Q in 5-6 profile variables, 19-974 s); A1, A2, B2.
- Hand leaves: B1, B3, B4 (one line; graded only in M142 L6), B5 (given constants 3585/3525), C2, C3, C5, C6, C9,
  C10, D1-D6 (small minors).
- Hand text ~434 lines (~8000 words) + proof text only in reviews (X86 REVIEW_1 "The K0 question" 106 lines, X84
  R3 add. 2 V6 route 44 lines). Certificates: 82 transcripts 166 KB (half lane/review duplicates), 32 scripts 3168
  lines; referee transcripts ~750 KB.
- Second engines sample-only: A2-A5, C1 inputs, C4 angular equations, C6 (rates 2, 3, -1/2 only), Gamma and -64 at 8
  position pairs. Lane-only: A5 augmented determinant; C2 vanishing in unrestricted rates; C9 nearby-rate regularity.
- Top-degree limit system would replace C1, C4, C7, C8, shrink A3, A4. kappa F_b residual: K0 enters only H30's
  Laurent term -(4/3) K0 A^3/T = -(4/3) kappa A F; Cramer gives kappa F_b x cofactor ratio (unchecked reading).
- Moment identity 3H30' + W31 + C3''' = 0: maybe a Bianchi-type identity.

## Survey A (bottom layer), digest
- Steps 1-2: hand, ~70 lines (M24 Lemma N l.189-206; torsion note l.37-75, 144-184; M126 (S1)-(S3) l.131-147).
- 64f35a61: rows C3 35 monomials, w11 126, e03 363, e12 331 (~26 KB); M126 engine (dalg 346 + nearaxis 158 + level4
  146 lines); referee sympy derivation term by term; X60 tube-operator form (check_levels.py 180 l.) is the readable
  one; X60 transport identity: only R_2, Delta_v S_2, R_3 genuine at levels <= 4.
- c0286807: res_L45.json 940,344 B, 13 s; W12/W21 990 terms each, H04/H40 2417, H13/H31 2269, H22 2281; 7-point
  identity test (X73 v0) + helical family + X75/X78 referee axes. X73 compatibility lemma (fibers.md l.46-60): level 5
  given <= 4 is W12, W21, derivatives and H22.
- 7f4c1a9f: reduce4.py 106 l., 2 s; E40 766 monomials; one symbolic engine; others sample/mod p.
- 4e61c220: not used in substance; step 9 needs M126 Thm 3(b) (Riccati), not a graph fact.
- d5aef20e: ~60 lines hand (fibers.md l.1-62); one_slope (resultant 1357824) only inside (T).
- 5c076437: ~40 lines, two exact identities; 8af2d63b redundant for (N).
- 90f798f4: 41 lines + cert (resultant 398856092112; faces); used 3x.
- 9a2c8571: ~6-10 lines.
- 58f63063: pole part ~120 lines needed; M137 third engine 506 strata.
- c398917b: ~525 lines needed (830 in all; h_F = 0 branch ~300 lines + M137 (B) unnecessary for (N));
  unit identities I.A = 1, cofactors not stored; one Puiseux-end lemma could serve dim 1 and dim 2.

## Survey C (threefold half), digest
- 5d4db2d5: dominance (hand frame + 4 computed cases) ; p >= 1: subcritical sweep 2393 identities over e <= 23
  (55 s), ties, half wall; ~330 lines + X75 regular_position_prime.md (780 words; X75 v9 CLAIM, read line by line in
  X78 add. 2026-12-04 second). Degree bound 23 used only here.
- 28d6e278 (C7): ~185 lines; leading classification (4 primes, Singular), branches; axial crossings: 6-entry vector
  (24.8 KB) from 285 linear conditions on 75 unknowns (47 s). Files list misses critical_axis_first.md.
- 669e3fa2: 69 lines mostly hand; Kovalevskaya-type (falling factorials, f = 4w^3-45w^2+132w-71, Galois 3-cycle).
- 935284c5: ~290 lines; forced tie, unforced conics, region I, p >= 2 (Singular face ideals = (1)), 1 < p < 2
  (exceptional ratios 1/4, 1, -1/3; endpoint with tangency defect). Step (U) read not machine-checked; frozen-speed
  device tested at p = 5/4, 7/4, 2, 3; committed angular_gb_four_*.txt carry the K0 = 0 coding error (fixed in
  review/c3/C_four_fix.txt).

## Length estimate (S2)
- Hand lines (paragraph-lines ~ 120 chars, ~18 words): composition+field ~130, hierarchy ~140, endgame ~150,
  algebraic orbits ~650, split+dim ~200, surface ~810, threefold ~1570 => ~3650 lines, ~65k words, ~140 pages as
  written; 120-180 pages written out for a reader.
