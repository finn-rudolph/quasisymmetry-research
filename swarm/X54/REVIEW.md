Last updated 2026-11-27 15:44 by the referee of X54 (Claude Opus 5.5)

# Review of X54: the soundness of the project's computational inferences (review lane, cluster 4)

X54 (Astra/Codex, one turn, 27 Nov 15:03-15:17) wrote `inferences.md` (a common lemma and the reading of each
inference type), `gaps.md`, `proposals.md`, `result.md`, `NOTES.md`, `toys.py` / `toys.txt`. A review lane with no
required result: refereed for what it claims.

**Read:** the lane's files; `rules/COMMON.md`, `rules/REFEREE.md`; facts 13abce5a, 73a41666, fc3ae9bc, 09dced9c,
2755f7f2, c6e4bc52, 6610a882, c3077840, f5c137b1, d5eeb896, 029cccaf, 6770bf8b, 97c10cc1, 0ff527cf, eb84e467 and the
index lines of the others X54 names; `swarm/M68/REVIEW.md` (verdict 1), `PRIOR_ART.md` T1, `prior/m68lib.py`;
`swarm/M31/theorem.md` Sec. 5-6 and `slices.py`; `swarm/M42/theorem.md` Sec. 0-2, `REVIEW.md` Errors 1-7,
`PRIOR_ART.md` (Logic), `NOTES.md`; `swarm/M43/result.md`; `swarm/M46/theorem.md` Sec. 0-2, 6-8; `swarm/M47/REVIEW.md`
Addendum 2026-11-21 (G3); `swarm/X48/review/ref_sb_check.py` and its outputs; `swarm/X49/REVIEW.md` verdict 8;
`swarm/X46/REVIEW.md` verdict 12 and `review/lemma1p_check.py` (header); `swarm/M55/verify2_sing.py` (header),
`cert_line.py` (hash asserts); `swarm/M49/REVIEW.md` (l. 9, 35); K54, K60, K65, K70, K84 in `knowledge/methods.md`;
`qslib/README.md` ("Weighted inputs"); `qslib/msolve.py` (`parse_answer`, `run_msolve`); `qslib/singular.py` (`run`);
`rules/CLUSTER.md` (`-l 44`); the pinned msolve source (`~/opt/msolve-master-src-ws`, commit 0ae16f24).

