Last updated 2026-11-19 19:36 by M59 (Claude Opus 5.5)

# M59 result: (AX0_2)(i) at stage 10, exact over Q for all complex (h, s) with h s != 0

Brief: `MISSION.md` (corrected by `PRIOR_ART.md`). Statements and proofs: `theorem.md`. Lab notebook: `NOTES.md`.

## Status

Done. The brief's goal is reached: (AX0_2)(i) at stage 10 is exact over Q for ALL complex (h, s) with h s != 0
(`theorem.md` Theorem 2; unrefereed), the complex version (not only real (h, s)). With M53's refereed part (ii) the
computational hypothesis (AX0_2) of Theorem A0^(2) is exact at stage 10. Everything ran locally (no cluster request;
none pending); `rerun.sh` regenerates every file (content hashes in `runs/manifest.json`).

## Results

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | **Theorem 2**: for every complex (h, s) with h s != 0 there is no stage-10 jet with second jet (0, h, 1, h, 2s - h), g_1 = 0, g_2 != 0 ((AX0_2)(i) at stage 10). With M53 Theorem 2 ((ii), refereed) the finite hypothesis of Theorem A0^(2) is exact at stage 10 | **exact**, unrefereed: three bivariate certificates over Q[h, s] (degasc_rev, degasc_r1, degasc_r3), each verified by flint and by an independently written Singular checker, faults caught; C7 closed by six one-parameter certificates (two per component, flint + Singular, gcds over Q = guards only); Lemma C: exact local intersection bounds (two independent checkers) attained by the modular resultant data at three primes | `theorem.md` Sec. 1-5 |
| 2 | **Theorem 1**: off h s C7 A = 0 (A = A_223 * quartic * two cubics, explicit) there is no jet | exact (one certificate) | `theorem.md` Sec. 2, 5 |
| 3 | Export over Q[h, s] = M53's path with s symbolic; equal mod 65521 and 32003 to the output of M34's ORIGINAL ax0_par.py run verbatim (all 45 equations, g_M, guards); second engine (M35 adapted variables via M34's original ax0_adapted.py): unit ideal at (3, 2), (-5, 7), not at (3, 0) | K57: exact export vs original script at two primes; second engine CLAIM-level at two points | `export_check.py`, `control/`, `runs/export_check_original.txt`, `runs/k57_slices.txt` |
| 4 | C7 closure: lines 3h = 4s (gcd t^11), 4h + 3s = 0 (gcd t^12), quintic (degasc_rev + degdesc, gcd t^18 (t^2+1)^3 (16t^2+1)^11); non-real points (+-i/2, -+i/3) also by a point certificate over Q(i) | exact | `runs/c7_gcd.txt`, `pointcert59.py`, `runs/pointcert_q5_i.txt` |
| 5 | Lemma C data: origin 1719 (MV 1713 + 6 at the face root 64/15), s = 0 points 36 (22 simple + 7 at each of (+-i, 0)), [0:1:0] 12018 (MV 12010 + 6 + 2 at the exchanged-chart root 320/113) | exact, two checkers; both reproduce M57's refereed numbers on M57's D's | `lemmac59.py`, `lemmac59_check2.py`, `runs/lemmac59*.txt`, `runs/m57_regression.txt` |
| 6 | K64: the prior art's "stage-9 exceptional curve" (degree-200 factor shared by stage-9 D's) is an order artefact: msolve finds no stage-9 (nor stage-10) solution with g_M s != 0 on two random lines, and dropping any one stage-10 equation changes nothing; there is no stage-(L-1) positive control for this statement | measured (msolve mod 2147483587) | `control/elim9_msolve.py`, `control/drop_probe.txt` |
| 7 | Tools: `biv59.py` (M57's engine, 2.4x faster: Pade only for unknowns non-zero on the horizontal line, int64 combination); `recon59.py` (streaming, reduced fractions, validated ratrec, LLL post-pass for the numerators' extra common denominator: r1 from 47 primes); `verify59_flint.py` / `verify59_sing.py` (one x-monomial at a time; 2-3 min, < 0.7 GB for 1.6e6 coefficients); `recon_line59.py` (memory-lean drop-in for cert_line recon, same hash); `lemmac59*.py`, `closure59.py` (third curve with non-constant h-leading coefficient) | tools | as named |

## Measured

