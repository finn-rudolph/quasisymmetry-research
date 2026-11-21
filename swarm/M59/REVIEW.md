Last updated 2026-11-20 22:51 by the reproduction agent (Claude Opus 5.5)

# M59 review (round 8): (AX0_2)(i) at stage 10, exact over Q for all complex (h, s) with h s != 0

Read in full: MISSION.md, PRIOR_ART.md, result.md, theorem.md, NOTES.md, rerun.sh, `ax0_q59.py` (diffed against M53
`ax0/ax0_q.py`: output path only), `ax0_par59.py` (against M34 `ax0_par.py`: output path and sys.path only), M34
`parelim.py`, `verify59_flint.py`, `verify59_sing.py`, `lemmac59.py`, `export_check.py`, `mkline59.py`,
`control/run_m34_original.py`, `slice_sing.py`, `elim9_msolve.py`; M57 theorem.md and REVIEW.md (method, Lemma C),
M53 theorem.md Theorem 2 and REVIEW.md, M34 theorem.md Sec. 5; STATUS rows; K40, K57, K64, K65, K67.
Runs: cores 9-11, scratch copy (symlink tree), every process under `ulimit -v` 3 GB except the Singular identity check
(5 GB virtual, 0.42 GB RSS: see Error 4). My own scripts (not in git) are in the scratchpad `ref_M59/scripts/`:
`ref_evalcert.py`, `ref_lemmac.py`, `ref_closure.py`, `ref_c7.py`, `ref_thm1.py`. Nothing written into the repository
except this file; the lane's `work/` was only read.

## Verdicts

