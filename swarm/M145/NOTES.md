STATUS 22:20 | now: final read of hierarchy.md, result.md written | since last: hierarchy.md (243 lines, eqs (1)-(17)) + checker aligned (ALL PASS, 18 s; 4 neg controls fail as stated); genuine rows free of c_5; eight rows <=> four on D-invariant S | next: sync, final check, end

# M145 notes

## Plan (21:58)

- Text `hierarchy.md` (<= ~250 lines), equations numbered (E1)...; checker `hierarchy_check.py` (rewrite of
  brief/tube5f.py) whose steps print the equation labels.
- New beyond the brief's first test:
  - transport identity (X60 (7)) checked at fibre degrees 1, 2, 3, both on the engine's own series and on the file
    rows (R from C3/L4_H/L5_H, S from L4_W11/L5_W12/L5_W21) -> exact certificate of the genuine-row reduction;
  - by hand: deg-m part of (7) given level m+1 is  D S_m = [F_1, R_{m+1}]; kernel of [F_1, .] on degree m is
    C F_1^m (needs K Kb != 0). Hence R_2 = C3 F_1^2/(2K^2Kb^2), R_3 = (H03/K^3) F_1^3, R_4 = (H22/(6K^2Kb^2)) F_1^4.
  - observation to check: c_5 enters only H04, H13, H31, H40 (and pure W_3), not W12, W21, H22 (h_G(1,0) = 0).
    Then the genuine rows need only P_5, not the quintupole.

## Done (22:05; checker)

- `hierarchy_check.py` (rewrite of brief/tube5f.py; 18 s, small memory). Transcripts `hierarchy_check.txt` (ALL CHECKS
  PASS) and `hierarchy_check_neg.txt` (hFFGG, laplace, area, row: each fails where expected). Internally checked.
  - (4) transport identity exact at fibre degrees 0..3 on the engine's own series (tests div B = 0 and (D) jointly).
  - (16) the same identity at degrees 1..3 written with the FILE rows: exact. Top-row coefficients equal the hand
    formula; lower-row remainder Lambda: 0, 12, 282 terms at degrees 1, 2, 3. Degree 2 uses only C3 (no C3').
  - (17) W12, W21, H22 contain no quintupole (built with X_5 free, equal to the files). c_5 enters H13, H31 (no
    derivative) and H04, H40 (with derivative).
  - genuine rows up to sigma: C3 35, W11 126, H03 363, W12 990, H22 2281 = 3795 terms (all 13 rows: 15182).

## Done (22:20; text)

- `hierarchy.md`: Theorem (H) (the brief's iff, for any harmonic chi and profile pair with (D)), (H') genuine rows,
  Lemmas B, M, L, K, relations (16) with solved forms, corollary for (T)'s eight rows, smallest certified input,
  hand/machine split, conventions. `result.md` written.
- Checker extended: Lambda_2 = [F_2,R_2] - w0 omG R_2 (multiple of C3 only); sympy check of the solved forms.
- Dead ends: none. Not done: machine check of Lemma B for P_j; corollary not rerun on X88's field.
- Next (if continued): level 6 with the same checker; (T)'s generators with four rows instead of eight.
