STATUS 20:50 | now: final sync and hand-back (M160-a) | since last: Q=0 profile slices also (1); result.md M160-a written | next: done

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
  function Xi_5 := h_FFFF + 4t^2 R5 (h_FFFF-free; sign corrected in M160-a, REVIEW error 4) restricted to S. A 9-row S with Xi_5 constant is an 8-row S at
  the profile h_FFFF := that constant.
- **Dominance (M148) with rows 0-8.** M148 uses R0, R1 (Prop 3), R3, R5 (Prop 2, type (0:1:-1)) and (K3). Prop 2
  only needs the h_FFFF-free combination: 64t^2T5-384T3 = -384 (top form of E3), and directly
  top_(a)(E3) = m^5 t^3 c d (c+d)/48 (exact, `dom/fam_a_free.sing`). E3 vanishes on a 9-row S (Lemma H''), so
  Prop 2 holds verbatim. (K3) holds for rows 0-8 (above). Props 1, 4, Lemmas 5, 6, Prop 6 use no further rows.
  Hence dominance holds with H03, W12, W21 (+ D-invariance). The top forms of R0, R1, R2 alone at type (a)
  (`dom/fam_a_rows08.sing`) do not give it directly: T1 = t T2 exactly, and T0, T1 leave a solvable system.
- (I): X88 proof.md l. 147-151, eta^2 coefficient -16cdt^2 of R0 only. (III): X88 proof.md l. 154-156 uses R0 and
  (K3)'s two directions with a != 0 (rows 0-8 suffice by boundary9); second proof surface.md: C3, W11, H03 only.

## Lemma H'' exact on the files (`dom/h2_membership.sing`, 8 s)
Modulo R0 (eta-division; R0 is monic in eta^2 up to the unit -16cdt^2), on the Laurent chart ring (M148 rows):
  E3 = R3 - t^2/6 R5 = -(t^2/24) R1' - t c (t^2/6 R2 + t/4 R1)
  E4 = R4 - 2t/3 R5  = -(t/6) R1' - (2/3) t^2 c R2
  E6 = R6 - 2/(3t) R5 = (1/6) R2' + (2d/(3t)) R1
  E7 = R7 - 1/(6t^2) R5 = E6/(4t) + (d/(4t)) R2
with R1' = DR1 + (a-2c)R1, R2' = DR2 - (a-2c)R2 (charges +-1). All exact (0 terms). So the four h_FFFF-free
combinations lie in the ideal of rows 0, 3, 4, 6, 7 (X89 numbering): (16) made explicit, no Lemma K needed.
Xi_5 := h_FFFF + 4t^2 R5 is h_FFFF-free; on a 9-row invariant S, R_j = c_j (Xi_5 - h_FFFF)/(4t^2).

## Subagent reading of the leaves (about 16:50, read-only; my checks below)
- M158 map: W30 = W12+W21, W31 = W21-W12 (rows 3, 6); polarized H30 = 8 H03 mod C3, W11; polarized
  H40 = sum of the five H_{4-a,a} = (8/3) H22 on S; H41..H44 = 0 on S mod rows 0-8. So in the polarized basis the
  9-row S is: every polarized row except H40 vanishes. H40 alone carries Xi_5.
- Curve certificates (M152, M155): the finite closings at t=0 use one H coefficient to fix h_FFFF and others for
  the unit, i.e. they use Xi_5 constant along the curve. The first-exponent alt1 closings use only rows 0-8 after
  the pivot R3_H04[0] -> hFFFF (reading, not rerun).
- Pole table [58f63063] (M137): every exclusion uses subsets of {C3, W11, W12+W21, W12-W21}. Constant curvature
  [90f798f4]: L4_H03, L4_W11, L5_W12, L5_W21 only. M147 top layer: level 5 only through (C4) = (T) and (C5).