**Ran** (cores 12-15, through `swarm/sw run X54`): `toys.py` (0.6 s, output identical to `toys.txt`);
`review/ref_degree_toy.py` (1 s; `review/ref_degree_toy.txt`); `swarm/sw stacks check` on `inferences.md` and
`gaps.md` (all 13 tags resolve; statements compared below). Web: the msolve paper (arXiv:2104.03572v2) and Böhm et al.
(arXiv:1207.1651v2) read; the Stevenhagen-Lenstra preprint located (authors' page); the DOI landing pages of the
Elsevier and ACM papers did not serve their content (unverified).

## Verdicts

1. **The common lemma** (`inferences.md`, first section): for rows F, guards G_i (z_i G_i - 1), an optional target
   (uT - 1) and a power substitution of selected variables in all rows: a unit excludes every F-zero over k-bar on
   G != 0; with the target it gives G^m T^n in I; contraction gives I : G^inf; the substitution is free of rank
   prod d_i, so units, memberships of substituted polynomials, eliminations to unsubstituted variables and colons are
   unchanged; over F_p the conclusion is over F_p-bar, over F_p(a) generic only. **ACCEPTED (standard).** Every
   step is textbook algebra and the citations are apt: Stacks 02C8 (localization respects quotients) with the universal
   property of R[z]/(zG - 1); Stacks 05CK (faithfully flat: R cap IS = I), used for the free extension; Stacks 0251 (flatness,
   for the colon through the kernel of multiplication); Stacks 00FV (Nullstellensatz: a proper ideal has a k-bar point, and
   Rabinowitsch). What is specific to the project is stated correctly in l. 13: the jet-to-row map, the guards and
   targets, the coefficient ring and provenance; a forward jet-to-export implication suffices for an exclusion.
2. **The gap in 13abce5a and the specialisation step** (`gaps.md` Sec. 1 first bullet and "Specialization in
   13abce5a"). **The gap is real. ACCEPTED.** The argument given the bound: **ACCEPTED (proved).**
   - The premise. 13abce5a's group S_536 over Q(h0, g0, s0) needs the generic fibre of CORE10's core[0..4] to have
     at most 536 points over the algebraic closure of Q(h0, g0, s0). Nothing in the repository proves it:
     - M31 Sec. 5 measured the degree 536 at 142 random rational points **modulo 65521** (`slices.py`: stage 9 by
       msolve -g 2 mod p; characteristic 0 only for stage 10), and M31 Sec. 6 explains why slices prove no generic
       statement (there for E; the same mechanism, escape to infinity, holds for the degree);
     - M42's brief and prior-art check name exactly this lemma ("generic fibre <= 536", `PRIOR_ART.md` Logic (b)) and
       leave it open; the mixed volumes are 628 and 618;
     - M43's Lemma 2 hypothesis (b9) (the closure of X9 has no point at infinity over p0) would give it with an
       exact count at p0, and was not proved (`swarm/M43/result.md` Open ends 1); M46 and OCERT proved generic
       validity through (b10), the 19-row system, which says nothing about the five stage-9 rows;
     - M68 cites M31 and its referee's "missing" item (the generic characteristic polynomial "is integral there and
       specialises to the fibre's") presupposes the bound: if the generic degree N exceeded 536, that polynomial
       would have degree N and poles at every point where a sheet escapes.
     Every specialisation gives only N >= L: for a square system, a finite residue fibre of length L at (p, a0) makes
     the family flat there (Stacks 00R4: regular base, the complete intersection Cohen-Macaulay by Stacks 02JN, fibre dimension 0)
     and étale-locally finite of degree L (Stacks 02LP), so L of the N generic sheets specialise into it and the rest may
     escape. The cover itself shows the mechanism: its generic degree over F_p(h0, g0, s0) is 535 at p = 29 and 41
     (M67). The toy `review/ref_degree_toy.txt`: (Qx - 1)(x^2 - a), Q = 65521 65519, has generic degree 3 over Q(a),
     degree 2 over F_p(a) and a reduced fibre of length 2 with Frobenius a 2-cycle at a = 29 at both primes.
   - The argument, read line by line. Length 536 and a squarefree eliminant of degree 536 of a linear form make the
     residue fibre étale (536 distinct points), so the square Jacobian is invertible at each point (the local ring is
     the residue field: the five rows span the cotangent space). Over R = W[[u1, u2, u3]], a_i = P~_i + u_i, W the
     Witt vectors of the residue field of the points, the presentation is étale at each point (Stacks 02GU (8)); R is
     complete, so (R, m) is a henselian pair and each residue point lifts (Stacks 0H74); the lift is unique (the
     divided-difference matrix is congruent to the invertible Jacobian). The coefficient Frobenius fixes the image of
     Z[h0, g0, s0] (P~_i in Z_p) and permutes the lifts as Frobenius permutes their residues. Given N <= 536 the 536
     lifts are all generic points, so the restriction to their field is an element of Gal with the observed cycle
     type. Geometric group: if it lay in A_536, the sign field K(sqrt disc) = K F with F a constant quadratic field;
     the constants of Frac(R) are Frac(W) (a nonzero Laurent series algebraic over the coefficient field has
     valuation 0 and equals its constant term; iterate), so F is unramified at p and every Frobenius at p acts on it
     by Frob_p of the abelian F/Q: one sign per prime, against both signs observed at each prime. Normality in S_536
     then gives S_536. Correct and complete. CORE10's rows have integer coefficients (`m46lib.load_core` asserts
     denominator 1), so "matching the five rows across characteristics" holds by construction: the bound is the only
     premise. Deciding elements at 65521 and 43 were computed by two engines (Singular std + characteristic polynomial,
     M68 REVIEW verdict 1): an exact second computation of those fibres.
   - Consequences recorded: N >= 536 (proved: one checked reduced fibre suffices; with Stacks 00R4 and 02LP any exact fibre of
     length 536 does); S_536, arithmetic and geometric, **given N <= 536**; the degree 536 itself stays CLAIM.
   - Citation detail: Stacks 0H74 needs (A, I) a henselian pair. `gaps.md` points to Stacks 03QG (complete local rings are
     henselian); the direct reference is Stacks 0ALJ ("If A is I-adically complete, then the pair is henselian").
   - What would close it (see Ideas, I114): M43's (b9) at a rational point (no point of the closure of X9 at infinity
     over p0, by M46's Lemmas R and E for the five stage-9 rows, an OCERT-type lower bound at O*) plus an exact count
     at p0 over Q; or Gröbner witnesses over Q(h0, g0, s0) (polynomials of the ideal with explicit cofactors whose
     leading monomials leave at most 536 standard monomials); or a BKK bound of 536 in other coordinates (618 reached).
3. **Reading a `[1]` of msolve with `-l 44`** (`inferences.md` Sec. 1). Statement: every row F4 keeps is an ideal
   element under correct arithmetic, so a nonzero constant proves the unit ideal at any prime; a probabilistic non-unit
   answer proves nothing about basis, dimension or staircase; the interval (2^15, 2^16) is the active, tested 16-bit
   path, not a mathematical restriction. **ACCEPTED.** Checked in the pinned source: `src/msolve/main.c` l. 789-795
   resets `-l` > 2 to 2 below 2^15 (warning only at positive verbosity); `src/neogb/io.c` `set_ff_bits` (l. 764 on)
   takes 16-bit storage below 2^16; l. 1164-1165 dispatches 44 to `probabilistic_sparse_linear_algebra_ff_16`, l. 1207
   the 32-bit path; `la_ff_common.c` l. 971 onward forms random combinations. The msolve paper, Sec. 4.2 on p. 5
   (verified): random linear combinations of a block's rows, "The probability of getting zero by chance is roughly
   1/p": a heuristic per-block figure, as X54 says. So `rules/CLUSTER.md` is right as written (it says when to use
   `-l 44`, and that a `[1]` is sound); K60's "take a prime in (2^15, 2^16)" is a performance rule.
