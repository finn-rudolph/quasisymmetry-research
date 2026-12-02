Last updated 2026-12-02 by M127's referee (Claude Opus 5.5)

# M127 REVIEW: M120's kappa against M123's eps = kappa^2; the parabolic weights against degree 21

Object: `swarm/M127/result.md` (final; committed in 32f783e), `BRIEF.md` (the lane's own stub), `compare.py`,
`pprobe.py`, `calib.sh`, `odd_batch.sh`, `logs/`, `cluster/README.md`. The question is M123 REVIEW, Open question 5
and Next steps 4. The referee's scripts and logs: `swarm/M127/review/` (`logs/`); scratch in
`swarm/M127/scratch/review/`. Every run went through `SW_CORES=16-19 swarm/sw run M127` at 3 GB or less.

## Short answer

- **Step 1 is sound.** Every exact claim reproduces and passes an independent check:
  - `compare.py` rerun: identical output, 45 s;
  - the referee's `review/indep_step1.py`: own parser (Python evaluator, python-flint arithmetic), weights typed from
    the readings, flint ranks, 18 s;
  - the one-way relation D^_i(w, p, k) = P^_i(k^2 A, k B, C, k Y, Z, p, k^2) holds as a polynomial identity on all
    ten numerators (flint `compose`).

  The two homogenisations are different gradings, and the parameter dictionary is right (`1:1:1` = ray112).
- **The reading "M123's grading is the parabolic scaling (mu^2 x, y, mu z)" is not unique.**
  - Every coordinate scaling (x, y, z) -> (mu^2 x, mu^beta y, mu^(beta+1) z) with chi -> mu^(-3 beta) chi gives
    M123's weights on what M119's presentation shows: the five free jets, all of (y, z)-degree 3, and the chi-data of
    the normal form.
  - On M112's unknowns the members differ. The lane transported beta = 0 only.
- **Step 2 is what it claims.**
  - The positive controls match M120's luprobe exactly: identical K_N at D = 14, and at universal degree 18 M120's
    181548/181442 monomials, 98821/99026 rows and 44518/44499 triangular pivots.
  - The P runs rerun identically.
  - A second engine (Singular, truncated standard basis, the referee's own homogenisation) agrees on every value it
    shares with the lane.
- **But the extrapolation was off, and Singular reaches the real lines directly** (minutes, 0.2 GB, where the dense
  block would take 5-35 GB):
  - in the lane's weights (beta = 0) the real stage-17 lines have their first r2-forms at P-degree 31 (b = 0) and 32
    (b = g; two primes), not at 33-34;
  - restriction to b = g then gives a lower bound, mod p: no useful universal form below degree 32 (block 428 GB);
  - the gap of 3, seen in every calibrated case, predicts about 35, a block of about 2.9 TB against 578 GB at D = 21;
  - so the lane's conclusion for beta = 0 stands, on firmer ground.
- **In the other admissible transport (beta = 1) the answer may reverse** (heuristic):
  - weights r_k 2k-2, b_k 2k-1, i_k 2k+1, t_k1 2k+1;
  - the models' first universal certificates are cheaper than in M120's weights (0.51 against 1.20 GB, 4.08 against
    5.40 GB);
  - the real lines start at P_1-degree 29 (b = 0) and 30 (b = g; two primes);
  - the gap of 3-4 then predicts a universal block of 226-410 GB, against 578 GB.

  Step 2's answer "no cheaper identity in the parabolic weights" holds for beta = 0 only.
- **Cluster.**
  - PLINE: do not submit. Its question is answered locally: first line forms at 31/32 in beta = 0, at 29/30 in beta = 1.
  - PUNIV: do not submit.
  - Nothing should touch CERT21D.
  - A beta = 1 universal probe would be the only cheaper-looking route, and only if CERT21D fails and the user still
    wants (ii-a)(b) exactly (Next steps).
- **The efficiency remark is right and does not matter for CERT21D.**
  - At D = 21, 17675 of 720379 columns are met by no row: the 32-bit block is 577.7 GB instead of LUPROBE21B's
    598.5 GB, 3.5% less.
  - CERT21D's LU is done: its LU file is the 228714^2 pivot block, which zero columns never enter.
  - In P-type weightings 40-60% of the columns are zero, so the drop matters there.

## Verdicts

Notation:
- P = P_0 is the lane's parabolic weighting.
- D is M120's weighting (index j -> j; kappa, a, b, g -> 1).
- K_N is the space of forms phi in the parameters (and eps or kappa) with phi r2 in the degree-N piece.
- "Pure-g target": eps^A g^C r2, the shape of M120's target. Over C it is the only form phi whose zero set (eps != 0)
  lies in g = 0, i.e. that gives part (b) at every (h0, g0) with g0 != 0.

1. **The two weightings on M119's coordinates** (result.md 1, Section 1).
   - The statement, on (A, B, C, Y, Z | h, g, s):
     - M123's grading is P = (5, 4, 3, 3, 2 | 1, 1, 1), eps of weight 2;
     - the dilation weights are D = (3, 3, 3, 2, 2 | 1, 1, 1), kappa of weight 1;
     - both homogenise the ten stage-10 numerators to the same degrees rho = (14, 12, 20, 18, 22, 20, 18, 26, 24, 28);
     - P - D = (2, 1, 0, 1, 0 | 0, 0, 0);
     - the term-difference lattice has rank 8 of 8, so no c D + V with V a grading of the numerators equals P;
     - 45136 of 110721 terms carry an odd kappa power.

   **ACCEPTED (exact).** Evidence: `compare.py` rerun (`review/logs/compare_rerun.txt`, identical to
   `logs/compare_log.txt`). `review/indep_step1.py` (`review/logs/indep_step1.txt`) shares no code with the lane and
   reproduces every number:
   - the eps powers (4, 3, 6, 5, 7, 6, 5, 8, 7, 9);
   - the kappa powers (8, .., 18);
   - the 45136 odd kappa powers;
   - rank 8 of 8, and 8 of 9 for P^ with eps (M123's number).

   Input: `swarm/M123/scratch/brief/m119/full_residuals.txt`, sha256 f75c7748.. as pinned. It is not in git but
   regenerable by `swarm/M119/review/gen_full.py`, as M123's review records.
2. **The readings of the two weightings** (result.md 1, Section 1 table, Section 5).
   - **D is the Euclidean dilation, and kappa is the axis curvature: accepted in outline.**
     - Under x -> lam x, chi -> chi/lam, a coefficient of chi of Taylor degree n has weight n - 1, and a coefficient
       of U of degree k has weight k.
     - M112's r_k, b_k (chi_(k+1)), i_k, t_k1 (U_k) and a, b, g (coefficients of B_1, U_1; M112 `astra/PROOF.md`
       (2)-(5)) then get M120's weights.
     - The normalised xy-coefficient of chi_2 is the curvature: `reports/guide.tex`, Table tab:dictionary, row k.
     - This is a reading of definitions, not a computation, as the lane says.
   - **P is the parabolic scaling (mu^2 x, y, mu z): CLAIM (heuristic), and not unique.**
     - Under (x, y, z) -> (mu^2 x, mu^beta y, mu^(beta+1) z), chi -> mu^(-3 beta) chi, a coefficient of
       x^a y^b z^c in chi has weight 2a + c + beta (b + c - 3). U^x, U^z, U^y are shifted so that U chi = 1 keeps
       weight 0.
     - The five free jets a40, a41, a42, a30, a31 all have b + c = 3, and so do the normal-form coefficients
       a33 = -1/3 (weight 0) and a32 = h - g/4 (weight 1).
     - The normal form chi_2 = xy - h xz homogenises as eps^(1-beta) (xy - h xz), with h of weight 1.
     - So every beta gives M123's weights on the jets and on h.
     - g and s0 are defined through the metric: g through G = B . grad F, s0 as a strain component of u. Their weight
       1 depends, in every member, on how the metric's powers of eps are assigned. Neither the lane nor M123 derives it
       for beta = 0 either.
     - M119's presentation therefore cannot tell the members apart.
     - On M112's unknowns the weights are r_k 2k - 2 beta, b_k 2k + 1 - 2 beta, i_k 2k - 1 + 2 beta and
       t_k1 2k - 3 + 4 beta. These are Taylor coefficients of chi and of u, and U chi = 1 is metric-free, so these
       weights are determined for each beta. Part (ii-a) has a = 0, so s0 does not enter.
     - beta = 0 is the lane's transport. beta = 1 is the only other integer member with positive weights (r2 > 0
       needs beta < 2; t21 > 0 needs beta > -1/4). It keeps weight parity = z-parity.
     - In beta = 1 the two terms of s0 = -(du_x/dz + du_z/dx)(0)/2 have equal raw weight. In beta = 0 they do not.
       So beta = 1 is at least as natural as beta = 0.
     - Under any beta the scaling is a change of coordinates whose metric (Laplacian, strain) carries powers of eps,
       as the dilation's carries powers of kappa. The reading is principled but not derived from M119's elimination,
       and it does not fix beta.
3. **M112's exports** (result.md 1, Section 1).
   - The statement:
     - lattice ranks 21 of 21 (raw29), 25 of 25 (raw_m7), 23 of 23 (raw_i_m6);
     - in the beta = 0 transport, P - D = r_k: k, i_k: k - 1, b_k: k + 1, t_k1: k - 3;
     - every P-defect is even;
     - only t21 has P < D.

   **ACCEPTED (exact)** (both scripts). The evenness is automatic, as the lane says: weight parity = z-parity for
   every variable.
4. **The relation Phi** (result.md 2).
   - The statement: on M119's numerators, D^_i(w, p, kappa) = P^_i(kappa^(P-D) w, p, kappa^2). It follows that in
     M119's presentation the minimal D-degree of a target is at most its minimal P-degree.
   - **ACCEPTED (exact).**
     - Verified as a polynomial identity for all ten numerators (flint compose, `indep_step1.txt`).
     - The consequence is one line: Phi is a degree-preserving ring map with Phi(P^_i) = D^_i and
       Phi(eps^A T(p)) = kappa^(2A) T(p).
     - In M112's presentation it is not polynomial (t21), as stated.
   - Scope:
     - M119's presentation requires h0 g0 s0 != 0, and part (ii-a) lies at s0 = 0. So Phi says nothing about (ii-a).
     - It compares degrees, not sizes, as the lane says.
5. **The parameter dictionary** (result.md 3, Section 2).
   - The statement:
     - (a, b, g) = (-2 s0, -h0, g0/2) (M112 `astra/PROOF.md` Section 1);
     - the line `A:B1:B0` is the ray t Q, Q = (-B1, 2 B0, -A/2), t = s;
     - the point (kappa : s) is the eps-line point (Q, kappa^2/s^2);
     - `1:1:1` is ray112 Q = (-1, 2, -1/2) (also M123 REVIEW verdict 1);
     - E7 and E8 have Q = (0, 2, 1) and (0, 2, -1/2), at h0 = 0, outside M123's domain.

   **ACCEPTED (exact algebra)** (`indep_step1.txt`).
   - The (ii-a) row (h0, g0, s0) = s (-B1, 2 B0, 0) is correct, but it lies at s0 = 0, outside M119's domain. The table
     should say so.
   - "Neither certificate converts into the other": right. The presentations differ, and Phi lives inside M119's
     presentation only.
6. **Step 2's computations** (result.md 4, Section 3), mod 2^31 - 1. **CLAIM (mod p); confirmed by two engines where
   they overlap.**
   - **Positive control (D).**
     - `pprobe.py --grading D` and M120's `luprobe.py` give identical K_N on the model all t_k1 = 0, line b = 0, D = 14
       (`review/logs/luprobe_M120_*`, `pprobe_D_*`).
     - `--sizes` at universal D = 18 gives M120's monomial, row and triangular-pivot counts
       (`review/logs/pprobe_D_univ18_sizes.txt`).
   - **Reruns.** The lane's own runs are reproduced exactly, line by line of the RESULT lines:
     - P_line11_N27 (none, dim I = 21954);
     - P_model_allt0_univ_N29 (K = 80);
     - the P_univ_N26 size (6.42 GB).

     Logs `review/logs/pprobe_rerun_*`, `pprobe_P_univ26_sizes.txt`.
   - **Second engine** (`review/sing_probe.py`). It shares no code with pprobe, maccert or dixon_abcd: python-flint
     parsing, its own homogenisation (top degree over all terms, as M120 defines a model), Singular `std` in
     wp(weights) with degBound N, then reduction of every target. It agrees with every lane value it covers:
     - model all t = 0, line b = 0: none at 24, 25; at 26 K = 6 with the same six monomials;
     - model t21 = t31 = 0, line b = 0: none at 24-26; K = 5, 5, 6 at 27, 28, 29, the same monomials;
     - model all t = 0, universal: none at 26-28; K = 80 at 29, the same list;
     - real stage 17, line b = g: none at 20-28; line b = 0: none at 26-28.
   - The sizes (dense blocks) are exact counts. The spot checks agree.
7. **The extrapolation** (result.md 4, Section 3 "Reading"). **Heuristic, and quantitatively off; the conclusion for
   beta = 0 stands.**
   - The lane predicted the real lines' first P-forms at 33-34 (P = 2D - 2 or 2D - 3 from two models), and the
     universal degree at 36-38.
   - Measured by Singular (`review/logs/sing_real_line*`), the first forms come earlier:

     | line, real stage 17 | none at | first forms |
     | --- | --- | --- |
     | b = 0 | 20-30 | 31: K = 6, eps^7 s^13 .. eps^12 s^3 |
     | b = g | 20-31 | 32: K = 8, eps^5 s^18 .. eps^12 s^4 (primes 2^31 - 1 and 2^31 - 19) |

     So P_line = 2 D_line - 5 or - 4, not -2 or -3. The models on b = g give 26 and 28 (`sing_model_*_line11_*`).
   - **Lower bound (mod p, exact implication).** Restriction (b, g) -> s (B1, B0) is a degree-preserving ring map
     that sends the universal generators to the line's. So a universal identity for a target not divisible by b - g
     restricts to a non-zero line form.
     - No pure-g target exists at P-degree <= 31.
     - The universal P-degree of part (b) is >= 32, a dense block of 428 GB or more.
   - **The gap.**
     - Pure-g universal degree minus line degree (b = g): 3 in D, real; 3 and 3 in D, models; 3 in P, model all t = 0;
       at least 3 in P, model t21 = t31 = 0; 3 and 4 in beta = 1, models.
     - With a gap of 3, P's universal degree is 35, a block of about 2.9 TB (the measured 221, 428, 817, 1539 GB at
       31-34 grow by a factor of about 1.9 per degree).
     - P beats 578 GB only with gap 0, which no calibrated case shows. P = 32 would still be only 26% smaller.
