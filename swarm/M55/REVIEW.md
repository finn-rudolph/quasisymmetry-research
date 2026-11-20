Last updated 2026-11-19 20:13 by the referee of M55 (Claude Opus 5.5)

# M55 review (round 8): (AX0)(ii) at stage 10, exact over Q for every complex h

What I read: MISSION.md, result.md, theorem.md, NOTES.md, `cluster/README.md`, `cluster/l1cert.py`; line by line
`cert_line.py` (load, struct, load_struct, recon, verify, gcd), `verify2_sing.py`, `recon_fast.py`, `pp_task.py`,
`singrun.py`, `ax0_q.py` (diffed against M34's `ax0_par.py`), M34's `parelim.py` and X13's `constant_eliminate`,
`mkline_mem.py`, `lines_check.py`, `targets_m1.py`, `k57_check.py`, `m34_orig.py`, `nonvacuous.py`,
`ms_sing_check.py`, `run_all.sh`, `chain_link.sh`; the eight logs in `rounds/R8/cluster_out/M55_L1CERT/`; the M55 rows
of `rounds/R8/JOBS.md`; STATUS rows (AX0)(ii), Theorem A0; K40, K57, K64, K65, K69; M34 `theorem.md` Sec. 3-4;
M53 `REVIEW.md`.

How I checked: on a copy of HEAD (`git archive`) in my scratch directory, with my own stand-in for `swarm/sw run`
(cores 4-7, `ulimit -v` 3 GB; no run above 0.5 GB). My scripts are in
`.../scratchpad/ref_M55/scripts/` of this session (not in git; the full path is in my report to the orchestrator):
- `ref_k57.py`: own parser of M34's msolve files, compared with the exact export reduced mod p;
- `ref_evalcert.py` (sha256 e0ec4cba17dd190d4c6610afad62097a1d4397370278a547ba17b08be6e41a0d), pure standard library:
  - `eval`: streams a certificate through mmap and recomputes its content sha256 from the bytes. It rebuilds the rows
    from the EXPORT through the certificate's labels (not from the line file), and evaluates
    D(t) rhs - sum C_i F_i at random points modulo fresh random 62-bit primes. Controls: a cofactor coefficient +1,
    D + t^k, two rows swapped;
  - `gcd`: exact. If v = min ord_t D_i, D_1 and D_2 are monic, and deg gcd(D_1 mod p, D_2 mod p) = v for one prime p
    not dividing a denominator, then gcd_Q = t^v (Gauss: the monic gcd over Q lies in Z_(p)[t]).

## Verdicts

1. **Export over Q[h] (A1).** Statement: for h != 0, every stage-10 jet with s = 0, g_1 != 0 gives a common zero of
   E_0..E_46 in 12 unknowns with gM != 0; gM and each target are non-zero rational multiples of powers of h times the
   original g_1 and targets. **ACCEPTED.**
   - Logic: `lin_eliminate` uses only pivots c in Q[h] (x = -r/c, x not in r); numerators are kept, powers of c are
     stripped and contents divided out. All 102 raw pivots/contents are single monomials c h^k (`targets_m1.py` (1),
     rerun). This is the direction the proof needs.
   - Rerun: `ax0_q.py --stage 10 --M 1 --h sym --s 0 --elim 1 --prime 0` (25 s) gives a byte-identical export (sha256
     of the uncompressed file dec0ae00..., the `export_sha256` recorded in every line file).
   - K57, own code: I ran M34's ORIGINAL `ax0_par.py` (sha256 607e3d2c...) at 65521 and 65519. In both, the 47 base
     rows are set-equal up to scalars, and gM, the guard row (T5 h - 1) and all five targets are exactly equal.
2. **Targets (A2).** The five targets vanish when k3v1 = k3v3 = k4v2 = k4v4 = 0. **ACCEPTED.** Rerun of
   `targets_m1.py`; own sympy read-off of the export reproduces every formula of theorem.md A2.
3. **Link 1 (k3v3 = 0 for h != 0).** Two certificates D(h) k3v3 = sum C_i F_i over Q[h, x]: degasc (deg D 1001) and
   rev (deg D 1100), gcd h^13. **ACCEPTED (conditional)**: accepted on the code and the cluster logs. The condition is
   my third check on the cluster (Open ends), which is pending.
   - Both checkers check the full identity including D and rhs, and are independent of the reconstruction:
     - every step of `l1cert.py` is a separate process; the checkers read only the certificate JSON and the git line
       file;
     - `recon_fast.py` imports `cert_line`, not the other way round;
     - `verify2_sing.py` shares no code with `cert_line.py` (own parser, integer scaling, Singular arithmetic). So a
       misparse in `cert_line.load_system`, which is shared by recon and the flint check, would be caught by verify2.
   - Neither checker changed after 13:20 (git log), so HEAD is what ran at 19:16-19:31. The orchestrator's three
     rewrites of `recon_fast.py` cannot affect them.
   - The logs are consistent with each other and with the gate:
     - the flint log prints the content sha256 recomputed from the loaded file (47e87056..., 97e0d85e...) and passed
       the system-hash assertion;
     - the Singular log reports COFACTOR_TERMS 1384110 / 1894453, which equal the recon counts, and REMAINDER_TERMS 0;
     - the degrees and factor degrees in `gcd.out` add up to 1001 and 1100;
     - Q2 reduces mod 2147483629 to h^2 + 606588202 (I recomputed this), the double factor of the gate.
   - Controls: the flint +1/7 control is a liveness test (it perturbs a cofactor, not the rows). verify2 ran no fault
     control on link 1 (its fault controls are local, on small certificates).
4. **Links 2-4.** k4v4 = 0 (L2 nat + L2c nat, gcd h^4), k3v1 = 0 (D = h), k4v2 = 0 (D = h^3). **ACCEPTED.**
   - `chain_link.sh` from the committed supports reproduced every content hash. flint and Singular VERIFIED, controls
     detected.
   - `ref_evalcert.py eval` holds on all 8 certificates; all controls fail as they should.
   - Own exact gcd: t^4, t^1, t^3. For L2 nat + L2 rev the gcd has degree 20, as documented (same D: hence L2c).
   - `lines_check.py` rerun: all line files are set-equal to the export.
5. **h = 0 (Part B).** E_0 = -4 k3v3 (8 k3v3 - 1); the branch 1/8 is empty (H0a); with k3v3 = 0, k4v4 = 0 (H0b), and
   then k3v1, k3v2, k4v2 = 0. **ACCEPTED.**
   - The export reruns are byte-identical; the H0a-H0e hashes reproduce (H0a by `pp_task` + `recon_fast`, 80 primes);
     flint, Singular and my eval hold on all 9 certificates.
   - New here: K57 for the h = 0 exports, which the lane had not done. The stage-9 export matches M34's original at
     65521 and 65519, the stage-10 one at 65521.
   - The truncation step is verified, not only argued: all 48 stage-9 equations are among the 72 stage-10 equations
     (same named coordinates, up to scalars), and gM and the five targets are identical. So the point certificates
     apply verbatim at stage 10.
6. **Theorem ((AX0)(ii) at stage 10, every complex h).** **ACCEPTED (conditional, as item 3), computer-assisted.**
   - The chain proves exactly the stated theorem:
     - the guard row T2 gM - 1 encodes g_1 != 0 (for h != 0, gM = c h^k g_1), and the link-1 certificates use it
       (cofactor 43 is non-zero);
     - each link holds pointwise at fixed h != 0, and the gcd over Q is the gcd over C;
     - using only 43 rows in link 1 is sound;
     - the five targets are exactly M34's (AX0)(ii), given s = 0.
   - Real jets are a special case of the complex statement.
   - Trust base: X29's exporter with M34's driver (one engine; the second engine agrees only on slices mod p),
     python-flint, Singular.
   - Scope: part (ii) only. Theorem A0 still needs (AX0)(i), which is mod p.
7. **Second engine (M35 adapted variables), slice h = 3 mod 65521/65519.** **CLAIM** (as the lane says). I reran it at
   h = -2/3 mod 65521 (M34's `ax0_adapted.py --L 10 --M 1`, own msolve-to-Singular converter): the base is not unit
   (dim 5), and all five targets give the unit ideal.
8. **Measurements** (the gate, order probes, the recon failures, M53's hash reproduced from 28 primes). Measured; I did
   not rerun them. They carry nothing: every candidate is checked exactly.

Reruns took about 10 min in all (the export 25 s; five runs of M34's original, under 30 s each; links 2-4 and h = 0 regenerated in 7 min;
eval and gcd checks under 1 s each). A Singular std over Q of the h = 0 stage-9 system gave no answer in 7 min; I
stopped it (it is not needed).

## Errors and overstatements

1. theorem.md, evidence map (A3, link 1): "`out/M55/L1CERT/<order>/L1.<order>.cert.json`". `l1cert.py` writes
   `$L1CERT_OUT/L1.<order>.cert.json`; only the pp files are in `<order>/`. Fix the path (the orchestrator knows
   `L1CERT_OUT`).
2. theorem.md, Hypotheses (2): "checked twice ... with negative controls". For link 1 only the flint check ran a
   control on the cluster. Say: "Singular fault controls on local certificates only".
3. theorem.md A1 / result.md row 1: K57 covers the h-symbolic export only. Part B uses separate h = 0 exports, which
   were not compared with M34's original. This is closed in verdict 5 (no change of result); add the sentence.
4. `recon_fast.py`: its first line ("11:12 by M55") and its doc string predate the orchestrator's rewrite
   (`rules/COMMON.md`). result.md says so, but the file should carry the update line.
5. Tool: `verify2_sing.py` and `cert_line.py gcd` print no content hash of what they checked. Their cluster logs are
   tied to the certificate only by path and counts (K65 update below).

No mathematical error found.

## STATUS changes (`rounds/R8/STATUS.md`)

- Replace the row "(AX0)(ii) simple zero" by:
  `| (AX0)(ii) simple zero | every complex h, stage 10 (M55 theorem; refereed: ACCEPTED (conditional: the referee's third check of link 1 on the cluster is pending), computer-assisted): h != 0 by an exact reduction over Q[h] (M34's exporter path, K57 at 65521 and 65519) and a chain of four one-parameter certificates k3v3 -> k4v4 -> k3v1 -> k4v2 (link 1 on the cluster: two column orders, deg D 1001 / 1100, gcd h^13, each certificate checked by flint and by Singular; links 2-4 local: gcd h^4, h, h^3); h = 0 by five point certificates. System = X29's exporter with M34's driver | h symbolic, stage 10, two primes (M34); stage 9 is NOT enough (1554 exceptional h at 32003); second engine (M35 adapted variables) agrees on the slices h = 3 (65521, 65519) and h = -2/3 (65521) | none |`
- Theorem A0 row, Status cell: `proved in outline; of its hypothesis (AX0) at stage 10, part (ii) is exact over Q for every complex h (M55, refereed); part (i) is mod p only (row (AX0)(i))`.
- Open questions, Q3 (line 60): replace "(ii) mod p all h;" by "(ii) exact over Q for every complex h (M55, refereed);".
- When the addendum below reports the expected output, drop "(conditional: ...)" from the first row.

## KNOWLEDGE entries

- K65, update (M55 referee, 19 Nov):
  - A third check of a cluster-sized certificate needs no cluster-sized tool. Stream the JSON (mmap and a regex), and
    recompute the content sha256 from the bytes. Rebuild the rows from the export through the certificate's labels,
    not from the line file. Then evaluate D rhs - sum C_i F_i at random points modulo fresh 62-bit primes. In pure
    Python this takes about 1.5 min per million coefficients of 10^4 bits.
  - The gcd needs no factorisation. With D_1, D_2 monic, gcd_Q = t^v exactly when v = min ord_t D_i and
    deg gcd(D_1 mod p, D_2 mod p) = v for one prime p that divides no denominator (Gauss's lemma). The arithmetic takes
    seconds at degree 1100.
  - Make every check print the content hash of the file it read (L1CERT's verify2 and gcd logs do not).
  - Source: `swarm/M55/REVIEW.md`.
- K57, update (M55 referee, 19 Nov):
  - Every export a statement uses needs its own comparison with the original script, including fixed-parameter
    exports such as h = 0. M55 compared only the h-symbolic one; the h = 0 comparison took 1 min.
  - When a stage-(L-1) system stands in for stage L, check that its equations are a subset of the stage-L ones
    (by variable name). Then the certificates apply verbatim at stage L.

## Open ends

- **Cluster check requested (referee of M55; one job, 1 core, 16 GB, 1 h).**
  - First copy my script into git, e.g. as `swarm/M55/referee/ref_evalcert.py` (sha256 e0ec4cba...; source path
    above; standard library only, Python >= 3.8), and pull it on the cluster. From the checkout root, with O = the
    `L1CERT_OUT` of the L1CERT jobs:

        python -I swarm/M55/referee/ref_evalcert.py eval $O/L1.degasc.cert.json swarm/M55/runs/m1q_L10.json.xz --rhs k3v3
        python -I swarm/M55/referee/ref_evalcert.py eval $O/L1.rev.cert.json    swarm/M55/runs/m1q_L10.json.xz --rhs k3v3
        python -I swarm/M55/referee/ref_evalcert.py gcd  $O/L1.degasc.cert.json $O/L1.rev.cert.json

  - Expected time: about 3 min per eval (4.3 s per 50k coefficients of 10^4 bits, measured), plus reading 7.5 GB.
  - Expected output:
    - each eval prints "export sha256 (uncompressed) dec0ae00b2bd50f4f40a019335c6056dc0899c001133c178a5eb27319355b6db"
      and "content sha256 recomputed from the bytes: X (stored: X)", with X = 47e87056...4aa4436 (degasc) and
      97e0d85e...448c804 (rev);
    - "streamed 2819 cofactor entries, 1384110 coefficients, 16 cofactors" (degasc), and 3510 entries, 1894453
      coefficients, 16 cofactors (rev);
    - four lines "residual ZERO" with all three controls "FAILED", then "REF RESULT (eval): IDENTITY HOLDS at 4
      (prime, point) pairs ... controls detected: True";
    - gcd: ord_t D 13 (degasc) and 14 (rev), deg gcd mod p = 13 at both primes, "REF RESULT (gcd): gcd over Q = t^13
      EXACTLY".
  - Return the stdout to `rounds/R8/cluster_out/M55_REFCHECK/` and append it to this file as an addendum. If the
    output matches, the conditions in verdicts 3 and 6 are met (ACCEPTED). Anything else (a residual NON-ZERO, another
    hash or count, a control that "passed(!)") sends link 1 back to CLAIM until it is explained.
- Lane text: errors 1-4 (path, controls sentence, K57 for h = 0, recon_fast header).
- Theorem A0 needs (AX0)(i) over Q (two or three parameters; not covered by the one-parameter line tool).

## Addendum (2026-11-19 20:30, orchestrator): the referee's cluster check M55-REFCHECK

Job 29709704 (1 core, 16 GB, 3 min 54 s) ran `swarm/M55/referee/ref_evalcert.py` (sha256 e0ec4cba..., pulled into the
cluster checkout at 724aac4) on the two link-1 certificates; stdout in
`rounds/R8/cluster_out/M55_REFCHECK/refcheck.out`. Every expected line above is met:
- export sha256 (uncompressed) dec0ae00b2bd50f4f40a019335c6056dc0899c001133c178a5eb27319355b6db for both evals;
- content sha256 recomputed from the bytes = stored: 47e87056...4aa4436 (degasc), 97e0d85e...448c804 (rev);
- streamed 2819 cofactor entries, 1384110 coefficients, 16 cofactors (degasc); 3510, 1894453, 16 (rev);
- four "residual ZERO" per certificate (two fresh 62-bit primes x two points each), every control (cofactor + 1,
  D + t^500 resp. t^550, two rows swapped) FAILED; "REF RESULT (eval): IDENTITY HOLDS ... controls detected: True"
  for both;
- gcd: ord_t D 13 (degasc) and 14 (rev), exact, both monic; deg gcd mod p = 13 at two primes; "REF RESULT (gcd): gcd
  over Q = t^13 EXACTLY".
So the conditions of verdicts 3 and 6 are met: link 1 and the theorem are ACCEPTED (exact, computer-assisted), and
"(conditional: ...)" is dropped from STATUS row (AX0)(ii).