4. **Weighted bases and point counts** (`inferences.md` Sec. 2): length multiplies by prod d_i in every
   characteristic; distinct geometric points: one lift where a weighted coordinate is 0, d_i / p^(v_p(d_i)) lifts
   otherwise; a reduced basis lifts by the induced order. **ACCEPTED** (standard; the toy over F_5 reproduces). The
   gap it points to is real but harmless: `qslib/README.md`'s table says "prod k times as many points (k-th roots)"
   for solve mode, true only for points with all weighted coordinates nonzero in characteristic prime to k. For guard
   variables (always nonzero) at 65521 and 65519 with g, d powers of 2 the "g/d" of M105 REVIEW verdict 8 is exact. I
   found, as X54 did, no graph exclusion that uses a distinct-point count of a weighted run (proposal below).
5. **Reduction, lift, census** (`inferences.md` Sec. 3; `gaps.md` Sec. 1 bullets on K84, 029cccaf, ca81d136/K54).
   **ACCEPTED.**
   - K84's (T1) as displayed ("theta^k lies in I + theta^(k+1) at q") is, in the mixed-characteristic local ring,
     equivalent to theta^k in I_q itself (Nakayama), i.e. the whole conclusion; meant is the residue ring, which
     gives theta^k in I_q + p S_q. Real wording gap; fixed in K84.
   - 029cccaf(d): with "p-torsion" read as p-power torsion the criterion is false: M = Z_(p)/p^2, B = theta^k M = pM
     (S = Z_(p)[theta], I = (p^2, theta - p), k = 1): (T1) holds, every p-power torsion class of M/B lifts, yet
     B != 0. With M[p] (killed by p) it is right (snake lemma: coker(M[p] -> (M/B)[p]) = B/pB since B is in pM;
     Nakayama). Real wording gap; a note added to 029cccaf (the statement is frozen).
   - K54: the 39 % / 63 % and "15-25 primes" are heuristics under an assumed Galois group of the exceptional set and
     independence across selected primes; K54's evidence line already says "heuristic (reading)". Its S_536 sentence
     rests on 13abce5a's premise: rewritten conditional.
   - The census tests F_p-rational parameters with geometric jets in the fibre (M41 REVIEW verdicts 1, 7): right.