8. **The transport caveat** (result.md Section 5). **It does not invalidate Step 2's measurements, but it limits its
   answer to beta = 0.**
   - Step 2 measured one explicit weighting. That weighting is the principled beta = 0 transport, and top-degree
     homogenisation per generator is the most favourable eps-normalisation: any other would give a smaller ideal.
   - But beta = 1 is an equally valid transport (verdict 2), and the referee probed it (mod 2^31 - 1, Singular, sizes
     by `review/pprobe_beta.py`, a copy of pprobe.py with a `--beta` switch).

     | system | D: first certificate; block | beta = 0 | beta = 1 |
     | --- | --- | --- | --- |
     | model all t = 0, lines (b = 0 / b = g) | 14 / 14 | 26 / 26 | 22 / 22 |
     | same, universal pure-g | 17; 1.20 GB | 29; 0.75 GB | 25 (eps^5 g^13 r2); 0.51 GB |
     | model t21 = t31 = 0, lines | 15 / 15 | 27 / 28 | 23 / 24 |
     | same, universal pure-g | 18; 5.40 GB | >= 31; >= 5.54 GB | 28 (eps^6 g^14 r2; forms from 27); 4.08 GB |
     | real stage 17, lines | 18 / 18 | 31 / 32 | 29 (K = 6, eps^7 s^13 .. eps^12 s^3) / 30 (K = 9, eps^4 s^20 .. eps^12 s^4; two primes) |
     | real, universal pure-g | 21; 577.7 GB | >= 32 (428 GB); about 35 (2.9 TB) | >= 30 (36.2 GB); 33-34 by the gap (226 GB; about 410 GB) |

     Real universal blocks in beta = 1 (`review/logs/pprobe_beta1_univ_sizes.txt`): 1.29, 2.60, 5.14, 10.0, 19.2,
     36.2, 67.6, 124.3, 226.0 GB at 25-33. A Singular universal probe in beta = 1 at 28-30 did not finish in 2900 s
     (0.7 GB; `review/logs/sing_beta1_real_univ_28_30.txt`): unfinished, no conclusion.
   - So in beta = 1 the same heuristic that condemns beta = 0 predicts a universal certificate with a dense block 1.4
     to 2.6 times smaller than CERT21D's. The beta = 1 rows are CLAIM (one prime, one engine, except where marked).
     The universal degree in beta = 1 is a heuristic prediction.
