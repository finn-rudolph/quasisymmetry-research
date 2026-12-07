STATUS 17:15 | now: curve probe mod 32003 (alt1_R1_finite: 8-row sanity and 9-row system) | since last: over Q the pre-pivoted std did not finish in 7 min (stopped) | next: read probe, finalize result.md, sync, hand back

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
