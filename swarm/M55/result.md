Last updated 2026-11-19 19:49 by M55 (Claude Opus 5.5)

# M55 result: (AX0)(ii) at the simple zero, stage 10, over Q

Brief: `MISSION.md`. Statement, proof and evidence map: `theorem.md`. Lab notebook: `NOTES.md`. Cluster request:
`cluster/README.md`.

## Status: complete (19 Nov 19:45)

**(AX0)(ii) at stage 10 holds for every complex h, exact over Q and computer-assisted, not refereed.**
For a stage-10 jet of X29's model with second jet (0, h, 1, h, -h) (s = 0) and g_1 != 0:
alpha_y = alpha_z = 0, [x^1] varsigma = 0, d_x^3 u_y(0) = d_x^3 u_z(0) = 0.

- h != 0: an exact reduction over Q[h], then a chain of four one-parameter certificates, k3v3 -> k4v4 -> k3v1 -> k4v2.
  Link 1 is the cluster request L1CERT: two certificates, each checked by flint and by Singular, with gcd h^13 over Q.
  Links 2-4 are local.
- h = 0: five point certificates at stage 9.

Before this lane the statement was a CLAIM (mod 65521 and 32003). Theorem A0 still needs (AX0)(i), which is not
covered here.

## Results

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | Exact export over Q[h] of (AX0)(ii), stage 10 (M34's exporter path): 47 equations in 12 unknowns, guard h. All 102 pivots and contents are const * h^k. | exact. K57: equals M34's ORIGINAL `ax0_par.py` mod 65521 and 65519 in every polynomial (equations as sets, gM, guard, five targets). Mod 32003 (other pivot path, 52 equations) gM, guard and targets are equal, and so are the localised ideals at 3 random h0. | `ax0_q.py`, `m34_orig.py`, `k57_check.py`, `runs/m1q_L10.json.xz`, `runs/k57_*.txt`, `runs/targets_m1.txt` |
| 2 | The five targets lie in the ideal of k3v1, k3v3, k4v2, k4v4 (explicit formulas). | exact; formulas checked against the export, with a negative control | `theorem.md` A2, `targets_m1.py`, `runs/targets_m1.txt` |
| 3 | Link 1, k3v3 = 0 for h != 0. Square system 5460. degasc: deg D 1001 = h^13 (824h^2 - 21)(35978h^2 - 25) Q2^2 P4 P12 P964, 1385112 rationals (3.1 GB), content sha256 47e87056b560d3a8c8315b1ba94b8c8524e4e451d0c170d71e8849e847aa4436. rev: deg D 1100 = h^14 P4 P6 P6' P22 P1048, 1895554 rationals (4.4 GB), content sha256 97e0d85eaadf9235c27a792f4deda9db0a7e3ea3e93a9acf3cca42201448c804. | exact (cluster L1CERT, 19 Nov). Both certificates IDENTITY VERIFIED by `cert_line.py verify` (flint, controls detected) and `verify2_sing.py` (Singular: REMAINDER_TERMS 0). gcd over Q = h^13. Agrees with the one-prime gate. | `rounds/R8/cluster_out/M55_L1CERT/`, `rounds/R8/JOBS.md` (M55/L1CERT), `theorem.md` A3; certificates on the cluster |
| 4 | Links 2-4 (k4v4, k3v1, k4v2) for all h != 0; after k3v3 = 0 everything collapses (point lifts 7131 -> 2-193 terms). | exact: gcd h^4 (L2 nat + L2c nat), h, h^3; flint + Singular, controls; line files checked by independent code | `runs/L2*`, `L3*`, `L4*`, `runs/local_checks.txt` (flint, gcd, lines_check), `runs/verify2_local.txt` (Singular) |
| 5 | h = 0 (stage 9, hence stage 10): E_0 = 4 k3v3 (1 - 8 k3v3). The branch k3v3 = 1/8 is empty; then k4v4, k3v1, k3v2, k4v2 = 0. | exact: five point certificates (D = 1), flint + Singular | `runs/H0*`, `runs/h0q_L9.json`, `runs/local_checks.txt`, `runs/verify2_local.txt` |
| 6 | **(AX0)(ii) at stage 10 for every complex h** (rows 1-5) | exact over Q, computer-assisted; not refereed | `theorem.md` |
| 7 | Second engine (M35's adapted variables): the base ideal and the five targets give unit ideals at h = 3. | CLAIM (mod 65521 and 65519, one slice) | `runs/second_engine_h3.txt` |

Q2 = 2323638922449785277173096 h^2 + 50981803122257672311125. Pd and Pd' are irreducible of degree d.

## Tools

- `cert_line.py` in membership form (D(t) c = sum C_i F_i), with a lean series inverse. `pp_task.py` is a
  restart-safe per-prime array task (series and per-prime reconstruction). Also `supp_root.py`, `lines_check.py`,
  `targets_m1.py`, and `verify2_sing.py` writing cofactors in chunks of 20000 terms.
- `recon_fast.py`: CRT (Garner in numpy) and rational reconstruction with a common denominator, then a check at one
  more prime. The orchestrator rewrote its reconstruction loop twice during the cluster run:
  - first 9cadf2e, a cap on the growth of L, which did not prevent the out-of-memory failures;
  - then 6d753af, entry by entry instead of recomputing X*L mod M over all entries at every new denominator;
  - then 9bbeec4: candidates must match the check prime before they are used or enter L, and a second pass retries the
    open entries with the final L.
  The file in git is the version that ran. Its header line and doc string predate the rewrite; the comment block in
  the code describes the final loop. The final version reproduces M53's refereed largest certificate (content sha256
  74f4674a...c079), now from 28 primes. The reconstruction needs no trust: both link-1 certificates were checked
  exactly afterwards by two independently written programs.
- `cert_line.py gcd` prints its RESULT line before the (slow, informational) factorisations of D.

## What failed

- The reconstruction of link 1 failed six times on the cluster before it worked (`rounds/R8/JOBS.md`, 13:41-18:54):
  - order rev ran out of memory at 48 GB, then twice at 128 GB (the second time with the L cap);
  - order rev was cancelled at 500 GB with 153 GB RSS and rising;
  - order degasc timed out after 4 h at 48 GB;
  - order degasc, with the first per-entry version, answered MORE PRIMES NEEDED.
  The cause of the first five was the original loop of `recon_fast.py`, written by this lane, which recomputed X*L mod
  M over 1.4-1.9 million 7409-bit entries at every new denominator. Its local validation on M53's link (29549
  coefficients) was too small to expose this. In the sixth, the true common denominator (5521 bits; numerator plus
  denominator up to 10304 bits against a 7409-bit modulus) was complete only late in the pass. The 34515 entries met
  before that could not be reconstructed: 13424 failed, and 21091 wrong candidates were caught by the check prime.
  The second pass fixed it with the same 240 primes (16 and 21 min, 12.6 and 17.5 GB). The lesson is in KNOWLEDGE
  K65.
- The degree-ascending column orders probed at the gate (degasc, degasc_lex, degasc_rev) share the factor
  h^2 + 606588202 mod 2147483629, which is the reduction of Q2, so none of their pairs works. The pair degasc + rev
  was chosen because rev does not contain it. The gate predicted the gcd h^13, and over Q it is h^13.

## Open ends

- Referee: the whole of `theorem.md`. The link-1 certificates are on the cluster (`out/M55/L1CERT/`) for a re-check;
  the checks take minutes.
- (AX0)(i) (s = 0 forced; two or three parameters) stays mod p and is not covered by this tool. Theorem A0 needs it.
- The per-task logs of the L1CERT array and the certificates' `stats` dictionaries were not copied back. The recon logs
  give the counts (240 primes per order, none dropped), so nothing depends on them.

## Pending cluster requests

None. L1CERT is answered: the jobs and outcomes are the M55/L1CERT rows of `rounds/R8/JOBS.md`, and the logs are in
`rounds/R8/cluster_out/M55_L1CERT/`.