9. **For CERT21D** (result.md 5, Section 4). **Agreed: let CERT21D run.**
   - Its LU is done, and the lifting has been running since 30 Nov.
   - A beta = 1 route would need a universal probe at 33 (226 GB block) and a certificate writer for general weights.
     `maccert.py` and `lucert_auto.py` use `maccert.weight`, i.e. D. Neither the probe nor the writer exists yet.
10. **The efficiency remark** (result.md Section 7). **ACCEPTED (counts).**
    - D = 21, parity 1: 720379 columns (LUPROBE21B log), of which 702704 are met (calib_summary): 2.5%.
    - D = 18: 4.4%. P = 24: 60%. P = 26: 56%.
    - Zero columns stay in dixon_abcd's dense block (never pivots), so the drop saves memory and row-update time in
      proportion.
    - CERT21D is not affected: its LU (rank 228714, file 209 GB = 228714^2 x 4 bytes) is the pivot block.
    - Worth adopting in `luprobe.py` for any non-D weighting; negligible for D.

## Errors and overstatements

1. result.md "Most important first" 1, under "Exact": "M123's grading is the parabolic scaling (x, y, z) -> (mu^2 x,
   y, mu z)".
   - This is a reading (CLAIM, heuristic; Section 5 grades it so), and not a unique one.
   - Correct: "M123's weights are the coefficient weights of the parabolic scaling (mu^2 x, y, mu z) on M119's jets
     and normal form; equally of every scaling (mu^2 x, mu^beta y, mu^(beta+1) z), chi -> mu^(-3 beta) chi
     (verdict 2)."