6. **Reconstruction and exact verification** (`inferences.md` Sec. 4, `gaps.md` Sec. 2). **ACCEPTED.** The K65 gcd
   rule re-derived: for monic D_1, D_2 in Z_(p)[t] the monic gcd over Q is in Z_(p)[t] (Gauss's lemma over the DVR),
   its reduction divides both reductions, so a known factor t^v with modular gcd degree v is the exact gcd. The
   observation on K65's "Checking a cluster-sized certificate ... evaluate at random points modulo fresh 62-bit
   primes" is right: that is a probabilistic cross-check (the exact assertion of M55 is the lane's two full identity
   checks); fixed in K65. Provenance remarks checked: `swarm/M55/verify2_sing.py` imports hashlib but asserts no
   system hash, `cert_line.py` asserts it (l. 289, 323); M49's referee's `mine/indep_check.py` is not in git
   (`swarm/M49/REVIEW.md` l. 9).
7. **CORE10's four rows and F1..F4** (09dced9c, 2755f7f2, c6e4bc52). **ACCEPTED as a finding.** 2755f7f2 (exact) is
   about M63's F1..F4; the passage to core[5], core[6], core[8], core[9] uses c6e4bc52's CORE10 part, CLAIM at three
   slices; c6e4bc52's exact entry (N17 = Omega_0 at s0 = 0) is another assertion. 2755f7f2's note says CLAIM already;
   09dced9c's note "Off E_T this is a theorem" did not. Note corrected; the symbolic identification added to
   c6e4bc52's `missing`. The Singular leg of 09dced9c runs at the triple hits only: its `checked_by` scope.
8. **G4** (6610a882, c3077840, f5c137b1). **ACCEPTED as a finding, minor.** All three are CLAIM and say so; the
   modular units are units of the interpolated export, checked off the grid at two points per prime. The note of
   f5c137b1 calls the three chart-nr3 guard curves "over Q (two-prime reconstruction)": they are rational candidates
   (CRT of two primes plus rational reconstruction, consistent at both, no height bound or exact derivation; M47
   REVIEW G3). Note corrected.