1. **Reduction and export** (Sec. 1: for h s != 0 a jet gives a common zero of F_0..F_44 and T2 g_M - 1).
   **ACCEPTED (exact), for the system of X29's exporter with M34's driver** (the trust base of M53's ACCEPTED (ii)).
   - `lin_eliminate` read: substitution keeps numerators, strips pivot powers, divides by contents; extras (g_M) are
     substituted and stripped, so g_M,new = c^k g_M,old at a point with c != 0. My rerun printed the guard list
     {h, s} only (76 -> 45 equations), so for h s != 0 every step is an equivalence and g_2 != 0 <=> g_M != 0.
   - Rerun of `ax0_q59.py --stage 10 --M 2 --h sym --s sym --elim 1 --prime 0`: 78 s, 0.10 GB, sha256 63f35dc7...
     = theorem.md = committed `.xz`.
   - K57: M34's ORIGINAL `ax0_par.py` (AX0M2i command of M34 `cluster/README.md`) rerun at 32003 in my scratch tree
     (55 s): `export_check.py` ALL EQUAL (45 equations, g_M, guard rows). The lane's 65521 log agrees.
   - Second engine (M35 adapted variables, M34's original `ax0_adapted.py`, Singular std): unit ideal mod 65521 at my
     points (h, s) = (-2, 5) and (11, -6) (33 s each), besides the lane's (3, 2), (-5, 7). CLAIM-level (slices mod p).
2. **The three certificates** D_k = sum N_U x^m F_i over Q[h, s] (degasc_rev, degasc_r1, degasc_r3).
   **ACCEPTED (exact).**
   - `verify59_flint.py` rerun: VERIFIED for all three (53 / 33 / 45 s, 0.67-0.94 GB); content sha256 = theorem.md.
   - `verify59_sing.py` rerun on degasc_r3 (the largest): VERIFIED (Singular 113 s, 0.42 GB RSS, 556 MB script).
   - Own check `ref_evalcert.py` (own parsers of export and certificate; D(h0, s0) = sum N_U(h0, s0) x0^m F_i at 3 random
     points modulo random 61-bit primes, 7-10 s each): holds for all three; exponents >= 0, rows in range, D != 0;
     15 of 46 rows used, the guard row in all three. Faults (+1 on a numerator coefficient, h-exponent shift, at three
     positions; row change; D + 1): detected at every point.
3. **Theorem 1** (no jet where h s C7 A != 0, A = A_223 * quartic * cubic * cubic). **ACCEPTED (exact).**
   `ref_thm1.py`: D_1 = c h^8 s^4 C7 q4 c1 c2 A_223 exactly in Z[h, s] (c of 413 bits); A_223 (degree 223) is
   irreducible mod 1000003 and 2147483629 with its degree (so over Q; factoriser checked on a planted product).
4. **C7 closure** (lines 3h = 4s, 4h + 3s = 0, the rational quintic). **ACCEPTED (exact).**
   - `ref_c7.py`: the three curve systems rebuilt from the export by my own substitution (quintic: rows times
     Q^(s-degree), guard T2 (Q^B g_M) - 1) equal the lane's files row by row; every certificate names that system
     (system_sha256); all six identities hold at random points mod 61-bit primes; gcds over Q t^11, t^12,
     t^18 (t^2+1)^3 (16t^2+1)^11. `cert_line.py verify --control` (M53's tool, identical copy in M57) rerun on all six
     (<= 18 s): VERIFIED, controls detected; content hashes = theorem.md.
   - Logic checked: the quintic is 32h^3(h^2+1) + 3s(16h^2+1), so 16h^2 + 1 = 0 has no affine point (h != 0) and
     h = t covers it; t = 0 gives h = 0, t^2 = -1 gives s = 0. 4t^2 + 1 is absent from degdesc's D, so the Q(i) point
     certificate is a redundant second argument (not rerun).
5. **Lemma C** (A' = D''_1, B = D''_2, C = D''_3 have no common zero with s != 0). **ACCEPTED (exact,
   computer-assisted).** Proof (4.4) read line by line; it is M57's argument and correct as written.
   - Directions: specialisation mod p raises ord_s and lowers deg; the exact lower bounds go the other way, so
     ord_s S-bar = 1755 = LB_0 and deg S-bar = 40407 = d_A d_B - LB_inf fix ord_s S and deg S over Q and make the
     s^1755-coefficient and lc(S) prime to p. Then a common zero with s0 != 0 has a minimal polynomial m with
     deg m-bar = deg m (lc(m) | lc(S)), m-bar | S*-bar (prime to s) and m-bar | gcd(S-bar, T-bar) = s^1755: impossible.
     C's non-constant h-leading coefficient is harmless: T with formal degrees lies in (A', C) and commutes with
     reduction. The 8 common points of (A', B) on h = 0 need no bound (they are excluded by the gcd step).
   - Tools (F1), (F2), (M), (N) as in M57 (refereed); (M') is Fulton 3.3 (5); (L), (B), (X) checked.
   - Exact data, re-derived by `ref_lemmac.py` (own hull, MV by covolume of the Minkowski sum, tested against
     resultants on four small examples; own face polynomials; branch of the smooth strict transform as an exact power
     series; jets at (+-i, 0) in Gaussian integers, resultant of the tangent cones): A' 233 = deg_h, B 225 = deg_h, constant
     h-leading coefficients; origin MV 1713 + 6 (face (1,3), root 64/15, order of B along A's branch) = 1719;
     gcd(A'(h,0), B(h,0)) = h^47 q2 q6 q14 (h^2+1)^2; at (+-i, 0) m = 3, 2 and the cones share a line: 7 each; LB_0 =
     1719 + 22 + 14 = 1755; [0:1:0] MV 12010 + 6 (common irreducible sextic of the (1,1) faces) + 2 (face (2,1), root
     320/113, exchanged chart) = 12018. Identical to `lemmac59.py` and `lemmac59_check2.py` (both rerun, 1 s / 5 s).
   - Modular part: `closure59.py` rerun at 2147483587 (20 s): ALL CONDITIONS HOLD. Independently `ref_closure.py` at
     the fourth prime 2013265921 (evaluation at all 2^16-th roots of unity, flint resultants per point with the
     formal-degree correction, own inverse NTT, interpolants checked against direct resultants at 3 random points;
     32 s, 0.8 GB): deg S = 40407, ord_s S = 1755, deg T = 44954, ord_s T = 1986, gcd(S, T) = s^1755, and an xgcd
     certificate U (S / s^1755) + V T = const != 0 checked by my own evaluation.
6. **Theorem 2** ((AX0_2)(i) at stage 10: no jet for any complex (h, s) with h s != 0). **ACCEPTED (exact,
   computer-assisted), for the system of X29's exporter with M34's driver.** Case split complete: C7 != 0 -> all
   D''_k vanish (h s C7 != 0) -> Lemma C; C7 = 0 -> verdict 4. Complex scope is correct (identities over Q, evaluation
   is a ring map), so the real version follows.
   Consequence (with M53 Theorem 2): (AX0_2) at stage 10 is exact over Q for every complex h != 0, i.e. the finite
   hypothesis of Theorem A0^(2) (which assumes h(x0) != 0) is exact; the implication itself stays "in outline" (M34).
7. **K64 finding** (no stage-9 exceptional curve, hence no stage-(L-1) positive control). **CLAIM** (mod one prime).
   Reproduced: stage-9 export (12 s, sha256 8a47867c...), msolve elimination on the lane's line (-11, 5) + t(3, -2) and
   on my line (5, 2) + t(-3, 7): elimination ideal (t - t0) with t0 exactly the point s = 0 (2 s each). A curve
   component would meet a random line, so the stage-9 exceptional set has no curve component mod p; isolated points
   are not excluded. The drop-one probe was not rerun.
8. **Tools** (`biv59.py`, `recon59.py`, `recon_line59.py`, checkers): accepted as tools. Only the exact checks carry
   the proof. The pipeline (4-5 h) was not rerun.

## Errors and overstatements

1. theorem.md l. 190-191 ("There is no stage-(L-1) exceptional curve for (AX0_2)(i)") and result.md row 6 ("there is
   no stage-(L-1) positive control"): CLAIM mod 2147483587 on two lines (three with mine); isolated stage-9 points are
   not excluded. Row 6 also says "nor stage-10 ... on two random lines": stage 10 was run on one line.
2. theorem.md l. 21-22, result.md l. 10-11 and row 1 ("the finite hypothesis of Theorem A0^(2) is exact"): add "for
   the system of X29's exporter with M34's driver; second engine only on slices mod p", as in M53's verdict. True as
   qualified. theorem.md Sec. 7 omits X13's `constant_eliminate`, which is on the export path.
3. theorem.md l. 105: the control "at (i/2, 0) the lift is refused" is logged in `runs/pointcert_q5_i.txt` as an
   uncaught AssertionError (Singular: "2nd module does not lie in the first"). The substance is right (not the unit
   ideal), but it should be reported as a result, not as a crash. The point certificate is redundant anyway.
4. Reproduction: `rerun.sh` l. 67 reads `work/m57test/D_degasc.txt`, `D_nat.txt`, which no step creates (the
   conversion from M57's `runs/D_*.json.xz` is not recorded; `set -e` stops there on a clean checkout). The Singular
   checker aborted twice for me under `ulimit -v` 3 GB = SW_MEM_GB=3 ("no more memory", rc 14, at 0.27-0.40 GB RSS);
   with 5 GB virtual it passed at 0.42 GB RSS. "peak 0.31 / 0.31 / 0.42 GB" (theorem.md l. 76) is RSS; rerun.sh step 3
   needs SW_MEM_GB=5. Neither affects the proof.
5. result.md l. 77 (proposed KNOWLEDGE): "Shared curves of an order family ... are artefacts, not exceptional sets"
   is too general (M57's stage-9 E_q was genuine): "can be artefacts; decide by an elimination".
6. theorem.md l. 26, result.md l. 10, 18, 80: "unrefereed" -> ACCEPTED (this review).

## STATUS changes

`rounds/R8/STATUS.md`, Finite statements, replace the row (AX0_2) by:

`| (AX0_2) double zero | at stage 10 for every complex h != 0, both parts. (i) no jet with s != 0, for all complex (h, s) with h s != 0 (M59 Theorem 2, ACCEPTED, computer-assisted: three certificates over Z[h, s], flint + Singular, referee's evaluation check and faults; the curve C7 = (3h - 4s)(4h + 3s)(32h^5 + 32h^3 + 48h^2 s + 3s) shared by the orders closed by six one-parameter certificates; Lemma C: the three stripped denominators have no common zero with s != 0, by exact local intersection bounds and Res_h mod p, re-derived by the referee at a fourth prime; off h s C7 A = 0, A explicit of degree 233, by one certificate (M59 Theorem 1)). (ii) at s = 0 the eleven targets vanish (M53 Theorem 2: chain of six one-parameter certificates over Q[h], flint + Singular, rerun by the referee). System = X29's exporter with M34's driver: the exact export reduced mod 65521 and 32003 equals the output of M34's original script (equations, g_M, guards); second engine (M35 adapted variables) agrees mod 65521 at h = 3 for (ii) and at (h, s) = (3, 2), (-5, 7), (-2, 5), (11, -6) for (i) | - ((i) mod p, AX0M2i, superseded) | h = 0 (outside Theorem A0^(2)); a second symbolic engine (agreement only on slices mod p) |`

Main implications, row Theorem A0, column Status, replace `proved in outline` by:
`proved in outline; double zero (M = 2, h(x0) != 0): the finite hypothesis (AX0_2) at stage 10 is exact over Q for every complex h != 0 ((ii) M53 Theorem 2, (i) M59 Theorem 2; refereed; system of X29's exporter with M34's driver), so Theorem A0^(2) needs no further finite input`
and add `M53, M59 theorem.md` to its Source.

Q3, replace `Double zero: (AX0_2)(ii) exact over Q for all h != 0 (M53), (i) mod p.` by
`Double zero: (AX0_2) at stage 10 exact over Q for all h != 0 ((ii) M53, (i) M59; refereed): Theorem A0^(2) holds (implication in outline).`

## KNOWLEDGE entries

Update to K67, to be appended:

    - Update (M59 referee, 19 Nov): (AX0_2)(i) (45 equations in 6 unknowns + guard, square 422 x 422) closed the whole
      (h, s)-plane locally in about 6 core-h: three orders with 1.6-2.1e6 numerator coefficients of <= 1060 bits from
      47-60 primes; exact checks 0.5-2 min each. New in the closure:
      - a curve shared by every degree-ascending order (C7: two lines and a rational quintic) is stripped exactly and
        closed by one-parameter certificates on each component; for h = t, s = N(t)/Q(t) multiply each row by
        Q^(its s-degree), use the guard T2 (Q^B g_M) - 1, and check that the parametrisation covers every affine point;
      - shared singular points on an axis (multiplicities 3 and 2 with a common tangent: i >= m m' + 1, Fulton);
        face roots on edges with normal (k, 1) need the exchanged chart with c = 1/tau; the third curve may have a
        non-constant h-leading coefficient (keep its formal degree in Res_h; it enters only through the gcd);
      - reconstruction: the numerators' common denominator was D's times D's integer content (about 400 bits); validate
        every rational reconstruction (64 bits of slack and a check prime) before it enlarges the common denominator;
      - Singular identity checkers on 0.4-0.6 GB scripts abort under `ulimit -v` 3 GB ("no more memory" at 0.3-0.4 GB
        RSS): run them with SW_MEM_GB=5.

Update to K64, to be appended:

    - Update (M59 referee, 19 Nov): a stage-(L-1) control need not exist. For (AX0_2)(i) the stage-9 line systems
      already have no solution with g_M s != 0 (msolve elimination ideal (t - t_(s=0)) on three random lines, mod
      2147483587, 2 s each; CLAIM), so the degree-199 factor shared by the stage-9 denominators of two orders was an order
      artefact, not an exceptional curve. Decide a shared factor by an elimination (seconds) before using it as a control.

## Open ends

- No cluster request is pending for M59.
- The certificates (1.7 GB) are only in `work/` (git-ignored); the D blocks are committed. Keep compressed copies
  outside git or fix `rerun.sh` (Error 4) so that it reruns from a clean checkout (4-5 h, SW_MEM_GB=5 for Singular).
- Wording fixes: Errors 1-3, 5, 6.
- Next uses of the method: the simple zero (AX0) and (AX0_M), M = 3..5 (stages 13, 16, 19), are the remaining finite
  inputs of Theorem A0 at a W-zero on the line; measure their export and pivot-system sizes before briefing.

## Addendum 2026-11-20: reproduction from git

- Error 4, first half, is fixed in `rerun.sh` step 5 (nothing else changed). The script now writes
  `work/m57test/D_degasc.txt` and `D_nat.txt` itself, from M57's committed `swarm/M57/runs/D_degasc.json.xz` and
  `D_nat.json.xz`. It checks the sha256 of the decompressed JSON against the new `swarm/M57/runs/D_manifest.json` and
  writes the D-block format that lemmac59.py reads. The files it writes are byte-identical to the lane's `work/m57test/`
  files.
- Test: a fresh `git worktree` of c850a50 plus the new files, cores 16-19, SW_MEM_GB=3 (default), run in parallel with
  M57's test. 14.6 min, exit 0. Steps 1, 2, 5 and 6 of `rerun.sh` ran unchanged. Steps 3-4 were skipped; in their place
  the committed D blocks `runs/D_<order>.txt.xz` stood in for the certificates. lemmac59, check2 and closure59 read only
  the D block, and the committed blocks equal those of the lane's `work/cert_*.txt` (checked).
  - Step 1 (9.5 min): the export (128 s) is identical to `runs/m2iq_L10.json.xz`. K57 export checks: ALL EQUAL at 65521
    and 32003. The second engine gives the unit ideal at (3, 2) and (-5, 7) and not at (3, 0). Both equal the recorded
    `runs/export_check_original.txt` and `runs/k57_slices.txt`.
  - Step 2 (8 s): the three structures are identical to the committed ones.
  - Step 5 (2.2 min): the M57 regression (the step that failed before) gives 2425 / 4368, EQUAL. lemmac59 and
    lemmac59_check2 give 1755 / 12018, EQUAL. closure59: ALL CONDITIONS HOLD at the three primes. All outputs equal
    `runs/m57_regression.txt`, `lemmac59.txt`, `lemmac59_check2.txt` and `closure59.txt`, up to timings.
  - Step 6 (2.8 min): the stage-9 export has sha256 8a47867c.... The line systems and msolve inputs are byte-identical to
    the lane's. The eliminants are t + 429496716, t + 1073741791 and t + 429496716, as in `runs/k64_msolve.txt`. The
    drop probe equals `control/drop_probe.txt`.
- Untested from git: steps 3-4. These are biv59/recon59 over 60-70 primes, the flint and Singular identities and faults,
  manifest59, the six C7 one-parameter certificates with their gcds, and the point certificate (4-5 h plus 1-2 h). Their
  outputs are pinned by the content hashes in `runs/manifest.json` and theorem.md. Error 4, second half, stands:
  `rerun.sh` sets no memory, and step 3's Singular checks need SW_MEM_GB=5.
The orchestrator then set `SW_MEM_GB=5` on the two Singular check lines of `rerun.sh` (steps 3 and 4; the second half
of Error 4). Untested (the multi-hour steps).