2. result.md 4 and Section 3 "Reading":
   - "the real lines (D = 18) ... predicts P = 33-34";
   - "Extrapolated to the real system, P needs universal degree about 36-38. That is above 1.5 TB";
   - the "Best case" paragraph.

   Measured (verdict 7): lines at 31 (b = 0) and 32 (b = g). Universal >= 32 mod p (428 GB), about 35 by the gap of 3
   (about 2.9 TB). The best case (gap 0) is 428 GB. The conclusion for these weights is unchanged.
3. result.md 4 headline and 5: "the parabolic weights give no cheaper certificate for the universal (ii-a)(b) problem
   ... No lower-degree certificate in the parabolic weights is in sight."
   - Correct: "in the beta = 0 transport of M123's weights". In the beta = 1 transport, equally consistent with M123,
     the same calibration predicts a block of 226-410 GB against 578 GB (verdict 8, heuristic).
   - "lower-degree" compares degrees across weightings, which means nothing. The lane's tables rightly compare blocks.
4. Section 1, "What made M123's rays cheap is therefore not the parabolic grading as opposed to the dilation".
   - Phi shows only that a P-identity yields a D-identity of the same degree. The D one is larger, as the lane itself
     says two sentences earlier.
   - "Therefore" holds for degrees, not for cost. No D-graded ray certificate was tried.
