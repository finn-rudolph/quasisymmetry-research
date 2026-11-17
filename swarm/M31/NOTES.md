# M31 notes: the finite statement (AX) exactly over Q

**Status (17 Nov 08:50):** char-0 exporter `qexp.py` works and agrees with M27's engine mod p. (ii-b) over Q: structure
found (below), proof tree A/B/C/D identified; certificates not yet written. Nothing proved yet (no LEMMA).

## Plan
1. (ii-b) over Q, (h, g) symbolic: independent characteristic-0 exporter (real Cartesian series over Q, no sqrt(-1)),
   cross-check against M27's mod-p system (`ax8_lazy.py --L 9 --n2zero 1`), then eliminate by hand / resultants:
   conditions = s_2 x cofactor; show the cofactors have no common zero with s_2 != 0 for real (h, g), g != 0
   (Bezout identity verified by python-flint; guard loci separately).
2. HomotopyContinuation.jl map of the components of (i), (ii-a) at random complex parameters.
3. Exact statements on (i)/(ii-a) beyond slices (open set / lines / local reducedness).
4. Cluster formulations.

## Log
- 07:50 start, reading.
- 08:20 `qexp.py`: real Cartesian Taylor series over Q (python-flint fmpq_mpoly), adapted variables, c_m (m >= 5) jets
  eliminated with pivots rational * g0 only. (ii-b) raw system at stage 9, (h0, g0) symbolic: 0.7 s, 37 conditions
  <= 587 terms in 19 variables (`runs/iib_L9.json`). `cmp_m27.py`: mod 65521 the raw conditions of every stage 5..9 span
  the same F_p-space as M27/M25's engine conditions at numeric (h0, g0) (ranks 1, 2, 8, 8, 18): the two exporters agree.
- 08:35 `elim_explore.py` (fraction-free linear elimination, pivots in Q[h0, g0]): with the order s1, s2, ni3, s3, ni4,
  nr4, s4, ni5, nr5, s5, ni6, nr6 the ONLY guards are g0, h0, 16 h0 + g0 (M27's order had 8 h0 + g0 and C3 too); what is
  left is n * f_i = 0, n := nr3, with 11 cofactors f_i(h, g, a2, a3, a4, n) of 13..153 terms (`runs/iib_L9_elim.pkl`).
  Two cofactors are linear in (a2, n): f_1 = 16 (6h^2 + 2hg - 3) a2 - 1152 h n + A1, f_4 = 16 (18h^2 - 12hg - 1) a2 + 1152 h n + A4,
  so f_1 + f_4 = 32 d a2 + B with d := 12h^2 - 5hg - 2: on a non-symmetric branch a2, n, a3, a4 are rational functions of
  (h, g) (n = R(h,g)/(1152 d)), and the other cofactors give three coprime polynomials Q1, Q2, Q3 in (h, g) (758, 614,
  1938 characters; degrees (13,8), (12,7), (20,12)). Singular: (Q1, Q2, Q3) is zero-dimensional, vdim 24, ONE primary
  component whose radical is {194625 g^6 + 1556269 g^4 - 1305472 g^2 + 29584 = 0, h = ...(g)} (6 points, 4 of them REAL),
  and d = 0, R = 0 at these points. So in the chart g h (16h+g) d != 0 there is no non-symmetric solution (to certify:
  d^N in (Q1, Q2, Q3)).
  Proof tree for (ii-b): A generic chart g h (16h+g) d != 0; B the conic d = 0; C h = 0 (elimination is linear, nothing
  left: trivial); D the line 16h + g = 0 (needs stage 10; 26 conditions <= 284 terms in (h, a2..a6, s1, n) after linear
  elimination, `runs/iib_A_L10_elim.pkl`).
- 09:20 Certificate machinery: `slp.py` (generator: straight-line derivations e_k = (sum m_j e_j)/guards from the raw
  conditions, pseudo-substitution with bookkeeping), `slp_verify.py` (independent python-flint checker: exact
  multiplication, exact division checked by multiplying back, divisors must be products of declared guards, claims
  compared), `iib_cert.py` (charts). VERIFIED so far: chart C (h0 = 0: s1 = nr3 = ni3 = 0; guards g0) and chart B (conic
  d = 0: g^3 h^3 (16h+g)^3 nr3 in I + (d), (16h+g) s1 in I, ni3 in I_loc + (d); final step from Singular liftstd with
  Rabinowitsch on the 11 cofactors, multipliers <= 826 terms). Chart A: Bezout d^N = sum u_j Q_j has 16000-digit
  coefficients (multiplicity 4 at the six points): looking for a lighter final step (Rabinowitsch on the cofactors
  without the guard d: covers A and B at once).
- 09:25 Singular std over Q on the RAW chart-A system (20 variables): no answer in 300 s; on the reduced line-D system
  (26 conditions, 9 variables, target s1): no answer in 600 s.
