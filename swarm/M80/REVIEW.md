Last updated 2026-11-23 13:41 by the referee of M80 (Claude Opus 5.5)

# Referee report: M80 (Claude, Opus): locate and decide the finite set F of M76's Theorem B (I49)

Computational target lane, stopped at its budget with `result.md` final. Read: `MISSION.md`, `result.md`, `NOTES.md`,
`theorem.md` (all, line by line); the scripts the proof rests on, line by line: `rho.py`, `tropint.py`, `infpar.py`,
`floc.py`, `lowrank.py`, `certify.sh`, `check_certify.py`; in outline `test_rank.py`, `tropcheck.py`, `brute.py`, the
diffs of `uelim_m76.py` and `rootcheck_m76.py` against M76's originals (output path only); not read: `autocert.py`,
`conv_indep.py` (not used by the proof). Footing: `swarm/M76/theorem.md` Sec. 5, `swarm/M76/chart2_elim.py` (the
factor sets and their format), `swarm/M76/REVIEW.md`, `swarm/M75/theorem.md` Prop. 1, `swarm/M75/mac.py`; facts
5dcb6653, b10530d6, eae5508f, a43ac028; K77, K78; I49, U25.

Referee runs (cores 4-7, `taskset`, `ulimit -v` 3 GB; own scripts and logs in `review/`; the lane's files untouched):
- `review/certify_ref.sh 1000000000000000009` (= `certify.sh` with the floc logs written to `review/`; third prime
  l3 = 10^18 + 9, stderr captured): 450 s on two cores; `check_certify.py`: "certificate complete for all three
  targets: True", 47, 45, 47 (phi, orbit) incidences, the same five low-rank points and the same obstructions
  (`review/certify_1000000000000000009.txt`, `review/check_certify_1000000000000000009.txt`,
  `review/floc_U*_1000000000000000009.txt`).
- `rho.py 2 0` again and a new pivot order `rho.py 2 5`: rho = 96, pool empty, 192.5 s and 87.6 s
  (`review/rho_rerun.txt`).
- Independent implementation of the integrality step and the local tests, `review/ref_trop.py` (own parser, qhull
  facets turned into exact primitive inner normals each checked against the whole support, initial forms from the
  argmin set over the whole support, the opposite edge orientation t' = r^(w2) z^(-w1), every chart transform by
  python-flint substitution, unit tests mod l on every coefficient, axis tests): all 11 modes (global; infpar 1/2,
  3/8; infz 2, 6/5; at the five low-rank points; the blow-up) for U1-U3 at l1 = 2^61 - 1, l2 = 2^62 - 57 and l3:
  the same common directions and the reciprocal roots (2, 8/3 for T = 1/2, 3/8; 1/2 and 5/6 for r = 2, 6/5;
  -160/501 at (0, -1)); every local test and the blow-up pass; no axis flag; no coefficient divisible by l; 140 s per
  prime (`review/ref_trop_<l>.txt`, driver `review/ref_trop_all.sh`).
- Independent enumeration, `review/ref_enum.py` (eliminates r instead of z: Res_r(phi, psi) mod l, the r-coordinates
  by gcds over F_l[z]/(e); rank by own Gaussian elimination over the field F_(l^k) itself, not a regular
  representation; own Macaulay rows from M75's N): U1 at l1 gives the same multiset of 44 (phi, orbit) incidences
  ([E : F_l], rank, rational coordinates of degree-1 orbits) as the lane's `floc.py` log, no order skipped, 485 s
  (`review/ref_enum_U1_2305843009213693951.txt`, `review/compare_enum_U1_2305843009213693951.txt`, comparison
  script `review/compare_enum.py`); U3 likewise identical (44 incidences, 494 s,
  `review/ref_enum_U3_2305843009213693951.txt`, `review/compare_enum_U3_2305843009213693951.txt`).
- Exact points of F' decided directly over number fields, without the reduction argument: `review/exact_point.py`
  (z by CRT and rational reconstruction from l1, l2, then exact checks over Q(r0)) finds the conjugate pair
  r0 = (2 +- 4i)/5 (5r^2 - 4r + 4 = 0), z0 = -2/55 + (192/55) r0, on 21r^2 + 60r - 22z + 16 = 0: every one of the eight
  orders has an undecided factor vanishing there exactly, no decided factor does, and over K = Q(r0) (regular
  representation over Q, fmpq_mat) rank A_2 = 96 and every e_(0,U_m) is in the row space (8 s,
  `review/exact_point_U1.txt`). It is the only pair of factors of total degree <= 4 that covers all eight orders.
  `review/exact_lines.py`: on all 21 rational r-lines of undecided linear factors, the exact gcd over Q of the orders'
  products restricted to the line is constant: F' has no point on them (10 s, `review/exact_lines_U1.txt`).
- Second engines for rho: Singular `rank` of A_2 over the parameter field Q(r, z) (`review/sing_rank.py`, the
  matrix written from M75's N): no answer in 900 s (killed; 290 MB). The referee's own fraction-free elimination
  (`review/ref_rho2.py 11`: columns shuffled, targets last, smallest pivot entry, own row updates and content
  removal): rank 96, pool empty, 119 s; in the natural column order (`ref_rho.py`, `ref_rho2.py` before the shuffle)
  no answer in 560 s (`review/ref_rho.txt`).
- Commands: from the repository root, each as `taskset -c 4-5` (or `6-7`) `bash -c 'ulimit -v 3000000; <cmd>'`, with
  <cmd> = `swarm/M80/review/certify_ref.sh <l>`, `swarm/M80/review/ref_trop_all.sh <l>`,
  `.venv/bin/python swarm/M80/review/ref_enum.py U1 <l> swarm/M80/decided_M76.txt <F>`,
  `.venv/bin/python swarm/M80/review/exact_point.py U1 '5*r^2 - 4*r + 4' <l1>,<l2> swarm/M80/decided_M76.txt <F>`,
  `.venv/bin/python swarm/M80/review/exact_lines.py U1 6 swarm/M80/decided_M76.txt <F>`,
  `.venv/bin/python swarm/M80/rho.py 2 <seed>`, `.venv/bin/python swarm/M80/review/ref_rho2.py 11`, `Singular -q` on
  the file written by `review/sing_rank.py`; <F> = M76's three files
  `swarm/M76/scratch/chart2_K2_{0,1-2-3,4-5-6-7}.json`.
- Wall-clock: about 1 h of referee time (12:45-13:45), about 75 CPU-min of runs (the Singular and natural-order
  rho attempts included).

Summary. **Theorem C is ACCEPTED (exact, relative to qexp, X41's chart reduction and M76's Theorem B).** The proof is
a new kind of argument in this project and it is sound: the generic rank of A_2 is 96 (exact), so rank 96 at a point
is Prop. 1's hypothesis there; reduction modulo a prime above l can only lower the rank (Lemma P, applied in the right
direction); every point of F' is P-integral above l because the factors have l-unit coefficients, so the l-adic
Newton polygons are the plain ones and a point with l in a denominator would lie on a common ray of all eight orders
with a common edge root mod l (Lemma V), which happens only at four structural points at infinity, where local tests
exclude it; the enumeration of all reductions is complete; the only low-rank orbits are five non-chart rational
points, to which no point of F' reduces. Every step reproduces at a third prime, and the decisive new steps
(integrality, local tests, enumeration, ranks) were re-derived with the referee's own code. With eae5508f and
b10530d6, fact 5dcb6653 is **proved** (exact, relative to qexp and X41's chart and line reductions).

## Verdicts

1. **rho = 96: the rank of A_2 over Q(r, z)** (`rho.py`, `runs/rho_K2.txt`). **ACCEPTED (exact).** Read line by
   line: fraction-free elimination over Z[r, z] of all 137 non-empty columns; the update a rho - b pi with a = piv/g
   != 0 keeps the Q(r, z)-row space of pool plus pivot rows, the pivot rows are in echelon form (each later pivot row
   has the earlier pivot columns eliminated), zero tests are exact (fmpz_mpoly), the pool is asserted empty; so 96 is
   both a lower and the needed UPPER bound (the 97-minors of A_2 vanish identically). The matrix is the one of M76's
   Theorem B (`mac.build(11)`, rows A2^k row_i, k <= 2, the same column indexing as `chart2_elim.py` and `floc.py`).
   Rerun: seed 0 identical, new seed 5 also 96 (`review/rho_rerun.txt`). Second code: the referee's own elimination
   (`review/ref_rho2.py 11`) also ends with 96 pivots and an empty pool; Singular gave no answer in 900 s. Lower bounds
   from elsewhere agree (rank 96 at the exact point over Q(i) and at random points mod l).

2. **Lemmas R, P, V and the axis complement** (`theorem.md` Sec. 1). **ACCEPTED (proved).**
   - Lemma R: e_(0,U) is in the Q(r, z)-row space (Theorem B's final row), so the 97-minors of [A_2; e_(0,U)] vanish
     identically, rank [A_2(p); e_(0,U)] <= 96 at every point, and rank A_2(p) >= 96 forces equality; the evaluation
     (e, j) -> A2_0^e e_j (M76 Lemma 1, ACCEPTED) carries this to N(p, A2_0) for every A2_0, including A2_0 = 0.
     Needs rho <= 96 (verdict 1), not only rho >= 96.
   - Lemma P (the brief's Step 2): it needs ONE prime P above l at which p is integral, for the matrix A_2(p) over the
     valuation ring O_P of the number field Q(p); the coefficients of A_2's entries have l-unit denominators
     (`floc.py` inverts them mod l). It covers number-field points and reduction modulo a prime above l, and it is
     applied in the right direction: a minor nonzero mod P is nonzero, so the rank at the reduction is a LOWER bound
     for the rank at p; with the upper bound rho = 96 the rank at p is exactly 96. The residue field of the orbit,
     E = F_l(rbar, zbar), embeds in O_P/P, and rank does not change under field extension.
   - Lemma V: correct as an l-adic statement. If every nonzero coefficient of f is an l-unit, the terms of minimal
     valuation at p must cancel, so the valuation vector w lies on a ray of the normal fan of Newt(f), and the angular
     component t = ac(x)^d1 ac(y)^d2 (independent of the uniformiser, because <d, w> = 0) is a nonzero root of the
     reduced edge polynomial. Ramification and non-primitive w are harmless (d is taken from the primitive normal).
     The axis complement is right: an irreducible factor vanishing identically on y = 0 is y itself (after the
     coordinate change, the curve z = z0 or r = r0), any other factor restricted to the axis has unit coefficients and
     no root of positive valuation.

3. **Integrality: every point of F' is integral at every prime above l** (`theorem.md` Sec. 2 Steps 1-2;
   `tropint.py`, `infpar.py`). **ACCEPTED (exact).** The brief's question, whether a Newton-polygon test over Q only
   excludes points at infinity: no. Because every coefficient of every undecided factor is an l-unit (asserted, line
   147 of `tropint.py`, at all three primes), the tropical variety of each factor for the l-adic valuation IS the
   normal fan of its Newton polygon, and its initial forms are the edge polynomials reduced mod l. A FINITE point of F
   with l in the denominator of r_p or z_p has a valuation vector with a negative entry; Lemma V puts it on a ray
   common to a factor of each of the eight orders, with a common root of their edge polynomials MOD l. So the
   statement is l-adic; what "points at infinity over Q" would miss (extra common roots mod l, coefficients divisible
   by l) is exactly what the code checks: the gcd of the per-order products of edge polynomials is computed in
   F_l[t] (`tropint.py` l. 196-205), not over Z (the exact gcd over Z in `infpar.py` is printed for information only).
   The common directions with a common root mod l are w = (-1, -2) at T = r^2/z in {1/2, 3/8} (gcd (2T - 1)(8T - 3)^5,
   the same mod l as over Z) and w = (0, -1) at r = 2 (U3 also 6/5); at each the local test in the right toric chart
   (u, y) = (1/r, r^2/z - T0) or (x, y) = (r - r0, 1/z) (transforms checked by hand: f = u^(-N) T^(-M) g, resp.
   f = y^(-M) g) finds no common ray in the open positive quadrant with a common root and no axis flag, with every
   transformed coefficient an l-unit (asserted). Hence no point of F' has l in a denominator; l = 2^61 - 1 cannot
   divide one, and nothing else (a resultant's leading coefficient, a second prime) is needed. Coverage of
   `check_certify.py`: the global obstructions must lie in {(-1, -2): {1/2, 3/8}, (0, -1): {2, 6/5}} with no
   non-linear factor, and every local test must hold; read and correct, with one weakness (Errors 1). Independent
   re-derivation: `review/ref_trop.py` at three primes, identical obstructions (reciprocal roots, as its orientation
   predicts), all local tests pass.

4. **Enumeration and ranks** (`theorem.md` Sec. 2 Step 3, `floc.py`). **ACCEPTED (exact).** Completeness: an
   integral p in F'_m lies on some phi of the base order and, for every other order, on some psi (p is on no decided
   curve and the chart unit does not vanish); reduction is a ring map, so pbar is a common zero of phibar and of every
   reduced product; Res_z(phibar, psibar) lies in the ideal (phibar, psibar), so it vanishes at rbar_p whatever the
   leading coefficients do; floc takes the gcd over the orders, every irreducible factor e of it, then all z by gcds
   over F_q, every irreducible factor h: the orbits listed are the whole common zero set (a superset where an order is
   skipped; no order was skipped, `zero-resultant orders []` and no flag in all logs). The incremental gcd trick
   keeps the root set. Guards and decided curves are handled right: the chart units are not in the factor sets, the
   decided curves are removed over Q only, and orbits mod l on the reductions of decided curves (rbar = 3, rbar = 4/5)
   or of the guard lines (r = -8, 0, 2; z = 0) are enumerated and ranked, not skipped. The rank routine (regular
   representation, F_l-rank / [E : F_l]) is correct (`test_rank.py` against plain elimination). Rerun at l3 (47, 45,
   47 incidences, the same five low-rank points). Independent re-derivation: `review/ref_enum.py` (r eliminated, own
   rank over F_(l^k)) gives for U1 and for U3 the identical multisets of 44 incidences with the same ranks (39, 22,
   22, 22, 94 at the five points, 96 elsewhere).

5. **The five low-rank orbits and the blow-up** (`theorem.md` Sec. 2 Step 4). **ACCEPTED (exact).** The low-rank
   orbits are the reductions of the rational non-chart points (-8, 40) (rank 39), (0, -1), (0, 16), (0, 24) (rank 22)
   and (2, 0) (rank 94), at all three primes and in the referee's enumeration. A chart point of F' reducing to one of
   them has positive valuations in the translated coordinates (x_p = r_p - r0 != 0 on the chart, since r0 in
   {-8, 0, 2}); the local Lemma V tests leave only w = (1, 1) with root -501/160 at (0, -1), and in the blow-up chart
   r = x, z = -1 + x(-501/160 + y) (strict transforms, x_p != 0) nothing is common. The skip in the blow-up of
   factors with f(0, -1) != 0 over Z is safe because the `--at 0,-1` run asserted that every such value is an l-unit.
   Reproduced by `review/ref_trop.py` (its own blow-up by substitution) at three primes.

6. **Theorem C** (`theorem.md`: for m = 1, 2, 3 and every p in F'_m, rank A_2(p) = 96; hence Prop. 1's hypothesis at
   every A2 and J11(h0, g0, a) restricted to v_s0 = 0 is injective at every background over every chart point).
   **ACCEPTED (exact, relative to qexp, X41's chart reduction and M76's Theorem B).** Verdicts 1-5 together; one prime
   suffices because every step is an exact computation over F_l or F_(l^k) whose meaning over Q is given by Lemmas P
   and V; this is a certificate, not a "[1] mod p" (the two-prime rule of `rules/COMMON.md` is for computations whose
   reduction might differ from the characteristic-0 answer at an unlucky prime; here an unlucky prime would fail an
   assertion or a test, not give a false pass). Footing: M76's eight factor sets (sha256 equal to
   `swarm/M76/runs/SHA256.txt`, printed in every certify log), the decided curves of `swarm/M76/REVIEW.md` verdicts
   4-5 (the 11 factors of `decided_M76.txt` are exactly those: r - 3, 7r + z - 24, the conic, r + 4, r - 1, r - 4,
   r - 5, r - 40, r + 6, 5r - 4, 3r - 20), M75's N and Prop. 1. Cross-checks: the third prime, the referee's own
   integrality and enumeration code, and an exact point of F' decided over Q(i) without any reduction (rank 96, all
   e_U in the row space). Scope: first order along L, stage <= 11, the edge s0 = 0, X41's chart.

7. **Consequence: fact 5dcb6653** (`result.md` Sec. 1). **ACCEPTED: the statement is proved (exact, relative to qexp
   and X41's chart and line reductions).** For g0 != 0: on X41's chart, off F by Theorem B (b10530d6), on F by
   Theorem C (points on decided curves by M76's line results); on g0 = -16h0, -8h0, 2h0, 8h0 and h0 = 0 by eae5508f
   (on h0 = 0 modulo the tail). The further reading "off Gamma11, J11 is injective at every finite symmetric jet"
   combines this with a43ac028, which is accepted in outline: that combination is accepted in outline.

8. **Lines r = -36/13, -4/3, 10/7, 18/7 decided exactly** (`runs/uelim_reflines.txt`, `runs/rootcheck_reflines.txt`,
   `decided_ref.txt`). **Accepted in outline (exact by M76's ACCEPTED line method).** The scripts are M76's with only
   the output path changed (diff read); the logs show every elimination ending in e_U and every common factor
   passing at rank 96. Not rerun. Not used by Theorem C (only by the unfinished cross-check).

9. **Cross-check on the referee's three orders** (`result.md` Sec. 3). **No result (unfinished, correctly
   labelled).** Theorem C does not use it.

10. **Internal checks** (`test_rank.py`, `tropcheck.py`, `brute.py` at 1009, the fmeasure comparison at 65521,
    `autocert.py`). Read in outline (logs); consistent with the above; internal, as the lane says.

11. **Structure readings** (`result.md` Sec. 5-6): F consists of pivot-order artefacts; common branches toward the
    chart's boundary. Heuristic, correctly labelled; the observations are exact mod three primes (the obstructions
    and the five points) and are entered as U27 (Ideas below).

## Errors and overstatements

1. `check_certify.py` does not check that every expected test ran: it neither requires the global header nor counts
   the local tests (it prints `nloc` but does not compare it with 10), and the documented command
   `certify.sh <l> > out.txt` does not capture stderr. A `tropint.py` call that dies on its assertion "coefficient
   divisible by l" (possible at another prime) would vanish from the log, and the verdict would still read True.
   No effect on the result: the lane's logs at l1, l2 and the referee's at l3 (stderr captured, no traceback) contain
   for each target the global test, the ten local tests and a complete floc summary. Fix: assert the global header
   and `nloc == 10`, and run `certify.sh <l> > out.txt 2>&1`.
2. `floc.py` docstring, items 2-3 (l. 14-21): still describes the dead "tight order" integrality certificate as part
   of the method; the code only reports it, and `theorem.md` Step 1-2 is the actual argument. Documentation only.
3. `theorem.md` Sec. 2 Step 3: "(the z-leading coefficients are nonzero mod l, asserted, so Res commutes with
   reduction)" is true but not needed: Res_z(phibar, psibar) vanishes at rbar_p in any case, being in the ideal of
   the two reduced polynomials. Harmless.
4. `result.md` Sec. 1, "Consequences": the step "with Gamma11's finiteness (a43ac028) ... J11 is injective at every
   finite symmetric jet" is at the level of a43ac028, accepted in outline (verdict 7), not exact.

## Graph changes

`swarm/sw facts check` passes (0 errors; its two warnings, on 0e3b3ff8 and 902f1626, are outside this review).
- New 2b24f666 "The v_s0 = 0 half of J11 at the finite set F of X41's chart (M80)": side result, group "Q2 symmetric
  family", part_of 5dcb6653, status proved; statement = Theorem C (injective at every point of F; rank 96 off the
  decided curves); evidence exact, ACCEPTED (verdicts 1-6), depends on b10530d6, qexp, python-flint; checked by the
  referee's own code (no separate tool fact: python-flint and scipy's qhull).