5. Section 1, "So 'the stage-11 to stage-17 equations carry an eps = kappa^2 homogenisation' (Open question 5, first
   part) is true for M112's presentation ..., and trivially so."
   - Open question 5 asked about M119's presentation. For M112's presentation the statement is trivial, as the lane
     says.
   - For M119's presentation at stages 11-17 it is unanswered, since no exporter exists. The answer should say so.
6. Section 2 table, row "(ii-a) line": add "s0 = 0: outside M119's domain h0 g0 s0 != 0; M123's rays do not reach
   it".
7. Section 3 "The scripts odd_batch.sh and calib.sh hold the exact lines". Not quite: these runs are in neither script:
   - P_line01/11 at even N 20-28;
   - P_univ_N24;
   - P_model_allt0_univ_N26/28/30;
   - P_model_t23_univ_N30.

   Their logs record the arguments, so this is a reproducibility gap, not an error.

## Relation to the graph

- **[dde531f1] (M119's stage-10 numerators are quasi-homogeneous, M123), Notes.** Replace "The same principle in
  M112's presentation is M120's kappa homogenisation; whether M120's weights are this scaling (eps = kappa^2) at
  stages 11-17 is open (M123 REVIEW, open question 5)." with:
  > M120's kappa homogenisation is a different grading. It is the Euclidean dilation, with kappa the axis curvature
  > (reading, accepted in outline). On M119's coordinates its weights are (3, 3, 3, 2, 2 | 1, 1, 1 | kappa 1),
  > against (5, 4, 3, 3, 2 | 1, 1, 1 | eps 2). Both give the same degrees rho. The term-difference lattice has full
  > rank, so no change of weights reconciles them. With eps = kappa^2 they are related exactly by
  > D^_i(w, p, kappa) = P^_i(kappa^2 a40, kappa a41, a42, kappa a30, a31, p, kappa^2), so a P-identity gives a
  > D-identity of the same degree (exact, ACCEPTED; M127 `compare.py`, M127 REVIEW verdicts 1, 4).
  > - The reading of eps as a coordinate scaling is not unique. Every (x, y, z) -> (mu^2 x, mu^beta y,
  >   mu^(beta+1) z), chi -> mu^(-3 beta) chi gives these weights on M119's five jets and on its normal form. The
  >   members differ on M112's unknowns (M127 REVIEW verdict 2).
  > - Whether M119's presentation at stages 11-17 has the same grading is untested: there is no exporter.
- **[7be14893] ((AX)(ii-a) first target at stage 17 on the whole plane, M120 part (b)), Notes.** Replace "a lower
  degree in M123's parabolic weights is untested (M123 REVIEW, Next steps 4)" with:
  > M123's weights transported to M112's unknowns (M127):
  > - In the lane's transport (beta = 0: r_k 2k, i_k 2k-1, b_k 2k+1, t_k1 2k-3, eps 2) there is no cheaper
  >   certificate. The lines b = 0 and b = g have their first r2-forms at degree 31 and 32 (Singular, mod 2^31-1;
  >   b = g also mod 2^31-19; none at 20-28 by M127's probe as well). So no pure-g target exists below 32 (dense
  >   block 428 GB), and the gap of 3 predicts about 35 (about 2.9 TB), against 578 GB at D = 21.
  > - In the equally consistent transport beta = 1 (r_k 2k-2, b_k 2k-1, i_k 2k+1, t_k1 2k+1) the line b = g starts at
  >   30 (b = 0 at 29). The gap predicts a universal pure-g target at 33-34, with a block of 226-410 GB. Untested.
  >
  > Evidence: CLAIM (mod p) and heuristic (M127 result.md Section 3; M127 REVIEW verdicts 7, 8).

  Also add to "Why the universal degree is the line degree plus 3 ... is open":
  > The gap of 3 (pure-g target against the line b = g) recurs in every weighting tested on the models: D, M123's
  > weights with beta = 0 and beta = 1 (3 or 4). It is a property of the ideal, not of M120's weights (M127 REVIEW
  > verdict 8, mod p).