| order | D = c h^a s^b C7-factors D'': D'' total (deg_h) | numerators: unknowns, terms | max bits | primes | s / prime (3 workers) |
|---|---|---|---|---|---|
| degasc_rev | h^8 s^4, (1,1,1); 233 (233) | 157, 1,561,254 | 1013 | 60 (enough: 52 failed, 60 passed without LLL) | 73 alone, about 140 with 3 workers on 2 physical cores |
| degasc_r1 | h^8 s^5, (2,2,1); 225 (225) | 165, 1,569,349 | 1004 | 47 (with the LLL post-pass) | similar |
| degasc_r3 | h^10 s^4, (3,2,1); 252 (250) | 179, 2,128,056 | 1058 | 52 (with the LLL post-pass) | about 1.2x |

Checks: flint 46-100 s, Singular 114-143 s (< 0.5 GB) per certificate. Lemma C: exact data 2 s (lemmac59) / 12 s
(check2); modular closure 20 s per prime. C7: six line certificates (27k-561k coefficients; the quintic degdesc one
needed the lean recon). Total compute about 6 core-h (hyperthreads) in about 3.5 h wall.

## What failed or was corrected

- recon: (a) LLL on D alone gives D's common denominator only (450 bits); the numerators need an extra factor (the
  integer content of D, about 410 bits): 70 % of the numerator coefficients failed until per-value ratrec or LLL on
  failing values was added; (b) an unvalidated ratrec of a value whose true num + den exceed the modulus returns a
  spurious fraction (|num|, den ~ sqrt(M)); multiplying the common denominator by it blew it up to 4.3e6 bits: each
  ratrec now needs 64 bits of slack and agreement at the check prime.
- The Lemma C exchanged chart (edges with normal (k, 1)) needs the branch constant 1/tau, not tau (bug found by the
  crash of the smooth-branch assertion, fixed in both checkers).
- Singular's local standard basis (ds) over Q(i) with 1000-bit coefficients did not finish in minutes; the special
  points (+-i, 0) use Fulton's multiplicity bound with a common tangent instead (m = 3, 2, +1).
- cert_line's recon would need about 4 GB for the quintic degdesc certificate (561k values x 200 primes as Python
  ints): replaced by `recon_line59.py`.
- The Singular eliminant for K64 timed out (3600 s under contention); msolve did the eliminations in 4 s.

## Open ends

- Referee: Theorems 1, 2 and Lemma C (`theorem.md`). The certificates (0.4-0.5 GB each, the six C7 ones 4-210 MB)
  are in `work/` (git-ignored) while it exists; `rerun.sh` regenerates them (deterministic; hashes in
  `runs/manifest.json`, C7 hashes in theorem.md Sec. 3). The D blocks are committed (`runs/D_<order>.txt.xz`).
- The classical inputs of Lemma C are (F1), (F2), (M), (N) (M57, refereed), (M') (Fulton), (L) and (B) (proved in
  theorem.md 4.1), (X) (variable exchange).
- (AX0_2) at stage 9 for part (i): msolve finds no solution with g_M s != 0 on two random lines at stage 9 (mod p);
  whether stage 9 suffices for (i) on the whole plane is open (not needed).
- h = 0 (outside Theorem A0^(2)) is not covered.

## Proposed KNOWLEDGE entry

    ### K-new. Bivariate certificates at twice M57's size: reconstruction and closure pitfalls
    - Lesson: (AX0_2)(i) (two parameters, 422 x 422 pivot systems, 1.6e6 numerator coefficients per order) went
      through M57's method in one lane (about 5 h on 2 physical cores).  What mattered:
      - Engine: Pade only on the unknowns that are non-zero on the horizontal line, int64 combinations: 73 s / prime.
      - Reconstruction: the numerators' common denominator is D's times D's integer content (about 400 bits): do not
        trust a multiplier from D alone; validate every rational reconstruction (64 bits of slack and a check prime)
        before it enlarges the common denominator; LLL on 30 failing values finds the missing factor (r1: 47 primes
        instead of about 64).
      - Lemma C: shared points on the axis s = 0 can be singular (m = 3, 2) with a common tangent: Fulton's bound
        m m' + 1; exchanged-chart face roots (normal (k, 1)) use c = 1/tau; the third curve may have a non-constant
        h-leading coefficient (keep formal degrees in Res_h, skip its zeros).
      - Shared curves of an order family (C7 here, a degree-199 factor at stage 9) are artefacts, not exceptional
        sets: check with an elimination (msolve, seconds) before using them as K64 controls.
    - Scope: M59 (AX0_2)(i) stage 10; M57's tools.
    - Evidence: exact (M59 theorem.md; unrefereed).