- 5dcb6653 "The v_s0 = 0 half of J11 along the symmetric jets is injective": status partial -> **proved**; new
  evidence entry (exact, ACCEPTED, verdict 7) depending on eae5508f, b10530d6, 2b24f666, qexp, python-flint;
  `missing` = none; body rewritten (the three parts; the CLAIM entries stay as the record).
- b10530d6 "The v_s0 = 0 half of J11 is injective off finitely many points of X41's chart (M76)": `missing` = none
  (F is still not located, and need not be: its points pass by 2b24f666); body pointer; evidence unchanged.
- `layout.toml`: 2b24f666 after b10530d6.
Not changed: eae5508f, a43ac028, b1f6d4ba (stage 10; Theorem C is a stage-11 statement).

## Knowledge changes

- New K80 (`knowledge/methods.md`, after K77; index line in `knowledge/INDEX.md`): a pointwise rank statement on a
  finite exceptional set, without locating it: exact generic rank, reduction modulo one prime, l-adic integrality by
  Newton polygons with unit coefficients, local tests at the common branches, enumeration of all reductions.
- K77 (`knowledge/methods.md`): the sentence on the unlocated finite set now points to K80; evidence line names
  2b24f666; index line: "the finite set by K80".
- K78 (`knowledge/methods.md`): one pointer: the n = 8 case of M64's product reduction is excluded wherever the
  half holds, now for every g0 != 0 (5dcb6653).