- **No new fact is needed beyond these notes.** Step 1's comparison is a structure statement about two tools. It fits
  as a note of [dde531f1], or of the tool fact for M120's pipeline [30c53de1] if the merge prefers. Its evidence is
  [exact | ACCEPTED] (verdicts 1, 3, 4, 5).
- **Nothing contradicts a fact.** [7be14893]'s Missing (CERT21D) is unchanged.

## Open questions

1. In the beta = 1 transport, is the universal pure-g degree of the 47 stage-17 equations 33?
   - That is the gap of 3 over the line b = g at 30. The block would be 226 GB, against 578 GB at D = 21.
   - Rigorous mod p so far: >= 30, from the lines b = 0 (29) and b = g (30).
2. Which weighting of M112's system minimises the universal certificate? Every positive weighting with weight parity
   = z-parity is admissible. The beta-family is one direction in a 25-dimensional cone, and the models decide a
   weighting in seconds (Singular).
3. Why the gap of 3? It is now seen to be independent of the weighting (D, beta = 0, beta = 1 on the models), so it is
   a property of the ideal. This sharpens M120 REVIEW open question 2.
4. Open question 5 of M123, first part, for M119's own presentation at stages 11-17 (needs an exporter). Not
   recommended now.

## What it answers

- **Open question 5 (M123 REVIEW): answered.**
  - The two homogenisations are different gradings (exact). They agree on the parameters (eps = kappa^2) and are
    related one way by Phi in M119's presentation.
  - The dictionary between M112's lines through the origin and M123's eps-lines exists for parameters only.
  - The lane's "different scalings" is right as a statement about weightings. The phrase "the parabolic scaling" names
    one reading of several.
