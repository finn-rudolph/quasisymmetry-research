Last updated 2026-12-03 13:50 by M120's cluster-result referee (Claude Opus 5.5): addenda at the end (latest:
2026-12-03, CERT21F: part (b) ACCEPTED, [7be14893] to proved)

# M120 REVIEW: the (ii-a) first target at finite stages; first exact line results on (i)

Object: `swarm/M120/result.md` (final, 22:10), `PROOF_A.md`, `PROOF_B.md`, `NOTES.md`, `cluster/README.md`, the code in
`lane/`, the certificates in `scratch/lane/` (workstation, not in git) and the stripped cluster logs in
`rounds/R13/cluster_out/M120_*`. Two cluster results that arrived after the lane ended are checked here as well:
MODELCERT (22:06) and ILINE7 (22:13), with the referee's cluster check REFCHK1 of both (23:07). The referee's
scripts and logs are in `swarm/M120/review/`; the referee's rebuilt certificates are in `swarm/M120/scratch/review/`
(not in git). Nothing was committed, nothing in the graph was changed.

## Short answer

- **Part (a) is proved: on h0 = 0 the first target holds at stage 15, with no exceptional set (E1, ACCEPTED).**
  With the second target [dc3f3ff7] this is (AX)(ii-a) at stage 15 on the whole line h0 = 0, the line where the
  graph had only mod-p results [dc3541db] and where M112's generic result does not reach.
- **Part (b) is proved on two lines** of D_ell,0, g0 = -2 h0 and g0 = 8 h0, at stage 17 (E2, E3, ACCEPTED), and on the
  whole plane only for sub-families of jets (E4, all t_{k,1} = 0, ACCEPTED; MODELCERT, t_{2,1} = t_{3,1} = 0,
  ACCEPTED). In general it is open: mod p there is no universal certificate at degree 18 (CLAIM), and the jobs at
  degrees 19-21 are still running.
- **Part (c) is done in the form "two programs from M112's formulas"**, not from T and D: `exporter2.py` reproduces
  every system the certificates use. The referee extended this to all line systems, including group 7 of the three
  (i) systems, which the lane had left with one exporter.
- **Part (i) on three lines, stage 17**: (h0, g0, s0) = (0, 2s, s), (0, 2s, -s/2) and (-s, 2s, -s/2) (the last
  through M112's point, cluster job ILINE7, after the lane). All three are ACCEPTED. The referee rebuilt the first
  two certificates on the workstation with another prime, got files bit-identical to the cluster's, and checked them
  with the referee's checker; the third (degree 19, too large for the workstation) and MODELCERT were checked with
  the referee's checker on the cluster (REFCHK1, job 31026947).
- Every certificate the lane computed on the workstation (E1-E6), and the referee's rebuilds of E7 and E8, pass the
  lane's checker and the referee's independent checker (`review/refcheck.py`, FLINT polynomial products; it fails on
  corrupted copies). Every system file is reproduced bit for bit by the astra-AX exporter and polynomial by
  polynomial by the second exporter.
- No accepted fact is contradicted.

## Verdicts

The common footing of every exact result below: a jet in J_L(h0, g0, s0) gives a common zero of the selected
equations of `swarm/M112/astra/PROOF.md` Sec. 1-2 with b = -h0, g = g0/2, a = -2 s0, r_k = nr_k (cutoff M: k <= 2M,
stage L = 2M + 3). M112's referee accepted the derivation and selection for general M (`swarm/M112/REVIEW.md`,
verdicts 1-2; the recursion checked against an independent forward engine through stage 8 only). Checked here:

- **The systems.** `review/repro_systems.sh` (log `review/repro_systems.txt`; 11 min on cores 0-7):
  - `lane/sysgen7.py` (which pins `verify.py`, sha256 396f5e05..) regenerates every system file with the sha256
    recorded by the lane: raw29 (48762baa..), raw_m7_bg (f71b0ca9..), raw_m7_b-g4 (d074541e..), raw_i_m7_L101
    (faef6a85..), raw_i_m7_Lm201 (beddb56d..), raw_i_m7_L111 (7158d21d..), 21-61 s each.
  - The second exporter `lane/exporter2.py` (python-flint, sha256 e50d699a..) reproduces raw29 (29 of 29, 25 s). For
    the line systems the referee patched a copy to a line (a, b) = (A g, B1 g) (`review/exporter2_line.py`; three
    changed lines: the variable list, b and a as multiples of g): **47 of 47** on raw_i_m7_L101, raw_i_m7_Lm201,
    raw_i_m7_L111, raw_m7_bg and raw_m7_b-g4 (37-64 s, 2.1-3.6 GB). So group 7 of the (i) systems now has two
    exporters. The full raw_m7 (47 of 47) is the lane's cluster job EXPORTER2 (log in git).
  - I read `exporter2.py` against PROOF.md (2)-(5) and Sec. 2: B_1, U_1 (with a), Q, the strain terms (its Sx is
    2 (S_u v)_x, so E_x = -sum Sx and A = -sum Sy/2 are right), P, chi_{k+1} with C(f, h), U_{k,y}, X_k, [U_{k,z}]_0,
    (5), the plane eliminations (constant pivots asserted), the selection (j >= 1, j + l odd,
    d = k - 2 - floor((j-1)/2) <= M) and the weight cutoffs n, n - 1, n - 2, n + 1. It is a faithful second
    implementation of the same formulas, in another system (FLINT, not Singular). It shares the formulas, hence
    the truncation, with `verify.py`.
  - Truncation at M = 7 (M112 checked it at M = 6 only): `review/trunc_check7.py` (see verdict 2).
  - At a = 0 every term of every selected equation contains a deviation r_k, i_k or t_{k,1} (raw29: 15306 terms,
    raw_m7: 56612 terms; `review/symfamily_check.txt`): the ideal lies in that of the symmetric family, as stated in
    result.md Sec. 5 (exact).
- **The certificates.** A certificate is an identity DEN * kappa^A (params)^C * T = sum_i NUM_i m_i F_{j_i} over Z,
  F_j = c_j * (f_j restricted and homogenised with kappa), c_j the common denominator. At kappa = 1 it is an ideal
  membership in the original ring; homogenisation is only how it was found. Two checks:
  - `lane/certcheck.py` (the lane's; read line by line: header, sha256 of the system, line substitution "B1:B0" ->
    (b, g) = s (B1, B0), zero variables, homogenisation to the top weighted degree of the unrestricted f_j, dropping
    of vanishing generators, extra generators, dictionary accumulation). Rerun on all six workstation certificates:
    CERTIFICATE OK, 0.3-10 s each (`review/certcheck_rerun.txt`). It does not test that multiplier exponents are
    non-negative; the referee's checker does, and none is negative.
  - `review/refcheck.py` (the referee's, written from the format and PROOF_A.md, not from certcheck.py): its own
    parser and homogenisation; it checks the variable list against the system, exponents >= 0, indices in range,
    DEN != 0; it assembles one cofactor C_j per generator and tests DEN * T = sum_j C_j F_j with FLINT fmpz_mpoly
    products. REFCHECK OK on all six and on the referee's rebuilds of E7 and E8 (1-4 s each;
    `review/refcheck_runs.txt`). Teeth: one NUM changed by 1, the line changed to 1:1, the target changed to r3:
    both checkers fail (`review/refcheck_controls.txt`).
  - For the cluster certificates: the stripped logs in git show the input sha256, the checkout, `maccert.py`'s exact
    check on all columns and `certcheck.py`'s line. `certcheck.py` is unchanged between those checkouts and HEAD
    except for the "aff:" line type (b3d1e63 -> HEAD), which these files do not use.