- `knowledge/attempts.md`, (AX)(i): an M80 line after M76's; open leads: I49 now "M80: worked".
- `knowledge/review_log.md`: section "Review of M80 (23 Nov)" (K80, K77, K78, attempts).

## Ideas and unexplained observations

In `rounds/R10/IDEAS.md`:
- I49: state "tried by M75, M76 (partly) and M80: worked" (Theorem C ACCEPTED, 5dcb6653 proved), pointers.
- U25: one sentence: M80 (K80) shows the eight orders' F is artefact everywhere (rank 96 at all its points off the
  decided curves); the survivors across pivot rules remain unexplained.
- New U27, the common boundary branches of all eight orders (`result.md` Sec. 5-6, verdicts 3, 5): h0 -> 0 with
  g0^2 = 1/2 and 3/8 (five-fold), the origin along g0 = 2h0 (U3 also 6h0/5), and the non-chart points (r, z) =
  (-8, 40), (0, -1), (0, 16), (0, 24), (2, 0) with Macaulay ranks 39, 22, 22, 22, 94, a common tangent
  (z + 1)/r = -501/160 at (0, -1) (exact mod three primes and in the referee's code).
- New I57, reuse of K80 for other finite exceptional sets (the lane's `result.md` Sec. 4 item 4 and Sec. 6 idea).
Lane ideas not entered separately: the referee-order cross-check (Open ends 2); the exact resultants of the map (dead,
`NOTES.md`; K80 records why the reduction route replaces them).

## Open ends

1. **Cluster M76/CHARTELIM (jobs 30201959, 30201960).** No longer needed for 5dcb6653. As a cross-check it is weak:
   it would bound another exceptional set (finitely many r-lines of an r-only elimination), whose algebraic r-lines
   could not be decided in practice (the line method over Q(r0) did not finish in 10 min at degree 2, M76 Errors 3),
   and it does not test Theorem C's argument. Recommendation: cancel the jobs (or let them run only if the cluster
   is idle; a cluster-result check would then only compare their common r-lines with the r-coordinates of F).
2. Optional robustness check of K80 on a second elimination: the lane's `result.md` Sec. 4 item 3 (the referee's
   three orders through `autocert.py --minor`, 2-3 h on one core, < 1 GB). Nothing waits on it.
3. Process fix for `check_certify.py` (Errors 1) before K80 is reused elsewhere.
