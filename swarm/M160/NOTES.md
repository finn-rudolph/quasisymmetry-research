STATUS 16:50 | now: per-node table (subagent reads leaves); dominance with rows 0-8 | since last: N=0 with rows 0-8 exact (n0/verify9.py, 60 s); (K3) boundary for rows 0-8 exact; Lemma H'' (h_FFFF-free combos vanish on 9-row S) gives M148 Prop 2 with rows 0-8 | next: leaves table, result.md

# M160 notes

## N = 0 with rows 0-8 (`n0/`)
- `n0/find_choose9.py`: boundary syzygies of rows 0-8: kernel 0 in degrees 5, 6; 3 in degree 7; 20 in degree 8;
  23 with nonzero correction. Greedy choice (mod 32003, discovery only): five lifts, sizes 27, 28, 62, 79, 79, give
  J_0 of length 42 at (3,5) and (2,3). Lifts 1-4 = X89's lifts 1, 2, 3, 5; lift 5 is new (rows 0-7 only) and
  replaces X89's lift 4 (which used rows 9, 10, 16). `n0/lifts9.json`.
- HF of J_0 (rows 0-8 + five lifts), mod 65521, both directions: degree 9: 58 (X89's 24 rows: <= 21), degree
  10-14: 21; after a=-u-v: 0 from degree 9 on. So the global bound moves from degree 9 to degree 10 (560 x 560 minor).
- **N = 0 with rows 0-8: exact certificate, internally checked** (16:41). `n0/verify9.py` (60 s; transcript
  `n0/verify9.txt`) regenerates the rows (hashes of rows 0-8 = X89's), then: five lifts checked exactly; integer
  minors 560x560 (degree 10, full ring) and 161, 203 (degrees 10, 11 after a=-u-v) nonzero at both directions
  (`n0/state_minors9.json`); local lengths of I_0 (rows 0-8) 17,10,16,17 at p_u, p_v and 9,2,4,6 at q; symbolic
  four-jets (`n0/branch9.py`) 17,10,16,17 at both centres; axis layer (`n0/axis9.py`); X89's collision certificate
  unchanged (spy asserts it reads only rows 0,1,2,3,4,6,7). Only change to X89's proof text: Sec. 2 degree 9 -> 10
  for the global bound (rank 560 of 581), X89's lift 4 replaced by a new 79-term lift in rows 0-7.

## The threefold half with rows 0-8
- **(K3) for rows 0-8, exact** (`n0/boundary9.py`, `n0/boundary9.txt`): on a=0 the top of row 0 is
  16(us-eta)(eta+vs) and rows 0-8 vanish on both conics; in the chart a=1 the tops of rows 0-8 generate exactly
  (3(U+V)-4G, 2E-(U-V), UV) in Q[U,V,E,G] (so for every G). Rows 0,3,6 alone do not (ideal strictly inside (3)).
  So the reduced boundary of rows 0-8 is that of the 24 rows; only embedded structure at the tangency point
  (0:1:-1:0) of the conics differs (first test: 4n+28/4n+32 against 4n+26/4n+30).
- **Lemma H'' (on a 9-row invariant S all H rows are one function).** If S is irreducible, D-invariant, and
  H03, W12, W21 in I(S), then M145's corollary argument ((16) at m=3, D-invariance, Lemma K; ACCEPTED) gives
  R_4 = H22/(6K^2Kb^2) F_1^4 in C(S), K=1, Kb=1/t: R_j - c_j R5 in I(S) with c = (t^2/6, 2t/3, 1, 2/(3t), 1/(6t^2))
  for (H04, H13, H22, H31, H40). Check of the normalization on the files (`dom/fam_a_free.sing`): the h_FFFF
  coefficients of R3..R7 are -1/24, -1/(6t), -1/(4t^2), -1/(6t^3), -1/(24t^4) = -(1/(4t^2)) c_j, so each
  E_j = R_j - c_j R5 is h_FFFF-free (exact). So: on a 9-row S the eight rows hold with h_FFFF replaced by the
  function Xi_5 := h_FFFF - 4t^2 R5 (h_FFFF-free) restricted to S. A 9-row S with Xi_5 constant is an 8-row S at
  the profile h_FFFF := that constant.
- **Dominance (M148) with rows 0-8.** M148 uses R0, R1 (Prop 3), R3, R5 (Prop 2, type (0:1:-1)) and (K3). Prop 2
  only needs the h_FFFF-free combination: 64t^2T5-384T3 = -384 (top form of E3), and directly
  top_(a)(E3) = m^5 t^3 c d (c+d)/48 (exact, `dom/fam_a_free.sing`). E3 vanishes on a 9-row S (Lemma H''), so
  Prop 2 holds verbatim. (K3) holds for rows 0-8 (above). Props 1, 4, Lemmas 5, 6, Prop 6 use no further rows.
  Hence dominance holds with H03, W12, W21 (+ D-invariance). The top forms of R0, R1, R2 alone at type (a)
  (`dom/fam_a_rows08.sing`) do not give it directly: T1 = t T2 exactly, and T0, T1 leave a solvable system.
- (I): X88 proof.md l. 147-151, eta^2 coefficient -16cdt^2 of R0 only. (III): X88 proof.md l. 154-156 uses R0 and
  (K3)'s two directions with a != 0 (rows 0-8 suffice by boundary9); second proof surface.md: C3, W11, H03 only.