9. **One-inclusion checks of contracted algebras** (d5eeb896's K0QF and Z2A1SQ; X49 B3). **ACCEPTED.**
   `swarm/X48/review/ref_sb_check.py` recomputes std of the contracted candidate and reduces the source rows to 0
   ("source normal forms 0"): source ⊆ candidate, so every candidate point is a source point. The inclusion that
   lists every source point (candidate ⊆ source) rests on msolve's exact runs and the contraction argument. X49's
   `zfinite49.py` has the same shape (`reduce(A, B)`). d5eeb896's `missing` names a second Gröbner engine for these
   algebras; its parenthesis now says which inclusion is open. X49 B3 is a localisation accepted in outline (X49
   REVIEW verdict 8) and closes nothing; no fact.
10. **Exact certificates over Q** (`gaps.md` Sec. 2, bullets 3-6). **accepted in outline** (spot-checked: M55's two
    verifiers' headers and hash asserts, the BPLANE record through X47 REVIEW verdicts 1-2 and Addendum A as quoted
    in 23824c47 and 6957894c; not every certificate re-read). No missing identity or denominator found.
11. **The engine table** (`gaps.md` Sec. 3). **ACCEPTED** for the entries I checked (0ff527cf, d5eeb896, 6770bf8b,
    97c10cc1). **6770bf8b**: right. Status proved rests on one computation, X46's referee's own sympy script
    (`swarm/X46/review/lemma1p_check.py`, grade none, "internally checked"; vacuum control reproduces M40's Lemma 1),
    with no second leg, against `rules/COMMON.md`'s rule for decisive claims; `missing` names "a second engine".
    Nothing depends on it (`revoke --dry-run`: no fact loses status or level); its consequence v^p != 0 enters only
    heuristic mechanism statements (5120c321, K10, R11 I102). **The check that settles it:** compute (P'(0), s1'(0))
    from pcross's own export at a few rational parameter points (pcross is a separately written pressure exporter)
    and compare with q_v + 4 h s and g0 s; this is a second engine and checks the dictionary (q_v = 2 nr2, the sign of
    g0) at once. A cheaper second leg: a separately written Frenet computation (exact rationals, no sympy) at
    rational samples of the level-<=3 solution set. Until then I leave the status (the graph allows a referee's own
    finding with grade none) and make the settling check explicit in `missing`.
12. **Wording observations without a graph change** (c0355e38, b99154b5, d5eeb6cf, 6ba22aae; 0ff527cf/97c10cc1;
    eb84e467). Correct and already reflected: the four "fails at stage 9" facts are open, CLAIM, with their primes;
    97c10cc1 carries both prime pairs in separate entries; eb84e467 is a tool at level exact (finite-field
    arithmetic). No change.
13. **qslib provenance observations** (`gaps.md` Sec. 3, last two bullets). **Confirmed** (proposals, `qslib/` not
    edited). `parse_answer` reads characteristic and variable order from the answer header (l. 769-771, not 741);
    `run_msolve` reads the answer (l. 1729) without comparing them with the linted input; the input sha256 is taken
    at lint time (l. 1617), before msolve opens the path; `extra_args` are appended after the linted options
    (l. 1642). `singular.run` runs `--no-warn` (l. 214); I74 already holds that proposal.
14. **Toys** (`toys.py`): two-prime unit with a rational root; inseparable pullback (length 5, one point); x^2 - 2 over
    F_5 proper, unit with x^5 - x; the overdetermined (x(px - 1), p(px - 1)). **ACCEPTED** (reproduced, exact).

## Errors and overstatements

1. `gaps.md` l. 23-24: Stacks 0H74 is applied to (W[[u]], m); the henselian-pair hypothesis is Stacks 0ALJ (complete pair), not
   Stacks 03QG (cited in `inferences.md` l. 48) alone.
2. `gaps.md` l. 7: "conditional on that bound and on matching the five rows across characteristics": the second
   condition holds by construction (integer rows, verdict 2); the bound is the only premise. X54 also misses the
   closest route in the repository, M43's (b9).
3. `gaps.md` l. 55: the header is read at `qslib/msolve.py` l. 769-771 (`parse_answer`), not l. 741.
4. `inferences.md` l. 58: Böhm-Decker-Fieker-Pfister Sec. 2, Algorithms 2-3 are classical rational reconstruction
   with a black-box verification (apt for "reconstruct, then verify"); the error-tolerant reconstruction is
   Algorithm 5 (Sec. 4). Published: Math. Comp. 84 (2015), 3013-3027.
5. `result.md`: "Exact toy checks, internally checked" is right; "The first run stopped on a Singular display-string
   assertion" is a note on its own script, not a finding.

## Graph changes

- 13abce5a "Monodromy of the stage-9 cover of (AX)(i) is S_536 (M68)": status proved -> **partial**; `missing`: the
  generic degree upper bound; M68's entry gets `covers` (the group given the degree); new entry exact | ACCEPTED (this
  review, verdict 2): N >= 536, and S_536 arithmetic and geometric given N <= 536; body note conditional.
- 09dced9c "F1..F4 have no common zero on the stage-9 cover (M67)": note "Off E_T this is a theorem" scoped to F1..F4;
  the CORE10 passage marked CLAIM (verdict 7).
- c6e4bc52 "CORE10's and M52's stage-10 rows as jet functionals (M63)": `missing` added (the symbolic CORE10
  identification; verdict 7).
- f5c137b1 "(AX_p) stage 10 on h^ = 0 and on 32 h^ + g0 = 0 (G4G)": note "over Q" -> rational candidates (verdict 8).
- 029cccaf "Valuative lift criterion ...": body note on M[p] in (d) with the counterexample (verdict 5).
- d5eeb896 "X48's residue tests at the g0-edge have no point mod 65521 ...": `missing` names the open inclusion
  (verdict 9).
- 6770bf8b "Velocity of the odd second jet with pressure ...": `missing` names the settling check (verdict 11).
`swarm/sw facts check` passes (one warning, 0e3b3ff8, not from this review). Files: `review/ref_degree_toy.py`,
`review/ref_degree_toy.txt`.

## Knowledge changes

| Entry | File | Action | Reason |
|---|---|---|---|
| K54 | M | S_536 sentence conditional on the generic degree (13abce5a partial); the 39 %/63 % and "15-25 primes" marked as a heuristic (assumed group, independence); evidence line; index line | verdicts 2, 5 |
| K65 | M | the random-evaluation bullet called a probabilistic cross-check (the exact assertion is the full identity) | verdict 6 |
| K84 | M | (T1) written as theta^k in I + p at q, with the residue-ring criterion; M[p] in the torsion test; the contraction check names the inclusion it leaves open; evidence | verdicts 5, 9 |
| K60, K70, K81 | T | kept: X54's proposals there are wording (the `-l 44` interval is a performance rule, weighted point counts belong to `qslib/README.md`) | verdicts 3, 4 |
| attempts.md | A | (AX)(i): M68's line (status partial, the open degree premise); new line for X54 | verdict 2 |

Also `knowledge/INDEX.md` (K54's index line) and a row in `knowledge/review_log.md`.

## Ideas and unexplained observations

- I114 (new, R11 `IDEAS.md`, Ideas for (AX)(i)): the generic degree of the stage-9 cover, by M43's (b9) at p0 with
  M46's lemmas for the five stage-9 rows plus an exact count at p0, or by Gröbner witnesses over Q(h0, g0, s0).
- Proposals (not ideas; `qslib/` is the orchestrator's): (a) `run_msolve` compares the answer header's
  characteristic and variable order with the linted input and fails closed on a mismatch, and documents the
  solve/elimination reorderings; (b) hash the bytes msolve reads (copy the input to a private path after lint, or
  re-hash after the run); (c) refuse `extra_args` that repeat a linted option (`-f`, `-o`, `-g`, `-e`, `-P`, `-l`);
  (d) `qslib/README.md` "Weighted inputs": "points with every weighted coordinate nonzero, in characteristic prime to
  k, get prod k preimages; a coordinate equal to 0 has one (multiplicity k)".
- X54's other proposals (`proposals.md`) are wording; those that change a reading are made above, the rest
  (re-wording tool facts' trust roles, K70's reordering, K81) change no decision.

## Open ends

- The degree bound of 13abce5a (I114). Until then the S_536 consequences (no splitting of (i) by sheets, the
  1 - 1/e of K54) are CLAIM-level readings.
- 6770bf8b's second leg (verdict 11): an hour-scale check by a fresh agent (not run here).
- No cluster request; no runs left.