- **Next steps 4 (M123 REVIEW): answered for the lane's transport.** No cheaper identity there, now with measured
  lines and a mod-p lower bound instead of an extrapolation.
  - The brief's phrase "the parabolic weights" on M112's unknowns is not well defined (verdict 2).
  - The second admissible transport looks cheaper by the same heuristic. So the honest answer is "not in beta = 0;
    possibly in beta = 1, untested at the universal level".
- **Premise check.**
  - The question was the right small check when CERT21D's cost was in doubt. Since 30 Nov the user has moved the
    project off the jet route, and CERT21D's LU is done.
  - Its practical value is therefore small. The lane said so and kept the work short (about 2 h), which was right.
  - What the project needs from (ii-a)(b) is CERT21D's certificate. Nothing here replaces or delays it.
- **For the equilibrium problem: nothing changes.**
  - Part (b) at stage 17 on the whole plane is still CLAIM (mod p), pending CERT21D.
  - Theorem 1's status and the three big open questions are untouched.

## Tools and techniques

- **Singular's truncated standard basis for line probes in heavy weightings.**
  - In beta = 0 on the real stage-17 line, P-degree 32 took 6 min and 0.2 GB. The dense block there would be about 35 GB
    (the lane's estimate); at 30 it is 9.13 GB, against 74 s and 0.16 GB.
  - M120 found the opposite for universal D-problems: Singular did not end at 18 in 7 h. The referee's universal
    beta = 1 run at 28-30 did not end in 48 min either.
  - Rule of thumb: Singular (wp, degBound) for lines, the dense probe for universal pieces.
  - `review/sing_probe.py` is a small, independent second engine for any M112 export, line or universal, any weights.
- **Restriction to lines gives rigorous (mod p) lower bounds for universal degrees** of every target not divisible by
  the line's equation, at line cost. M120 used the idea in prose (P2). Here it turns an extrapolation into a bound.
- **The beta-family of transports, and weight search on models.**
  - Any admissible weighting is a legitimate homogenisation. The certificate cost depends on it: a factor of 2.3 on
    one model between D and beta = 1.
  - A weight search on the models (seconds each) before any large universal run is cheap insurance.
- Zero-column dropping in the dense probe: verdict 10.

## Important

- **No accepted fact is shown wrong.** Two graph notes change ([dde531f1], [7be14893]; texts above).
- **Step 2's conclusion holds only for the lane's transport (beta = 0).** Under beta = 1, equally consistent with
  M123's grading, the calibration predicts a universal certificate 1.4-2.6 times smaller than CERT21D's (heuristic,
  mod p on lines). This matters only if CERT21D fails and the user still wants (ii-a)(b) exactly.
- **PLINE need not be submitted.** Its decisive part ran on the workstation: first line forms at 31/32 (beta = 0),
  at 29/30 (beta = 1). PUNIV as written (beta = 0) is not worth submitting.

## Next steps

1. **Nothing now.** Let CERT21D run. When it ends: the addendum batch already planned (WORKING_MEM).
2. **Only if CERT21D fails for resources, and the user wants (ii-a)(b) exact** (otherwise drop): a short lane, about
   4 h.
   - (a) Weight search on the two models (Singular, seconds each) over the beta-family and nearby weightings. Pick
     the one with the smallest universal block.
   - (b) Mod-p line probes of the real system in that weighting (Singular, minutes).
   - (c) Generalise `maccert.py` and `lucert_auto.py` to arbitrary weights (they use `maccert.weight`). Test on the
     models against E4 and MODELCERT.
   - (d) A cluster probe at the predicted universal degree: beta = 1, degree 33, block 226 GB, so 32 cores, about
     300 GB, a few hours.
   - Only then a certificate job.
3. **Tooling.**
   - Drop zero columns in `luprobe.py`: a 3-line change, as in `pprobe.py`.
   - `swarm/sw run` accepts a non-integer `SW_MEM_GB` only with a bash error message (`[: 3.5: integer expected`);
     the referee's run then went on under `MemoryMax=3.5G`. Either reject non-integers or allow them cleanly.

## Reproduction (the referee's runs)

From the repository root, cores 16-19. Times are wall clock.

| run | command | time, memory |
| --- | --- | --- |
| Step 1 rerun | `swarm/sw run M127 swarm/M127/compare.py` | 45 s |
| Step 1 independent | `swarm/sw run M127 swarm/M127/review/indep_step1.py` | 18 s, < 0.3 GB |
| D control | `swarm/sw run M127 swarm/M120/lane/luprobe.py 0:1 14 OUT --raw swarm/M120/lane/raw29.json --zero t2j1,..,t6j1`, and `pprobe.py` with the same arguments and `--grading D` | 2 s each |
| D sizes | `pprobe.py univ 18 --grading D --sizes` | 37 s |
| P reruns | `pprobe.py 1:1 27 --parity 1`; `pprobe.py univ 29 --raw raw29.json --zero t2j1,..,t6j1 --parity 1`; `pprobe.py univ 26 --parity 0 --sizes` | 7-31 s |
| second engine | `swarm/sw run M127 swarm/M127/review/sing_probe.py RAW WHICH NMIN NMAX [--zero ..] [--beta 1] [--prime P]`; logs `review/logs/sing_*` | 1 s (models) to 19 min (real lines, three runs in parallel), at most 0.22 GB on lines |
| beta = 1 sizes | `swarm/sw run M127 swarm/M127/review/pprobe_beta.py univ N --beta 1 --parity N%2 --sizes` | 7 s to 4 min |
