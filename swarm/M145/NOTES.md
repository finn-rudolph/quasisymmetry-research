STATUS 22:31 | now: writing hierarchy.md | since last: hierarchy_check.py written and run: all 13 rows agree, transport identity (4) exact at degrees 0-3 on engine AND on the file rows, hand top-row coefficients confirmed, W12/W21/H22 free of the quintupole; 4 negative controls fail as they should | next: text, result.md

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

## Done (22:31)

- `hierarchy_check.py` (rewrite of brief/tube5f.py; 18 s, small memory). Transcripts `hierarchy_check.txt` (ALL CHECKS
  PASS) and `hierarchy_check_neg.txt` (hFFGG, laplace, area, row: each fails where expected). Internally checked.
  - (4) transport identity exact at fibre degrees 0..3 on the engine's own series (tests div B = 0 and (D) jointly).
  - (16) the same identity at degrees 1..3 written with the FILE rows: exact. Top-row coefficients equal the hand
    formula; lower-row remainder Lambda: 0, 12, 282 terms at degrees 1, 2, 3. Degree 2 uses only C3 (no C3').
  - (17) W12, W21, H22 contain no quintupole (built with X_5 free, equal to the files). c_5 enters H13, H31 (no
    derivative) and H04, H40 (with derivative).
  - genuine rows up to sigma: C3 35, W11 126, H03 363, W12 990, H22 2281 = 3795 terms (all 13 rows: 15182).