1. **E1, Theorem A (part (a)).** For every real g0 != 0, every chi in J_15(0, g0, 0) has nr2 = 0 (no exceptional
   set). Identity DEN * kappa^11 s^5 r2 in the ideal of the 29 equations on b = 0 (s = g), degree 18, 25388 terms,
   DEN 27480 bits; at kappa = 1: g^5 r2 in the ideal of f_1(0, g, .), .., f_29(0, g, .).
   **ACCEPTED** (exact, computer-assisted; relative to M112's recursion, PROOF.md Sec. 1-2, as M112's own result).
   Evidence: certificate `scratch/lane/h0/h0_k11s5r2.cert` (sha256 aae06976.., matches), both checkers; system
   reproduced by both exporters. File: `swarm/M120/PROOF_A.md` (Theorem A). Not rebuilt by the referee (the check is
   the proof; the rebuild is 17 min). Missing for a derivation independent of M112's formulas: the 29 polynomials
   from T and D directly (brief (c), not started); M112's forward engine covers the recursion only through stage 8.
   With [dc3f3ff7] (s0 = nr2 = 0 implies ni2 = 0, stage 10, all (h0, g0)) and truncation (X40 verdict 13): n2 = 0 on
   J_15(0, g0, 0).
2. **E2, Theorem A' (line g0 = -2 h0, stage 17).** For every h0 != 0, every chi in J_17(h0, -2h0, 0) has nr2 = 0.
   Identity DEN * kappa^13 s^3 r2, system raw_m7_bg (b = g), 27649 terms, DEN 45909 bits. **ACCEPTED** (exact,
   relative to M112's recursion at cutoff M = 7). Evidence: `scratch/lane/line1/m7_bg_k13s3r2.cert` (fc2e6b09..),
   both checkers, system by both exporters. The cutoff M = 7: PROOF.md Sec. 2 is written for general M and was
   re-derived by M112's referee; `verify.py` hard-codes only the group counts for M <= 6, and `sysgen7.py` bypasses
   exactly that check by reading the same Singular output (read). The weighted truncation at M = 7, which M112 had
   tested only at M = 6: `review/trunc_check7.py` runs the exporter at (b, g, a) = (2/3, -5/7, 3/11) as written and
   with the cutoff removed: **47 of 47** selected coefficients identical (37 s against 23 min, 2.5 GB;
   `review/trunc_check7.txt`). One point, so evidence for the general argument of PROOF.md Sec. 2, not a proof.
3. **E3, Theorem A'' (line g0 = 8 h0, stage 17).** As E2 on b = -g/4: DEN * kappa^13 s^3 r2, 27507 terms, DEN 48328
   bits. **ACCEPTED** (same footing). Evidence: `scratch/lane/line2/m7_b-g4_k13s3r2.cert` (c237dd59..), both
   checkers. The system file, `run.sh`, `cert.log` and `check.log` are not in git (Errors 2); the referee regenerated
   the system bit for bit. Both lines lie in D_ell,0 (g0 (g0 - 4h0) = 12 h0^2, 32 h0^2).
4. **E4, Theorem A''' (whole plane, jets with t_{2,1} = .. = t_{6,1} = 0, stage 15).** For every (h0, g0) with
   g0 != 0, every chi in J_15(h0, g0, 0) with t_{k,1} = 0 for k = 2..6 has nr2 = 0. Identity DEN * kappa^2 g^13 r2 in
   (f_1, .., f_29, t_2, .., t_6) of Q[b, g, unknowns] (all 29 restricted generators non-zero; 28 used), 15893 terms.
   **ACCEPTED** (exact). Evidence: `scratch/lane/lu/m2_cert/cert_D17_k_2_g_13_r2.cert` (dd8e6605..), both checkers.
   A sub-family: it decides no point. It shows that a universal identity exists for a model, and how it looks.
5. **E5, E6 (h0 = 0; t_{2,1} = t_{3,1} = 0, resp. the slice nr2 = 3).** **ACCEPTED** (exact; both checkers;
   `lane/cert_leafA_15.txt` in git, `scratch/lane/cert/slice3_15.txt`). Incidental: E5 is implied by E1 and by
   MODELCERT; E6 by E1 where g0 != 0. The second proof of E5 (verified truncated Groebner basis,
   `scratch/lane/leafA/summary.txt`) was not checked.
6. **MODELCERT (cluster job 31014723, ended 22:06; a cluster result after the lane).** For every (h0, g0) with
   g0 != 0, every chi in J_15(h0, g0, 0) with t_{2,1} = t_{3,1} = 0 has nr2 = 0: kappa^3 g^13 r2 lies in the ideal of
   the 29 equations (b, g kept) plus (t_2, t_3), degree 18, 35126 terms, DEN 35097 bits. Cluster-result check:
   input raw29.json sha256 48762baa.. as generated (reproduced here); checkout 4b278735, the pinned commit; the job's
   `maccert.py` exact check on all 74280 columns PASSED and `certcheck.py` printed CERTIFICATE OK (log
   `rounds/R13/cluster_out/M120_MODELCERT/`); read correctly (target without b: the whole plane g != 0). The probe's
   parity-1 dimensions (74280 monomials, dim I_18 = 45198, K of dimension 66) equal MODELB's, an earlier job on
   another checkout. The referee's check, cluster job REFCHK1 (31026947, checkout 09474da4, with `review/refcheck.py`
   and `lane/certcheck.py` identical to the working tree's; log `rounds/R13/cluster_out/M120_REFCHK1/`): the file's
   sha256 d3df0f38.. as logged, the system's 48762baa.., then `REFCHECK OK` (28 of 29 generators used) and
   `CERTIFICATE OK`, exit 0 each, in 5 s. **ACCEPTED** (exact; relative to M112's equations, as E4). Implies E5 and strengthens E4 (two plane data set to zero instead of five).
7. **E7, Theorem I (part (i), line (h0, g0, s0) = (0, 2s, s), stage 17).** For every s != 0, J_17(0, 2s, s) is
   empty: DEN * kappa^4 s^14 = sum of NUM m F_j on raw_i_m7_Lm201 ((a, b) = (-2g, 0)), degree 18, 26233 terms, DEN
   34235 bits; at kappa = 1: g^14 lies in the ideal of the 47 equations on that line. Evidence in git: the job's log
   (`rounds/R13/cluster_out/M120_ILINE7C/`: input sha256 beddb56d.., checkout de3b5cd6, exact check PASSED,
   CERTIFICATE OK, file sha256 16a2326c..). The referee rebuilt the certificate on the workstation with the other
   prime 2147483629 (`ABCD_S32=1 SW_MEM_GB=8 swarm/sw run M120 swarm/M120/lane/lucert_auto.py 0:1 18 OUT --raw
   swarm/M120/lane/raw_i_m7_Lm201.json --mult 1 --threads 8 --parity-order 0,1 --prime 2147483629`; 9 min on cores
   0-7, 4.0 GB; log `review/rebuild_E7.txt`, file in `scratch/review/E7_p2147483629/`). The probe gives the same
   dim I_18 = 38864 and the same five monomials as the cluster's prime, and the certificate file is **bit-identical**
   to the cluster's (sha256 16a2326c..: the rational solution of the chosen square system does not depend on the
   prime once the same rows and columns are chosen). REFCHECK OK and CERTIFICATE OK on it. **ACCEPTED** (exact,
   relative to M112's equations with a = -2 s0 kept, cutoff 7; the system by two exporters).
   The line lies in D_ell (g v = 12 s^2 > 0, v = g - 4h + 4s).
8. **E8, Theorem I' (line (0, 2s, -s/2), stage 17).** J_17(0, 2s, -s/2) is empty for s != 0: DEN * kappa^8 s^10,
   raw_i_m7_L101 ((a, b) = (g, 0)), degree 18, 28767 terms, DEN 32311 bits. Evidence in git: the job's log
   (`rounds/R13/cluster_out/M120_ILINE7B/`: input sha256 faef6a85.., checkout de3b5cd6, exact check PASSED,
   CERTIFICATE OK, file sha256 9bde771b..); the system by both exporters (group 7 by the referee's run). Rebuilt by
   the referee as E7 (`--raw swarm/M120/lane/raw_i_m7_L101.json`, prime 2147483629; 11 min, 5.1 GB; log
   `review/rebuild_E8.txt`): the same dim I_18 = 41172 and monomials k^8 s^10, k^10 s^8, k^12 s^6, and a
   bit-identical file (sha256 9bde771b..); REFCHECK OK and CERTIFICATE OK. **ACCEPTED** (exact, same footing as E7).
   This line lies on v = 0 (g - 4h + 4s = 2s - 2s), outside D_ell: Theorem 1 does not need it (Errors 4).
9. **ILINE7 (cluster job 31009630, ended 22:13; a cluster result after the lane).** J_17(-s, 2s, -s/2) is empty for
   every s != 0: kappa s^18 lies in the ideal of the 47 equations on (a, b, g) = s (1, 1, 1) (raw_i_m7_L111),
   degree 19 (K_18 = 0 in both parities, mod p), 45072 terms, DEN 67598 bits, file sha256 9e6054b8... Cluster-result
   check: input sha256 7158d21d.. (reproduced here by both exporters), checkout b3d1e63b (pinned), exact check on
   all 112717 columns PASSED, CERTIFICATE OK; read correctly (a = -2 s0 = s, b = -h0 = s, g = g0/2 = s). The line
   passes through M112's point (-1, 2, -1/2) and lies in D_ell (g v = 8 s^2). The referee's check, REFCHK1 (job
   31026947, log `rounds/R13/cluster_out/M120_REFCHK1/`): the file's sha256 9e6054b8.. as logged, the system's
   7158d21d.., then `REFCHECK OK` (33 of 47 generators used, 11 s) and `CERTIFICATE OK`, exit 0 each. **ACCEPTED**
   (exact, same footing as E7).
10. **C1 (part (c)).** "exporter2.py reproduces the selected equations": **ACCEPTED** as stated, and extended (see
    "The systems"). It is a second program from M112's formulas, not a derivation from the statement's definitions.
11. **P1-P5 (mod p).** **CLAIM** (one prime, 2147483647, unless two are named). Read against the logs in git where
    they exist (LINEPURE, LUCERT18, MODELA, MODELB, ILINE7B/C, ILINE7): the quoted dimensions and forms are those of
    the logs. Two consistency checks: the referee's rebuild of E7 at p = 2147483629 found the same dim I_18 = 38864
    and the same five monomials as ILINE7C at 2147483647; MODELCERT and MODELB agree. P2 (no universal form at
    degree 18; none at 19 in parity 1) is the decisive negative statement for part (b); it is one prime and a
    rank computation in code written that day (`dixon_abcd.c`, probe mode), cross-checked against Singular on smaller
    cases only (result.md Sec. 4). UNIVPURE7, still running, is the planned second engine at degree 18.
12. **Structure (result.md Sec. 5).** The inclusion in the ideal of S is exact (verdict "The systems"). The rest is
    heuristic or CLAIM, as the lane marks it.
13. **PROOF_B.md** is a conditional write-up and no result. Its logic is right: an identity with target
    kappa^A b^I g^C r2 gives nr2 = 0 where b^I g^C != 0, and h0 = 0 is then Theorem A (a stage-17 jet truncates to a
    stage-15 jet; nr2 depends on the 5-jet). Its check list is the one to follow; add `review/refcheck.py`.

## Errors and overstatements

1. `result.md` l. 160 and `PROOF_A.md` (Theorems I, I'): "Not confirmed by a second program: group 7 (18 polynomials)
   of the three raw_i_m7_L*.json". Now confirmed: the referee's patched exporter2 reproduces all 47 polynomials of
   each (`review/repro_systems.txt`). Likewise `PROOF_A.md`, Theorem A, "There is one exporter" is out of date (C1).
2. `result.md` E3 and `PROOF_A.md` Theorem A'': the evidence `scratch/lane/line2/raw_m7_b-g4.json`, `run.sh`,
   `cert.log`, `check.log` is not in git. The system is regenerable with its sha256 recorded (`rules/COMMON.md`
   allows that), but the rebuild command lives only in the untracked `run.sh`. In git it should read:
   `swarm/sw run M120 swarm/M120/lane/sysgen7.py 7 b=-g/4 out=FILE` (sha256 d074541e..), then
   `swarm/sw run M120 swarm/M120/lane/univ_probe.py 18 FORMS --line 0:1 --raw FILE --lm-out LM`, then
   `SW_MEM_GB=6 swarm/sw run M120 swarm/M120/lane/maccert.py 0:1 18 "k^13*s^3*r2" OUT --raw FILE --lm LM --prime 2147483647 --solver abcd --batch 500`.
3. `lane/certcheck.py` does not reject negative multiplier exponents or out-of-range generator indices (Python's
   negative indexing). Neither occurs in any certificate checked here, and a negative index still names a
   generator, so no result is affected; a negative exponent would turn the identity into a Laurent identity. The
   referee's checker tests both.
4. `result.md` E8 and `PROOF_A.md` Theorem I' do not say that the line (0, 2s, -s/2) lies on the plane
   v = g - 4h + 4s = 0, outside the region D_ell where Theorem 1 uses (i) ([6394de0d]). The result is correct; it is
   not needed for Theorem 1. E7's line and ILINE7's line are in D_ell.
5. `result.md` E1-E8 say "real or complex". J_L is defined for real jets; "complex" means the same algebraic
   statement for complex solutions of the same equations. Harmless, but the graph text should say "real (h0, g0)" for
   the statement and "the identity holds over Q" for the strength.

## Relation to the graph

M112's stage-15 generic result (proposed in `swarm/M112/REVIEW.md`, addendum of 28 Nov) is not yet a fact; R12 has
not been merged. The texts below are written so that they stand with or without it.

1. **E1: new.** Proposed fact, a part of (AX) at finite stages [71997388]:
   - Title: "(AX)(ii-a) on h0 = 0 at stage 15 (M120 Theorem A)".
   - Statement: for every real g0 != 0, every invariant stage-15 jet over (0, g0, 0) has nr2 = 0; with (AX)(ii-a)
     second target [dc3f3ff7] (stage 10, hence stage 15 by truncation) n2 = 0. So (ii-a) at finite stages holds on
     the whole line h0 = 0, with L = 15.
   - Evidence: [exact | ACCEPTED], computer-assisted, relative to M112's selected equations (astra-AX PROOF.md
     Sec. 1-2; M112 REVIEW verdicts 1-2). Identity: g^5 nr2 lies in the ideal of the 29 selected stage-15 equations
     at b = 0 over Q (homogenised: DEN kappa^11 s^5 r2, degree 18, 25388 terms, DEN 27480 bits). Certificate
     176 MB, not in git: sha256 aae06976cd2c694ca97af53db60d28ab9cea59fb58378324ca1d8122c377b399, rebuild command in
     `swarm/M120/PROOF_A.md`. Equations: two exporters (astra-AX `verify.py`, Singular; `swarm/M120/lane/exporter2.py`,
     python-flint), both from M112's formulas. Checkers: `swarm/M120/lane/certcheck.py`, `swarm/M120/review/refcheck.py`.
     Verdicts: swarm/M120/REVIEW.md#1.
   - Relation: [dc3541db] (stage 10 on h0 = 0) stays open and CLAIM; E1 does not decide stage 10. E1 fills the
     h0 = 0 gap of M112's generic set (Z' contains h0 = 0).
2. **E2, E3: new.** Proposed fact, a part of [71997388]: "(AX)(ii-a) first target on g0 = -2 h0 and g0 = 8 h0 at
   stage 17 (M120 Theorems A', A'')": for every real h0 != 0, every invariant stage-17 jet over (h0, -2h0, 0) and over
   (h0, 8h0, 0) has nr2 = 0 (so n2 = 0 with [dc3f3ff7]). [exact | ACCEPTED], relative to M112's equations at cutoff 7
   (47 equations, two exporters). Certificates (not in git): sha256 fc2e6b09.. (b = g) and c237dd59.. (b = -g/4).
   Verdicts: swarm/M120/REVIEW.md#2, #3. Note: both lines lie in D_ell,0; g0 = 8 h0 is not one of the special lines
   of [c4655d1a] (8 h0 + g0 = 0).
3. **E4, MODELCERT: new, a note** (they decide no point). On [71997388] or on M112's generic fact: "For the jets
   with t_{2,1} = t_{3,1} = 0 the first target holds at stage 15 at every (h0, g0) with g0 != 0, by one identity
   kappa^3 g^13 r2 (M120 MODELCERT, ACCEPTED); for t_{2,1} = .. = t_{6,1} = 0 also by
   kappa^2 g^13 r2 at degree 17 (M120 E4, ACCEPTED). The general universal identity is not found: none at degree 18
   (CLAIM)."
4. **E7, E8, ILINE7: new.** Proposed fact, a part of (AX)(i) at finite stages [f785685f]: "(AX)(i) at stage 17 on three
   lines (M120)": for every real s != 0 there is no invariant stage-17 jet over (h0, g0, s0) = (0, 2s, s),
   (0, 2s, -s/2) or (-s, 2s, -s/2). Evidence per line: (0, 2s, s) and (0, 2s, -s/2) [exact | ACCEPTED] (identities
   kappa^4 s^14 and kappa^8 s^10 at degree 18; certificates rebuilt by the referee, bit-identical to the cluster's,
   sha256 16a2326c.. and 9bde771b.., not in git; verdicts 7-8); (-s, 2s, -s/2) [exact | ACCEPTED]
   (kappa s^18 at degree 19, sha256 9e6054b8.., on the cluster, checked by the referee's checker in REFCHK1; verdict
   9). All three relative to M112's equations
   with a = -2 s0 kept, cutoff 7 (two exporters). Note: the first and third lines lie in D_ell, the second on v = 0
   outside it; [d8c90967] (stage 11, the whole plane h0 = 0, CLAIM two primes) is consistent with them.
5. **C1**: new evidence for M112's proposed generic fact: its "relative to the experiment's jet code" now has a
   second exporter, `swarm/M120/lane/exporter2.py`, which reproduces the 29 stage-15 equations (and the 47 of stage
   17) exactly (M120 C1; referee rerun).
6. **P2** (CLAIM): a note on [f55883cb] or the new fact 1: "No identity phi(kappa, b, g) r2 in the stage-17 ideal at
   degree 18 (mod 2147483647, M120 LUCERT18)."
7. **Theorem 1.** No status changes. With fact 1 and fact 2, the s0 = 0 part of the restricted container
   [4fdfb117] loses the line h0 = 0 and the two lines: a field's crossing data with s0 = 0 lie in
   (pi(E_A(R)) cap D_ell,0) minus {h0 = 0, g0 = -2 h0, g0 = 8 h0} (and, once M112's fact is merged, inside its implicit
   Z'). It still decides no point of pi(E_A(R)) elsewhere.

## Open questions

1. Is there an identity phi(kappa, b, g) r2 in the stage-17 ideal (47 equations, b and g free) at degree 19, 20 or
   21, with phi nonvanishing on {g != 0} (or on {b g != 0})? Pending: LUCERT19 parity 0, LUCERT20B, LUPROBE21B ->
   CERT21B. Mod p: not at 18, not at 19 in parity 1.
2. Why is the universal degree the line degree plus 3 in both models (14 -> 17, 15 -> 18)? The universal targets in
   the models carry g^13-g^14, while the line targets carry s^3: the certificate must vanish to high order on g = 0,
   b != 0 (the direction where the statement is not asked). Is the extra degree the price of polynomiality in
   beta = b/g, i.e. of excluding an exceptional set?
3. (i) on the whole plane h0 = 0 at stage 17: one identity phi(kappa, a, g) in the ideal on b = 0 with a, g free.
   Lines need degree 18 there; what is the two-parameter degree?
4. Does (ii-a) at stage 15 fail anywhere on h0 != 0 in D_ell,0? (No sign of it: every line probed mod p and every
   M112 test point is fine.)

## What it answers

- The brief asked for (a), (b), (c). (a) is answered completely; (b) on two lines and for two sub-families; (c) in
  the weaker form "second implementation of M112's formulas". The premise was right: Theorem 1's container form
  needs the first target exactly at real points of D_ell,0, and h0 = 0 was the part no earlier result could reach.
- The brief writer's reading of the first test (no exceptional set on lines; h0 = 0 cheap) was confirmed: every line
  the lane tried has a pure certificate at degree 18 (stage 17). The brief's suggested routes (a recorded elimination
  of M112's matrix to make Z' explicit; one parameter at a time with an explicit exceptional set) were not taken: the
  lane went for one universal identity with no exceptional set. That is the cleanest possible outcome, and its
  failure at degree 18 (mod p) is informative, but the explicit-exceptional-set route is still untried.
- Part (i), added by the user in the evening, has its first exact statements on h0 = 0 and the first exact line
  through M112's point.
- What Theorem 1 gains is a smaller s0 = 0 container (Relation 7), not a decided case.

## Tools and techniques

- **Pure-degree cofactor certificates by Dixon lifting** (`lane/maccert.py`, `lane/dixon_abcd.c`, checked by
  `lane/certcheck.py`): homogenise with a weight variable kappa; take the degree-D piece; remove the triangular rows
  (multiples of leading monomials); LU mod p of the dense Schur complement; p-adic lifting; rational reconstruction;
  exact check. It turns a mod-p ideal membership of a system with tens of thousands of monomials into a
  standard-library-checkable identity in minutes on the workstation (E1: 34184 unknowns, 17 min; the referee's
  rebuilds of E7 and E8: 9 and 11 min on 8 cores, 4-5 GB, with no Singular). The solutions are far below the
  Hadamard bound (27-68 kbit), and they are reproducible: with another prime the rebuilds gave the cluster's files
  bit for bit. This is the most valuable product of the lane: it applies to every CLAIM-level "unit ideal" or
  "target in the ideal" result whose system is (or can be made) weighted-homogeneous, for example the h0 = 0 plane
  of (i) at stage 11 [d8c90967] (70 rows, 14 unknowns) and the stage-10 statements on special lines. It needs the pure degree to be moderate; it gives no exceptional set to
  manage because it works on lines through the origin of a graded parameter space or on the universal ideal.
- **Probe by elimination mod p** (`lane/luprobe.py`): K_D and dim I_D without a Groebner basis, also choosing the
  pivot columns for the certificate; 17 min at 181000 columns where Singular did not end in 7 h. One prime, CLAIM.
- **Model probes** (the ideal plus a few unknowns as generators) give lower bounds for the universal degree in
  minutes. Cheap and sound (K_D of the model contains K_D of the real ideal).
- **Line systems by substitution inside the exporter**, with the referee's patched second exporter
  (`review/exporter2_line.py`) as their cross-check: any rational line costs about a minute per exporter.

## Important

- Nothing in the graph is contradicted. No accepted fact needs a change.
- REFCHK1 (`swarm/M120/cluster/README.md`, last section) passed: ILINE7 and MODELCERT are ACCEPTED (verdicts 6, 9).
- Each later `CERTIFICATE OK` of the pending jobs (LUCERT19, LUCERT20B, CERT21B, ILINE6, UNIVCERT7) needs the same
  check; a universal certificate at degree 19-21 would prove part (b) on the whole plane (`PROOF_B.md`).

## Next steps

1. The pending jobs (above). Read each end with `result.md` Sec. 6; run `review/refcheck.py` and
   `lane/certcheck.py` on every new certificate.
2. If the universal degree is 22 or more: the explicit-exceptional-set route, in the form of the brief (M119's
   template): treat beta = b/g as a coefficient, find the line certificate at degree 18 over Q(beta), and decide the
   roots of its denominator. Its cost is the beta-degree of that denominator, unknown (M112's minors had degree in
   the thousands; X47 and M108 failed there). Price it first, mod p: fix the rows and columns chosen at one generic
   beta, solve the square system mod p at many beta values (one LU of about 20000 x 20000 each, about a minute on the
   workstation) and reconstruct the solution as a rational function of beta; the degree is known when the
   reconstruction stabilises. If it stabilises at a degree in the tens, the exact family certificate and its real
   exceptional lines (each a line certificate, `lane/linechain.sh`) are days of work; if it has not stabilised after
   a few hundred values (a few hours), drop it.
3. More lines are cheap: any rational line of part (b) is a workstation certificate of 20-45 min (`lane/linechain.sh`),
   any rational line of (i) through the origin of (a, b, g) a cluster job of 25 min. Lines do not add up to a region,
   but special lines of the graph ([c4655d1a]: 8 h0 + g0 = 0; 16 h0 + g0 = 0; g0 = 4 h0) can be closed one by one.
4. The certificate method on other CLAIM-level unit-ideal results (Tools), starting with (i) on the plane h0 = 0
   ([d8c90967]); a two-parameter identity there is the same kind of job as part (b).
5. Part (c) in full (the equations from T and D) would make every result here independent of M112's formulas at
   once; M119's `direct_engine.py` (through stage 10) is the starting point. Lower priority than 1-4: M112's
   derivation is ACCEPTED and two programs now agree on every system.

## Addendum 2026-11-30: LUCERT19, LUCERT20B, UNIVPURE8, LUPROBE21B (cluster-result check)

These four results arrived after the review. They are checked together as `rules/REFEREE.md`, "Checking a cluster
result" asks. OUT rows: `rounds/R13/JOBS.md` (11-29 23:41, 11-30 00:36, 01:12, 01:48). Stripped logs (in git):
`rounds/R13/cluster_out/M120_<request>/`. My script and log: `review/clusterchk_1130.sh` and
`review/clusterchk_1130.txt` (with `review/restrict_check.py` and `review/cmp_forms.py`; 6 min on cores 12-15, under
0.6 GB). Work files: `scratch/review/clusterchk/` (not in git). CERT21D (31040320) is not covered here.

**Input.** LUCERT19, LUCERT20B and LUPROBE21B read `lane/raw_m7.json` from their checkouts:
- The file is the same blob in f21224c7, 9db4df0c and 4b278735, in EXPORTER2's a0cc0edd and in HEAD: sha256
  0242d497..71b6, git blob c304dcdf. It was committed once (7e0de5c), with the sha256 that the lane recorded for the
  output of `lane/sysgen7.py 7` (NOTES.md l. 157).
- It was not regenerated here, because the generator needs 6 GB. Three checks anchor it:
  - EXPORTER2 (the second program, on the same blob) reproduced all 47 polynomials.
  - Its groups 2-6 are raw29.json's strings.
  - Restricted to b = g and to b = -g/4, its 47 polynomials equal, up to constants, those of raw_m7_bg.json and
    raw_m7_b-g4.json: **47 of 47** each (`review/restrict_check.py`, 3 s). raw29.json and both line files were
    regenerated bit for bit on 29 Nov.
- UNIVPURE8 wrote its systems inside the job with the pinned generator (verify.py sha256 396f5e05..): raw_m8.json
  dc5278d1.. and raw_m8_bg.json 9fbb3a2a... They exist only on the cluster and are not reproduced here. For a mod-p
  probe that is enough.

**Code.**
- Each log names the commit of its last start. Each is the pinned worktree of the SUB row, and each command is,
  character for character, the command of its README section:
  - LUCERT19: f21224c7, restart 1. This is before b0c2fce, so it ran the plain 64-bit elimination, and its probe
    stops with `FAIL` if a target column is a triangular pivot (no silent loss).
  - LUCERT20B: 9db4df0c, restart 2. It contains b0c2fce, as requested.
  - UNIVPURE8: 0dbcc6e5 (Singular).
  - LUPROBE21B: 4b278735 with `ABCD_S32=1`. It contains cf96f2f (`eliminate32`).
- LUCERT19's parity-1 result is the same before and after its preemption (dim I_19 = 154635; INBOX 21:38).
- The probe path of `luprobe.py` and `dixon_abcd.c` has not changed from 4b278735 to HEAD; only the lifting's resume
  and a progress filter changed.
- I read that path (`luprobe.py`; `eliminate`, `eliminate32` and the probe output of `dixon_abcd.c`):
  - The target columns come last, so the echelon rows with their pivot among them span I_D cap span(targets).
    Together with the triangular rows there, that is K_D r2. The monomials printed are the unit rows of its reduced
    echelon form.
  - The lazy sums stay below 2^64 for p < 2^31.
  - The delayed updates inside a block are those of a left-looking LU.
  - No error found.
- An independent test, on the code of 4b278735 (`review/clusterchk_1130.txt`):
  - The model: the universal stage-17 system with t_{2..7,1} and i_3..i_7 set to 0, at degrees 14 and 15, both
    parities.
  - `ABCD_S32=1`, the 64-bit blocked elimination and the plain loop give byte-identical forms and pivot-column files.
  - Singular (`univ_probe.py`) gives the same dim I_D per parity (3424/3463 and 5658/5621) and the same K_D as a
    subspace. At degree 14 that is dimension 18 + 30 with no monomial in it; at degree 15, 49 + 52 with monomials.
  - On the real universal system at degree 14, `ABCD_S32=1` and Singular agree: dim I_14 = 7664/7704, K_14 = 0.
  - The rebuilds of E7 and E8 (verdicts 7-8: `ABCD_S32=1` at another prime against the cluster's 64-bit probe) test
    `eliminate32` at a larger size.

**Reading.** Every number in the four OUT rows is the log's.
- LUCERT19: K_19 = 0 in both parities, so on all 171 forms of degree 17 (90 + 81). dim I_19 = 154635 in parity 1 and
  154912 in parity 0.
- LUCERT20B: K_20 = 0 in both parities, so on all 190 forms of degree 18 (90 + 100). dim I_20 = 263971 / 263618.
- Since kappa K_D lies in K_{D+1}, K_20 = 0 gives K_D = 0 for every D <= 20. Mod p the universal pure degree is
  exactly 21.
- LUPROBE21B probed parity 1 only, the forms with even kappa exponent; parity 0 is not needed. In parity 1, dim K_21
  = 82 of 110, with 63 monomials kappa^a b^i g^c. In all of them a is even and between 2 and 14, and c >= 3. The
  target kappa^2 g^17 r2 is the one with the smallest power of b, then of kappa.
  - No monomial is free of kappa, and none is free of g^3. That is as expected: the statement is not asked at g = 0.
- UNIVPURE8 (stage 19, cutoff M = 8):
  - On the line b = g: K_16 = K_17 = 0, and K_18 holds the same 14 monomials s^16, .., kappa^13 s^3 (times r2) as at
    stage 17 (`scratch/lane/univ_probe_m7_bg_D18.txt`).
  - Universal: K_17 = K_18 = 0.
- One prime, 2147483647, throughout. The universal ideal has no guards; the factor g^17 plays their role.

**Grades.**
- All four: **CLAIM** (mod p, one prime).
- LUPROBE21B's form becomes exact only through CERT21D, which gets its own check.
- K_18 = K_19 = K_20 = 0 stay CLAIM. A second prime is not needed for anything decisive.

**What it means for M120's results.**
1. Verdict 11 (P2) and Open questions 1-2: mod p, the universal stage-17 identity first exists at degree 21, with
   phi = kappa^2 g^17. At kappa = 1, phi is non-zero wherever g != 0, so it has no exceptional set and covers
   h0 = 0 (I = 0 in `PROOF_B.md`). The two models' gap "line degree + 3" holds for the real system (18 -> 21).
2. **If CERT21D ends with `CERTIFICATE OK .. (k^2*g^17*r2) .. line univ, zero [], extra [], degree [21]` and its
   two-checker run passes:**
   - `PROOF_B.md` Theorem B holds with A = 2, I = 0, C = 17: nr2 = 0 on J_17(h0, g0, 0) for every real (h0, g0)
     with g0 != 0. This is relative to M112's equations at cutoff 7, with two exporters, the footing of E2.
   - With [dc3f3ff7], (ii-a) then holds at stage 17 at every (h0, g0) with g0 != 0, so on all of D_ell,0.
   - That is the hypothesis of Theorem 1, container form [30948700]: "the first target at some finite stage at every
     real (h0, g0) with g0 (g0 - 4h0) > 0".
   - Consequences for the graph:
     - No field as in Theorem 1 has data outside pi(E_T(R)) at any crossing.
     - The s0 = 0 piece (pi(E_A(R)) cap D_ell,0) x {0} of [4fdfb117] drops out.
     - In [71997388], "the first target of (ii-a) at some finite stage" leaves "Missing". Only (i) [f785685f]
       remains.
   - E2 and E3 become special cases. E1 (stage 15 on h0 = 0), E4 and MODELCERT (stage 15, sub-families) stand as
     they are. [f55883cb] is stated at stage 10 and stays open as stated.
3. Until then, nothing in the graph changes beyond the CLAIM notes below.
4. UNIVPURE8: one more stage does not lower the degrees up to 18, so plan B gives nothing there. It is no new
   statement.
   - Suppose groups 2-7 of raw_m8.json are raw_m7.json's 47 polynomials. The truncation of PROOF.md Sec. 2 says so;
     it was checked for 6 -> 7, not for 7 -> 8.
   - Then the stage-19 ideal contains the stage-17 one, and UNIVPURE8's universal K_17 = K_18 = 0 would be a
     Singular confirmation of LUCERT18's K_18 = 0. That is the second engine that verdict 11 lacked.
   - A one-minute comparison on the cluster would settle it (raw_m8.json stays there). Low priority now.

**Proposed graph text (notes, CLAIM; for [f55883cb] or for the stage-17 fact, once there is one).**
- "Universal pure degree at stage 17 (M120, mod 2147483647, one prime; CLAIM)":
  - No form phi(kappa, b, g) with phi r2 in the degree-D piece of the homogenised ideal of the 47 selected stage-17
    equations, for D = 18, 19, 20 (LUCERT18, LUCERT19, LUCERT20B; both parities).
  - At D = 21, kappa^2 g^17 r2 lies in it (LUPROBE21B; in the parity probed, K_21 has dimension 82 and 63
    monomials).
  - Exact certificate: CERT21D (job 31040320).
  - Logs: `rounds/R13/cluster_out/M120_{LUCERT18,LUCERT19,LUCERT20B,LUPROBE21B}/`. Verdicts: swarm/M120/REVIEW.md,
    addendum 2026-11-30.
- "At stage 19 (cutoff M = 8), the line b = g has its first forms at degree 18, as at stage 17, and the universal
  ideal has none at degrees 17-18 (M120 UNIVPURE8; Singular, mod 2147483647; CLAIM)."

**Next.**
- CERT21D's check, as already decided. Nothing else is needed from these four jobs.
- UNIVPURE7 (30972319, Singular on raw_m7.json at degrees 18 and 19) is still running.
  - When it ends, its dim I_D per parity must equal LUCERT18's (88909/89076) and LUCERT19's (154912/154635, parity
    0/1). That is a second engine for the negatives; the parity labels of the two programs agree (test above).
  - UNIVCERT7 waits on it (afterany). With K_18 = K_19 = 0 it can only end with "no monomial target", or with no
    log if UNIVPURE7 hits its time limit. It can be cancelled without loss.

## Addendum 2026-12-03: CERT21F with REFCHK21, ILINE6 with REFCHK2, UNIVPURE7 (cluster-result check)

These results arrived after the review and are checked together (`rules/REFEREE.md`, "Checking a cluster result";
`swarm/M135/REVIEW.md`, Next steps 1). OUT rows: `rounds/R15/JOBS.md` (12-03 11:23, 13:24) and `rounds/R13/JOBS.md`
(11-30 02:35, 02:46; 12-01 21:49). Stripped logs (in git): `rounds/R15/cluster_out/{M135_CERT21F,M120_REFCHK21}/`,
`rounds/R13/cluster_out/{M120_ILINE6,M120_REFCHK2,M120_UNIVPURE7}/`. My script and log: `review/clusterchk_1203.sh`
-> `review/clusterchk_1203.txt` (2 s); `review/restrict_i_m6.py` -> `review/restrict_i_m6.txt` (2 s, under 0.1 GB;
cores 4-7). CERT21D (31040320) needs no separate check: its LU and its 1000 lifting steps only fed CERT21F's lifting,
and the certificate is checked against the system, not against the way it was found.

**Short answer.**
- **CERT21F: part (b) is proved.** kappa^2 g^17 r2 lies in the kappa-homogenised ideal of the 47 selected stage-17
  equations with b and g free (`lane/raw_m7.json`), degree 21. Two independent exact checkers passed on the same file.
- So `PROOF_B.md` Theorem B holds with A = 2, I = 0, C = 17. **ACCEPTED** (exact, computer-assisted; the footing of
  E2 and E3). [7be14893] can move to proved.
- ILINE6 is **ACCEPTED** (exact). It gives the line through M112's point at stage 15. That is a cross-check: the
  graph has this ray at stage 10 already ([5be0037f]).
- UNIVPURE7 confirms LUCERT18's K_18 = 0 with a second engine (Singular, same prime). Its degree 19 timed out: no
  answer.

**Input.**
- CERT21F and REFCHK21 read `lane/raw_m7.json`:
  - The blob at their checkouts b3679a3 and 31e4bd6 has sha256 0242d497..71b6. Both jobs print that sha256. It is
    the same blob as at LUPROBE21B's 4b27873, at EXPORTER2's a0cc0ed and at HEAD.
  - Both checkers refuse a certificate whose header names another system. So the header names this file, as
    `PROOF_B.md` item (3) asks.
  - Provenance as in the addendum of 30 Nov:
    - the lane recorded this sha256 for the output of `sysgen7.py 7`;
    - EXPORTER2, the second program, reproduces all 47 polynomials exactly and in order (`exporter2.py` compares
      coefficient by coefficient);
    - its restrictions to b = g and to b = -g/4 equal the line files, which were regenerated bit for bit.
  - Not done: a bit-for-bit rerun of `sysgen7.py 7`. It needs 6 GB; I had 1 GB. The exact match with the second
    exporter makes that rerun optional (Next steps 3).
- ILINE6 and REFCHK2 read `lane/raw_i_m6.json`, sha256 ce2507bf.. at b3d1e63 and 2b7ef7b, as both jobs print.
  - No referee had reproduced this file before, and the lane's `exporter2.py --afree` run (29 of 29) has no log in
    git. Its generator needs more than 1 GB (my run of `sysgen7.py 6 a=free` was stopped at the cap).
  - So I anchored it by restriction (`review/restrict_i_m6.py`; my own parser):
    - on ILINE6's line a = b = g, its 29 polynomials equal, polynomial by polynomial and up to non-zero constants,
      groups 2-6 of `raw_i_m7_L111.json`. The first review regenerated that file bit for bit with `sysgen7.py`, and
      its second exporter reproduced it (47 of 47);
    - the same holds on a = g, b = 0 against `raw_i_m7_L101.json`, on a = -2g, b = 0 against
      `raw_i_m7_Lm201.json`, and at a = 0 (b, g free) against `raw29.json`: 29 of 29 each;
    - controls with wrong lines ((1, 0), (2, 1) against L111; (1, 1) against L101) give 0 of 29.
  - The certificate uses only the restriction to a = b = g. So the generators ILINE6 used are those that both
    exporters give on that line (groups 2-6 at M = 7 are the M = 6 selection, as for raw_m7/raw29).
- UNIVPURE7 read `raw_m7.json`, the same blob at ea99be6.

**Code.**
- Each log has exactly one start (restart 0) at the pinned checkout of its SUB row: CERT21F b3679a3a (it contains
  1817fbb, as its README asks), REFCHK21 31e4bd62, ILINE6 b3d1e63b, REFCHK2 2b7ef7bf, UNIVPURE7 ea99be66.
- The logged commands of CERT21F, ILINE6 and UNIVPURE7 are, character for character, those of their README sections
  (`swarm/M135/cluster/README.md` CERT21F; `swarm/M120/cluster/README.md` ILINE6 and UNIVPURE7).
- REFCHK2 and REFCHK21 have no README section of their own. They run the "same two commands" of REFCHK1's last
  paragraph: sha256sum, `review/refcheck.py`, `lane/certcheck.py`. Their exact commands are in their logs and SUB rows.
- `review/refcheck.py` (sha256 b07cf61b..) and `lane/certcheck.py` (0f392569..) are byte-identical at REFCHK1
  (09474da), REFCHK2, REFCHK21, CERT21F and HEAD. The CERT21F job ran M120's `certcheck.py` itself (M135's
  `lucert_auto.py` calls `M120/lane/certcheck.py`), after `maccert.py`'s exact check.
- I read both checkers again for this file, as `PROOF_B.md` items (1)-(4) ask:
  - **refcheck.py:**
    - it refuses a header hash that is not the system's;
    - for "univ" the variable list must be exactly the system's unknowns plus b, g and k;
    - it requires exponents >= 0, indices in range and DEN != 0;
    - F_j = c_j * homog(f_j), and DEN * target = sum_j C_j F_j is tested with fmpz_mpoly products.
  - **certcheck.py:** for "univ", `on_line` is empty, so b and g stay variables; it uses the same homogenisation and
    scaling, and compares dictionaries.
  - Soundness at kappa = 1 does not depend on the weights. They only fix the powers of kappa, and both checkers
    keep them >= 0.
  - The F_j at kappa = 1 are c_j f_j, so the identity gives DEN g^17 r2 in (f_1, .., f_47) over Q (item 4).
  - No error found.
- The lifting code (M135's blocked sweeps, CERT21D's LU and its 1000-step checkpoint) only proposes DEN and the
  NUM_i. A fault there could only lead to a failed reconstruction or a failed check, never to a false identity.

**Reading.** Every number below is the log's (`review/clusterchk_1203.txt`, section 3).
- **CERT21F:**
  - target k^2*g^17*r2 (LUPROBE21B's choice: K_21 of dimension 82, parity 1);
  - 720379 columns, 438966 unknowns;
  - lifting from step 1000 to 24500; reconstruction found at 48089 s;
  - DEN 379038 bits, largest numerator 379362 bits, 359834 terms;
  - `maccert.py`'s exact check on all 720379 columns PASSED, then `RESULT: CERTIFICATE VERIFIED`;
  - `CERTIFICATE OK: 379038-bit DEN * (k^2*g^17*r2) = sum of 359834 terms ..; line univ, zero [], extra [], degree
    [21]; sha256 .. c1323f72..e628`.
  - The job COMPLETED in 14 h 17 (peak 470 GB, no requeue). So the hazard of M135's review (a requeue after
    VERIFIED restarts the lifting) did not arise.
- **REFCHK21** (35 min, 158 GB):
  - the same file sha256 c1323f72.. and system 0242d497..;
  - refcheck: 47 generators, +0 extra, line univ, zero [], 44 generators used, DEN 379038 bits, then `REFCHECK OK`,
    exit 0;
  - certcheck: `CERTIFICATE OK`, the same line, exit 0.
- **ILINE6:**
  - D = 19: K_19 = 0 in both parities (dim I_19 = 59212 / 59303).
  - D = 20, parity 0: dim I_20 = 95294; K_20 has dimension 7, the monomials s^20, k^2 s^18, .., k^12 s^8.
  - Target s^20: 8000 steps, DEN 117078 bits, 72916 terms; exact check on all 151704 columns PASSED; `CERTIFICATE
    OK .. line 1:1:1 .. degree [20]`, sha256 6050e62f..; the loop stopped there (D = 21 not run).
  - REFCHK2: the same sha256s, then `REFCHECK OK` (27 of 29 generators used) and `CERTIFICATE OK`, exit 0 each.
  - The line 1:1:1 is (a, b, g) = s (1, 1, 1), so (h0, g0, s0) = (-s, 2s, -s/2).
- **UNIVPURE7** (Singular through `univ_probe.py`):
  - D = 18, OK: K_18 = 0 on all 153 forms of degree 16 in (k, b, g); dim I_18 = 88909 (parity 0, 181548 monomials)
    and 89076 (parity 1, 181442 monomials). LUCERT18's elimination gives exactly the same numbers, parity by parity.
  - D = 19: `FAILED (timeout after 170000 s (killed))`. That is no answer: LUCERT19's K_19 = 0 keeps one engine.
  - One prime (2147483647) throughout.

**Grades.**
1. **Theorem B (`PROOF_B.md`) with A = 2, I = 0, C = 17, D = 21: ACCEPTED** (exact, computer-assisted). For every
   real (h0, g0) with g0 != 0, h0 = 0 included, every chi in J_17(h0, g0, 0) has nr2 = 0. The identity is
   DEN * kappa^2 g^17 r2 = sum of 359834 terms NUM_i m_i F_{j_i}; at kappa = 1, g^17 nr2 lies in the ideal of the 47
   selected stage-17 equations over Q.
   - Relative to M112's selected equations at cutoff M = 7: PROOF.md Sec. 1-2, two exporters, the truncation tested
     at one point (verdict 2). This is exactly the footing of E2 and E3 ([c7ef351f], proved).
   - Evidence: the certificate on the cluster, `../out/M120/LUPROBE21B/cert_D21_k_2_g_17_r2.cert`, 34.1 GB, sha256
     c1323f72033935881750a8d0c7b9750f6752e35bc7b0e14ebba6b60df6abe628, not in git. It passes both checkers, run by
     the job and again by REFCHK21. The logs are in git.
   - Nothing is missing for ACCEPTED. A derivation of the 47 polynomials from T and D (brief (c)) would remove the
     dependence on M112's formulas; that holds for every result of this lane.
2. **ILINE6: ACCEPTED** (exact). For every real s != 0, J_15(-s, 2s, -s/2) is empty. At kappa = 1, s^20 lies in the
   ideal of the 29 selected stage-15 equations with a kept, on (a, b, g) = s (1, 1, 1).
   - It implies ILINE7 (verdict 9; stage 17 on the same line), because a stage-17 jet truncates to a stage-15 jet.
   - Relative to M112's equations with a = -2 s0 kept, cutoff 6. The input is anchored as above.
   - The certificate is on the cluster (`../out/M120/ILINE6/D20/cert_D20_s_20.cert`, sha256 6050e62f..).
3. **UNIVPURE7:** K_18 = 0 for the universal stage-17 ideal is now found by two engines (M120's elimination and a
   Singular Groebner basis), with the same dim I_18 per parity. Still **CLAIM** (mod p, one prime). D = 19: no
   result.
4. The probe numbers of ILINE6 (K_19 = 0; K_20 in parity 0) stay **CLAIM** (one prime). Only the certificate is
   decisive.

**What it means.**
1. **[7be14893] can move to proved.**
   - [7be14893] gives L = 17 at every real (h0, g0) with g0 != 0. That is the statement of [97361f4f] (first target
     at finite stages) with a uniform stage, so [97361f4f] is proved as well.
   - Every assumption of [30948700] (Theorem 1, container form) is then proved: [97361f4f], [dc3f3ff7] and
     [cefabb8d]. Its conditional clause becomes unconditional: no field as in Theorem 1 has, at any crossing, data
     outside pi(E_T(R)). Every crossing has s0 != 0, and its data lie in pi(E_T(R)) cap D_ell.
   - The s0 = 0 piece (pi(E_A(R)) cap D_ell,0) x {0} of [4fdfb117] is empty for such fields. [30948700] now
     implies [4fdfb117].
   - [71997388] (AX) at finite stages: "Missing" keeps only (i), [f785685f].
   - [7f470209] (N_sigma): of the two gaps to exact named in its composed claim, the (ii-a) one ("an exact
     certificate (CERT21D)") is closed. The only non-exact finite input of Theorem 1 is now (AX)(i), and by
     [30948700] it is needed only on pi(E_T(R)) cap D_ell.
2. E2 and E3 ([c7ef351f]) become special cases of Theorem B. E1 ([1656a3b7], stage 15 on h0 = 0) is stronger than
   Theorem B on h0 = 0 and stands, as do E4 and MODELCERT. [f55883cb] (stage 10) stays open as stated; Theorem B
   does not decide stage 10.
3. ILINE6 is new evidence on [84837dc3] (the third line), not a new fact. [5be0037f] already has that ray at stage 10
   in M119's presentation (another engine), and stage 10 is stronger. ILINE6 is a third presentation that agrees.
4. Calibration (M135 REVIEW, Next steps 4; R5's table):
   - CERT21F's DEN is 0.863 bits per unknown. The universal certificates stay at 0.78-0.86 bits per unknown at
     degrees 17, 18 and 21, while the line certificates grow by about 0.2 per degree. So R5's estimate from lines,
     45000-53000 steps, was about twice the real number.
   - (num + den bits) / log2 p = 24465 steps; the reconstruction came at the first check after that, 24500.
   - Lifting took 1.82 s per step on node4901 (dense part 228714).
   - refcheck.py peaked at 4.6 times the file (158 GB for 34.1 GB), more than the 3 times assumed. Ask for 5 times
     the file for later universal certificates.

**Proposed graph text.**
- **[7be14893]**, status proved:
  - New evidence line: "[exact | ACCEPTED] Theorem B of `swarm/M120/PROOF_B.md` with A = 2, I = 0, C = 17:
    kappa^2 g^17 r2 lies in the kappa-homogenised ideal of the 47 selected stage-17 equations (b, g free;
    `swarm/M120/lane/raw_m7.json`, sha256 0242d497..), degree 21. At kappa = 1, g^17 nr2 lies in their ideal over Q,
    so nr2 = 0 at every jet over (h0, g0, 0) with g0 != 0, h0 = 0 included. 379038-bit DEN, 359834 terms, 44 of 47
    generators used.
  - Certificate: M135/CERT21F (job 31411073; CERT21D's lifting continued with M135's blocked code). On the cluster,
    `../out/M120/LUPROBE21B/cert_D21_k_2_g_17_r2.cert`, 34.1 GB, sha256 c1323f72..e628, not in git.
  - Checked by `maccert.py`'s exact check on all 720379 columns and `certcheck.py` in the job, and by
    `swarm/M120/review/refcheck.py` (FLINT) and `certcheck.py` in M120/REFCHK21 (job 31478324), exit 0 each.
  - Relative to M112's selected equations at cutoff 7, with two exporters (the footing of [c7ef351f]).
  - Requests: M120/LUPROBE21B, M120/CERT21D, M135/CERT21F, M120/REFCHK21. Files:
    `rounds/R15/cluster_out/M135_CERT21F/`, `rounds/R15/cluster_out/M120_REFCHK21/`,
    `rounds/R13/cluster_out/M120_EXPORTER2/`, `swarm/M120/review/clusterchk_1203.txt`. Verdicts:
    swarm/M120/REVIEW.md#Addendum 2026-12-03."
  - Remove "Missing".
  - Add to the CLAIM line P1-P5: "K_18 = 0 also by Singular (M120/UNIVPURE7: the same dim I_18 = 88909 / 89076 per
    parity; degree 19 timed out, no answer). So the universal pure degree 21 is minimal mod p (one prime)."
- **[97361f4f]:** proved. Its statement holds with L = 17 at every (h0, g0) with g0 != 0, by [7be14893]. Remove
  "Missing".
- **[30948700]:** all assumptions proved. Add a note: "Unconditionally, no field as in Theorem 1 has, at any
  crossing, data outside pi(E_T(R)) (cap D_ell); in particular s0 != 0 at every crossing."
- **[4fdfb117]:** a note: "Implied by [30948700] now that [97361f4f] is proved: the s0 = 0 piece is empty."
- **[71997388]:** Missing: only (i) [f785685f].
- **[7f470209]:** in the composed claim's note, the (ii-a) input is now exact ([7be14893] proved). The only
  non-exact input is (i) on pi(E_T(R)) cap D_ell (0ff527cf, d8c90967: the characteristic-0 lift).
- **[84837dc3]:** a note, [exact | ACCEPTED]: "The third line also at stage 15: s^20 in the ideal of the 29 stage-15
  equations with a kept on (a, b, g) = s (1, 1, 1) (`swarm/M120/lane/raw_i_m6.json`, sha256 ce2507bf..), degree 20,
  117078-bit DEN, 72916 terms. Requests: M120/ILINE6 (sha256 6050e62f..), M120/REFCHK2 (both checkers). Files:
  `rounds/R13/cluster_out/M120_ILINE6/`, `rounds/R13/cluster_out/M120_REFCHK2/`,
  `swarm/M120/review/restrict_i_m6.txt`. Verdicts: swarm/M120/REVIEW.md#Addendum 2026-12-03. Weaker than
  [5be0037f]'s stage 10 on this ray."

**Important.**
1. [7be14893] moves to proved, and with it [97361f4f]; [30948700] becomes unconditional (above). No accepted fact
   is contradicted.
2. **`PROOF_B.md` still says "CONDITIONAL .. This is not a proof".** Before it is cited as the proof of
   [7be14893], its status lines need a dated update (whoever edits M120's files; the referee does not), for
   example:
   - "Status on 3 Dec: proved. CERT21F (job 31411073) printed `CERTIFICATE OK: 379038-bit DEN * (k^2*g^17*r2) = sum
     of 359834 terms NUM * m * F_j; line univ, zero [], extra [], degree [21]; sha256 of the file
     c1323f72033935881750a8d0c7b9750f6752e35bc7b0e14ebba6b60df6abe628`.
   - So A = 2, I = 0, C = 17, D = 21, n = 379038, N = 359834. The file is `../out/M120/LUPROBE21B/cert_D21_k_2_g_17_r2.cert`
     (34.1 GB).
   - The referee's check: REFCHK21 (job 31478324), REFCHECK OK and CERTIFICATE OK; `swarm/M120/REVIEW.md`,
     addendum 2026-12-03."
   - Also: "CERT21B writes into" becomes "CERT21F wrote into"; "Expect 2-10 GB" becomes 34.1 GB.
3. **Keep the certificate file** `../out/M120/LUPROBE21B/cert_D21_k_2_g_17_r2.cert` (34.1 GB) when the LU directory
   `work_cert_D21_k_2_g_17_r2/` is removed.
   - It is the only copy of the evidence. A rebuild needs a new LU (CERT21D's) and about 15 h of lifting; with the
     same pivot columns it should be bit-identical, as the rebuilds of verdict 7 were.
   - The same applies to ILINE6's, ILINE7's and MODELCERT's files.
   - If the cluster scratch is purged by age, keep a compressed copy somewhere durable.

**Next steps.**
1. The graph merge: the texts above.
2. The M135 tooling lane (already decided). Add: request about 5 times the file's size for refcheck.py.
3. Optional, cheap: rerun `sysgen7.py 7` bit for bit once 6 GB are free (4 min), or as a 10-minute cluster job.
   Then raw_m7.json has the same record as the line files. Likewise `sysgen7.py 6 a=free` (about 72 s, over 1 GB)
   for raw_i_m6.json.
4. (i) is now the only finite input of Theorem 1 without an exact proof, and only on pi(E_T(R)) cap D_ell.
   - M138 (paused) measures M60's stage-11 cores, whose lines need pure degree 36.
   - M120's (i) systems in M112's presentation are another option: stage 15 or 17 with a = -2 s0 kept
     (`raw_i_m6.json`: 29 equations, parameters a, b, g). Their lines need pure degree only 18-20 (E7, E8, ILINE7,
     ILINE6).
   - A universal identity there with a target kappa^x a^y g^z would be the CERT21F of (i). Such a target has no b,
     and it is non-zero on D_ell cap {s0 != 0}, h0 = 0 included.
   - Degrees are not comparable across presentations; matrix sizes are. M138's universal even block at D = 36 (0.76
     M columns) is about CERT21F's size (0.72 M).
   - So price the universal (i) probe on `raw_i_m6.json` with `luprobe.py univ D .. --mult 1 --sizes` at D = 21-24
     (a few GB on the workstation). Do this beside M138's WSCAN, before choosing a route for an exact (i).