- **Q = 0 over C [8af2d63b] needs H04/H22** (checked, `dom/q0_family.py`, `.txt`, from X73's printed control rows):
  on X73's complex reducible moving family (h_F = 0, omega_F = 17/4, all level-4 rows identically 0), W12 = W21 = 0
  identically iff mFFF = 317/32, mFFG = omega_G = 0, mFGG = -5 lGG; there H22 = -(35 delta^2 + 64 hFFFF k^2)/256,
  H04/H22 = 1/(6k^2). So: a moving curve with H03 = W12 = W21 = 0 on which Xi_5 is not constant. Off X88's chart
  (Q = 0), complex only. The real Q = 0 case uses level 4 only.

## X84 surface case (i) "log loss carried by Dx" without H40
- lambda > 2 (`dom/spin9.py`, `.txt`): X84's weighted model (spin_chart.Model(5)); the lowest weighted layers of
  E^j H30, E^j W30 (j <= 3) alone force a = P = U = V = B = 0 after saturating beta (radical computed). Also
  without H40 using j <= 2 and H41-H43. H30 alone does not. X84 used H40 at weight 2; without it, weight 3 gives
  V = 32a^3, weight 4 Bbeta = 96a^4, weight 5 (E^3 H30) gives a = 0.
- lambda = 2 (`dom/spin9_t0.py`, `.txt`): Model at t = 0 (B = w/t^2 a unit, trace normalized by its (0,-5)
  layer, so both trace layers present); the residues of E^j H30, E^j W30, j <= 3, generate (1) after saturating
  B beta. Truncation-stable (maxwt 14 = 18).
- 0 < lambda < 2: X84's own argument uses only P = 0 (from W30+3H30) and the trace's (-2,-4) layer -40 beta.
So case (i) holds with rows 0-8 (H03 to order 3 and W12+W21 to order 3, free on an invariant S).

## X83 B=4 and X84 varying ratio without H40
- `dom/wall9.py`: among the 13 polarized faces only H40 contains hFFFF. Without H40 the B=4 profile stratum is
  hFF = hFFF = 3, omF = omG = lFG = 0, lFF = -lGG (mFFF, mFFG, mFGG, mGGG, lGG free) instead of X83's point-like one.
- `dom/wall9_normal.py`: X83's linearization at that stratum; jet coefficients profile-free; T coefficient linear in
  (lGG, m's): 6 T-columns. With D^0, D^1 of the 12 faces rank 13 of 15; with D^0..D^2 rank 17 of 17 at X = 2 for
  A = +-2. So the survivor is excluded without H40.
- `dom/census9.py free`: H30, W30, W31, H41..H44: all 2198 fibres length 2 (Bezout 13^3 = 2197). Complete, 188 s.
  H30, W30, W31 alone: length 30.
- Remaining surface input that needs Xi_5: [b400eeac] via the curve-leaf closings [c398917b].
## Reformulation used for the curve probe
On a 9-row S: R_j(hFFFF := phi) = E_j with phi = Xi_5 = hFFFF + 4t^2 R5 a function on S. So a 9-row curve is an
8-row curve with hFFFF replaced by a series phi(t); the curve certificates treat hFFFF as a constant.
## Curve probe (`curve/probe9.py`, `curve/probe9p.py` for char p)
M155's checker builds the 48 residual coefficient equations of `alt1_R1_finite` (12 rows x orders 0-3); steps not
run. 9-row version: R_j[k] += sum_i phi_i dR_j[k-i]/dhFFFF (hFFFF -> hFFFF + phi1 p + phi2 p^2 + phi3 p^3).
Pre-pivot with the certificate's first 13 linear pivots (and phi_k from R5_H22[k] in the 9-row case): 8 rows leave
25 equations, 9 rows 22, both in (dl, lFF, lFG, lGG, mFFG, mFGG, mGGG, omF, omG, w0, x2). Then Singular std
(+ dl*idl - 1). Over Q the 8-row std was still running after 3 min (17:10).
- 17:14 mod 32003 (`curve/probe9p.py`): 8-row pre-pivoted system -> (1) in 0.2 s (sanity: the certificate's claim).
  9-row system (hFFFF -> hFFFF + phi1 p + phi2 p^2 + phi3 p^3, phi_k pivoted from R5_H22[k]) -> NOT (1) at orders
  0-3 (14.6 s). Screening only: char p, and the truncation N3 is the certificate's, chosen for 8 rows; the phi_k take
  one equation per order. Next: same at N4 (copy of the cert in scratch/curve with x4,l4,w4 and orders [0,4]).
- 17:20 With the effective dimension printed: N3, 9 rows: dim 1 in the 12 variables that occur (a curve survives
  the truncation). N4 (`curve/extend_cert.py` makes the copy in scratch/curve: series x,l,w to order 4, all
  residual orders [0,4], steps dropped): 8 rows (1) in 6 s; **9 rows (1) in 69 s** (mod 32003;
  `curve/probe9p_alt1_R1_N4_32003.txt`). So alt1_R1_finite closes for the 9-row system one order later.
  Why the phi ansatz is complete here: the R5 residual is t^2 R5 (clear [0,0,2]) and all twisted coordinates are
  power series on this chart, so Xi_5 = hFFFF + 4 t^2 R5 is a power series in p; its constant term is the ring
  variable hFFFF (the genuine hFFFF occurs nowhere in the 9-row system). The rows are affine in hFFFF and only
  R3..R7 depend on it (the field, C3, W11, Da and R0..R2 are hFFFF-free: checked, "rows with an hFFFF correction").
  Running: alt1_R2_finite at N3, N4 (mod 32003), alt1_R1 N4 mod 1000003.
  Not attempted: the sqrt and alt3 charts (negative orders: Xi_5 may have a pole at the place, and the correction
  then needs coefficients beyond the declared orders), the first-exponent charts, M152's certificates.
- 17:20 alt1_R2_finite (`curve/probe9p.py`, alt1_R1's pre-pivots where they apply): N3 9 rows not (1) (dim 1),
  N4 9 rows (1) mod 32003 and mod 1000003 (0.7 s each). alt1_R1 N4 9 rows (1) also mod 1000003 (78 s).
- 17:23 `curve/probe9e.py`: the same 9-row system without any ansatz for Xi_5: res_j = A_j + hFFFF B_j, and
  E_j := B_5 res_j - B_j res_5 (series products, hFFFF cancels; kept at orders using declared coefficients only).
  On a 9-row curve E_j = 0 (eliminate Xi_5 from A_j + Xi_5 B_j = 0). Cross-check on alt1_R1: N4 (1) (60 s),
  N3 dim 1, as the phi form. This form is valid on every Laurent chart (Xi_5 may have a pole there).
  Running: the sqrt charts and alt3_finite at their declared orders, mod 32003.
- 17:25 char 0: alt1_R2 N4, 9 rows (phi form, pre-pivoted): **(1) over Q** in 316 s (`curve/probe9p_alt1_R2_N4_0.txt`).
  alt1_R1 N4 over Q (E-form): killed by the 0.8 GB watchdog (`curve/probe9e_alt1_R1_N4_0.txt`).
- 17:30 E-form with greedy linear pivots (constant coefficients), certificates' own orders, mod 32003:
  W2ne1 (1); R4_3_sqrt (1); W0m1, W0p1 not (1) (dim 7) while their 8-row systems give (1) (sanity, greedy8).
  W0m1/W0p1 copies with the series +6 coefficients and H rows to order 11: (1) for both (H precision was 10).
  alt3_finite: std timed out at 180 s; a longer run's greedy elimination grew to 0.9 GB in Python. I killed it,
  and its orphaned Singular child (my cores 8-11, PID checked), by PID.
- Memory incident: the W0m1 copy with H rows to order 12 reported a Singular peak of 2.96 GB, above the lane's
  2 GB, although the watchdog cap was 0.3 GB (the run lasted seconds; the watchdog evidently polls). H to 11
  (peak 0.80 GB) already suffices; no further runs of that size.
- Not examined: alt3_first_exponent, M152's certificates. alt1 first-exponent charts: H only via R3_H04[0] ->
  hFFFF (sub-agent reading), so unchanged for 9 rows.
- 17:37 char 0, E-form, greedy: W2ne1 (1) (289 s), R4_3_sqrt (1) (0.2 s), W0p1 with H to 11 (1) (0.1 s; peak 0.80
  GB). So over Q: alt1_R2 (N4), W2ne1, R4_3_sqrt, W0p1 (H11). Mod p only: alt1_R1 (N4), W0m1 (H11).
  `curve/extend_h.py` reproduces the W0 copies (checked byte-identical for W0p1). probe9p.py over Q now runs only
  the 9-row test. 17:39: alt1_R1 N4 over Q (phi form) running, cap 1.5 GB, 20 min.
- 17:42 alt1_R1 N4 over Q (phi form): killed by the 1.5 GB watchdog. W0m1 with H to 11 over Q: (1) (0.0 s, peak
  0.80 GB). Over Q now: alt1_R2 (N4), W2ne1, R4_3_sqrt, W0p1 (H11), W0m1 (H11); mod p only: alt1_R1 (N4).
  Last try: alt1_R1 N4 over Q, E-form with greedy pivots, cap 1.5 GB, 15 min.
- 17:46 alt1_R1 N4 over Q, E-form greedy: the Python elimination passed 1.2 GB within a minute, so I killed it
  by PID. alt1_R1 stays mod p only (two primes, two encodings). No processes of mine are left running.

## M160-a (19:46-21:46): open question 2, is D Xi_5 in the differential ideal of rows 0-8 on the chart?
- Setup `dxi5/`: `head.sing` (M148's rows and field, constants -> numbers, chart ring with ti, ci, di), `mk.py`
  (assembles and runs through qslib; random profile from a seed), `sizes.sing`, `dim9.sing`, `slice.sing`.
  Sizes at seed 1 mod 32003: R0 479 terms, R1 1414, R2 1405, D Xi5 7783 (deg 12).
- Full std of rows 0-8 + TOR (10 variables): not finished in 10 min (0.6 GB); stopped. msolve on the cleared
  rows (7 variables, guards t, c, d): killed by the 2 GB cgroup cap (full, and with c fixed).
- Slices, rows 0-8, seed 1, mod 32003, Singular std: (c,d) = (5,7) fixed: (1) in 24 s; (t,c) = (3,5): (1) in 14 s;
  (t,d) = (3,7): (1) in 16 s. So V(rows 0-8) on the chart has position image of dimension <= 1 at this profile
  (a surface in (t,c,d) dominates one of the three coordinate planes).
- Seeds 2 and 3: the same three two-coordinate slices give (1) (15-29 s each). So at three random profiles the
  position image of V(rows 0-8) on the chart has dimension <= 1.
- One-coordinate slices (6 unknowns): Singular std (c = 5) not finished in 10 min (0.5 GB); with eta eliminated by
  hand (`slice1e.sing`, R0 monic in e^2, e = -beta/alpha) stopped at 7.5 min, 1.0 GB; with c = 5 and a fibre
  hyperplane (`sliceh.sing`) timed out at 600 s (0.43 GB). msolve: killed by the 2 GB cap.
- 20:33 last try: c = 5 with derivatives to order 4 (rows 0..14 of R0, R1, R2), 700 s.
- 20:37 housekeeping: the `sliceh` loop kept spawning after I killed its children; I killed its parent shell and
  two orphaned Singular processes of mine (cores 8-11, scripts checked to be `sliceh`), all by PID. Only the
  c-slice K4 run is left.
- 20:44 c-slice K4 (15 generators, 148k terms): timeout at 700 s (0.57 GB). Seed 4 at (c,d) = (11,-13) and
  (t,c) = (-7,17): (1) (48 s, 25 s). Stopped computing; writing M160-a in result.md.
- 20:48 at the Q = 0 family's profile (hF = hFF = hFFF = 0, omF = 17/4, omG = lFG = mFFG = 0, lFF = -73/16,
  mFFF = 317/32, mFGG = -5 lGG with lGG = 18; dl, mGGG, hFFFF from seed 1): the three two-coordinate slices give
  (1) (27-54 s). Position image <= 1-dim there too.
