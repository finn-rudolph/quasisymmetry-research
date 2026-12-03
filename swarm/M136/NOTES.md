STATUS 14:50 DONE (lane time used) | result.md final; ST2 (top of S2) and S1R3 still running on the cluster, their meaning in RESUME HERE | stratum 2: only isolated non-Killing points (S2R3, S2C [1] both primes); stratum 1: rungs 1-2 [1], top out of memory (ST1, 380 GB, degree 22)

# M136 notes

(lane started 08:45, 3 Dec; time limit 12:45)

## Results so far (all mod p, internally checked)

1. **Structure (lane/structure.py, lane/charts.py).** Top-rung system (8 unknowns gam, bet, rho, hF, hFF, omF, lFF,
   lGG; k = 1): N_2, N_4, N_6 of degree 12, 16, 20; W_2..W_7 of degree 17..27. The only sign symmetry common to all
   equations and the KC is (gam, bet) -> -(gam, bet). Dilation weights (from the field): k 1, gam 2, bet 1, rho 2,
   hF 2, hFF 2, omF 0, lFF 0, lGG -2; the charts bet = 1 or gam = 1 raise the total degrees (k up to 33): k = 1 is the
   best of the three. lFF enters the field (ImQQ3) only as lFF + omF^2 (substitution lowers the omF degree by 1-2, not
   the total degree).
2. **The Killing locus is non-reduced for the system (lane/kc_jac.py).** At random Killing points the Jacobian of
   N_2..N_12, W_2..W_9 has rank 3 (N_2, N_4, N_6 give it; N_8..N_12 add nothing) and **every W_n has zero
   differential**: the tangent space of V5 at Killing points has dimension 5 against the locus's 4. (Rung 0 and rung 1
   = [1] exclude a 5-dimensional non-Killing component through it.)
3. **The W_n of the brief are degenerate on KC1 = 0 (lane/degenerate.py; exact polynomial identities mod 65537).**
   The 2x2 coefficient minor of rows 0, 1 (columns mFFF, mFGG) is 2048 * KC1 * gam^3 * bet^16. On KC1 = 0 the
   coefficient parts of rows 0, 1 are proportional (factor 256 gam bet^2 - 512 bet^3), so det(rows 0, 1, n) = +-E1 * mu_n
   for n = 2..7, with E1 the m-free combination (307 terms, degree 17). So {KC1 = 0, E1 = 0} lies in every V(W_n).
   **This explains L2's non-unit (1,692 elements at both primes).** Slice check (stratum 2, omF, lFF, lGG fixed,
   exact -l 2): {E1, N_2, N_4, N_6} with target KC2 is NOT unit (726 elements), the exact stratum system is [1]
   (scratch/spur.sh).
4. **The chain of strata (lane/chain.py).** S_j = {KC1 = ... = KC_(j-1) = 0} (KC_i imposed by substitution of hF, rho,
   hFF, lGG; each affine with unit coefficient). On S_j rows 1..j-1 are proportional to row 0 (factors c bet^(2r)
   (gam - 2 bet)^r on S2..S4) and the minor of rows 0, j is KC_j times a unit (gam, bet powers). On S5 = Killing all
   rows 0..7 are proportional to row 0 and all pure conditions vanish (Killing points are consistent: control).
   So the slope a = g/K is stationary at the symmetry point to order j - 1 on S_j; Killing = stationary to all orders.
5. **Exact stratified formulation (lane/stratum.py).** V5 minus Killing = union over j = 1..4 of
   S_j^o = S_j minus {KC_j = 0}, and on S_j^o the consistency of rows 0..7 is EQUIVALENT to E_1..E_(j-1) = 0 and
   det(rows 0, j, n) = 0, n = j+1..7. Equations N_2, N_4, N_6 plus these; guard gam bet; target KC_j.
   - **S4 (5 unknowns) = [1] at 65537 and 65521** (0.1 s; controls kill = ctl; -l 44, unit answer sound). CLAIM.
   - S3 (6 unknowns): killed at 2.6 GB after 80-100 s (X6_R7, X8_R9, three variable orders).
   - S1 (8), S2 (7), S3: cluster requests ST1, ST2, ST3; S1 on rung 2: S1R2.
   - Line check (qslib.calibrate on S1): g = 4 uses 4.1x less CPU than g = 1.
6. Cluster: L2 (brief's W_n at rung 2): non-unit at both primes, an artefact (item 3). LT, LTQ, L3 cancelled.

## Dead ends
- Sign-group chart (v = gam/bet, B = bet^2): total degrees go UP by 1 (18..28); not pursued.
- Target KC1 instead of the random combination T at rung 1, 2: no gain (5.2 s at rung 1; rung 2 killed at 2.6 GB).
7. **Cross-check of the strata** (lane/xcheck_strata.py, transcript lane/xcheck_strata.txt): at random points of S2,
   S3, S4 the numeric Hurwitz rows (brief/l5w.py, M132's hz.py) show rows 1..j-1 proportional to row 0 and row j not,
   and every E_r, D_n of stratum.py equals the numeric value times a unit (ratio constant at fixed gam, bet).
8. **Growth on slices of the strata** (65537, 4 threads, 2.6 GB cap): S3 with 4 / 5 / 6 unknowns: 1.2 s 0.3 GB /
   18.6 s 1.1 GB / killed; S2 with 4 / 5: 4.4 s / killed; S1 with 5 (omF, lFF, lGG fixed): killed. Slices are not
   decisions (fixed values), only growth.
9. Dead ends: the cubic m as unknowns (lane/mform.py: rows r_n(m) themselves, no determinants) is far worse (rung 1
   killed at 2.6 GB against 4.5 s); the chart Lam = lFF + omF^2 + gam^2 lGG (J' at Fix contains lFF, lGG only so;
   KC4 = c gam bet^2 Lam + ...; N_2, N_4, W_2, W_3 become affine in lGG, coefficients not units) gives no gain on S3.
10. **Positive control at P*'s constants** (lane/pstar_control.sh, .txt; rung 0, 65537): stratum 1 with level 4
    only (N_2..N_12, target KC1; exact) is NOT unit (5 leading monomials: P*'s helical pair lies in S1, KC1 != 0);
    with E, D added: [1]. Stratum 2 at level 4: [1] (P* is not in S2).
11. **Cluster answers (rab, -l 44: unit answers sound; controls kill = ctl where run).**
    - ST3 (stratum 3, TOP, 6 unknowns): [1] at 65537 (358 s, 23.7 GB) and 65521 (494 s, 22.7 GB). CLAIM.
    - S1R2 (stratum 1 on M132's 2-plane): [1] at 65537 (556 s, 23 GB) and 65521 (224 s, 20.5 GB). CLAIM.
    - S2R2 (stratum 2 on a 2-plane of hFF, omF, lFF, lGG): [1] at 65537 (101 s, 9.0 GB) and 65521 (78 s, 8.6 GB).
    - Workstation: S4 top [1] at both primes (lane/s4_top.txt); S2 rung 1 [1] at both primes (lane/s2_rung1_p*.txt).
    - Submitted 09:57: EQX (ST3, S1R2 with X8 R9: does a longer list cut cost?), S2C (7 coordinate slices of S2).
12. Equation sets at rung 1 (S1, S2): X4..X10 with R5..R9 all within 7-10 s, 0.5-0.7 GB: the [1] comes from the
    low-degree equations; more equations neither help nor hurt there. All S1/S2 equations are irreducible
    (lane/factor_eqs.py). Monomial changes x -> x gam^i bet^j (lane/monomial_change.py): best is hF -> gam hF'
    (D_n degrees -2) for S1; the target-variable chart (stratum.py --echart: e = KC_j replaces hF/rho/hFF/lGG) gives
    ~1.5x on slices (S3 with lGG fixed: 12.3 s 0.63 GB against 18.6 s 1.1 GB). Not orders of magnitude.
13. **Slope** (lane/slope.py, slope.txt; symbolic, exact): from the field equations, Da = KC1 at Fix, and on KC1 = 0
    D^2 a = 4 i gam KC2 (D^2 b = -4 i gam KC2). So S1 = {Da != 0}, S2 = {Da = 0, D^2 a != 0} at the symmetry point.
    On KC1 = KC2 = 0: D^3 a = (4 gam / bet)(Q0 Q2 - Q1^2), KC3's form (Q2 a symbol). j = 4 not checked.
14. More dead ends: extra 3x3 minors (stratum.py --minors 023,024,123: necessary everywhere) give nothing at S1 rung 1
    (7.4 s plain, 7.7 s with them) and do not save the S1 slice (killed at 2.6 GB). Candidate infinitesimal symmetries
    (d_omF - 2 omF d_lFF, d_lFF, d_lGG - gam^2 d_lFF, d_hFF) do not preserve N_2 or W_2 even up to a factor
    (scratch/symtest.py). The hyperplane slice (stratum.py --hyper lGG) of S3: kill = ctl, rab killed at 2.6 GB.
15. KC chart (stratum.py --kcchart: hF, rho, hFF, lGG replaced by e1..e4 = KC1..KC4, triangular, unit coefficients,
    so an automorphism once gam bet is inverted): terms halve (S1 D7 25256 -> 15302, S2 D7 10726 -> 4757), S2 degrees
    -1, N2, N4, E1, D2/D3 become affine in lFF (non-unit coefficients). Slices: S2 with omF, lFF, e4 fixed 3.1 s
    (4.5 s plain); S1 with e3, omF, lFF, e4 fixed 11.2 s (5.2 s plain); S2 5-unknown slice still killed at 2.6 GB.
    No gain worth a new request.
16. **H rows** (X73's L5_H22, L5_H13, L5_H31; lane/hrows_test.py, .txt; numeric Hurwitz rows, 1000037): linear in
    (mFFF, mFGG, hFFF, hFFFF) (hFFF, hFFFF: new profile constants, constant along the orbit). At random Fix points
    W12 + H rows reach (rank 4, aug rank 5) at truncation n = 1 (W12 alone: n = 2); Killing points stay consistent
    (rank = aug rank = 3 at every n): control passes. At Fix, H22_1 = 0 identically and H31_k = +-H13_k (duplicates).
    Symbolic (build_l5.py --hrows, stratum.py --hrows): m eliminated by rows 0, j; G = 3x3 minors of the reduced
    (hFFF, hFFFF, 1)-rows. S1: G(H22_0, H13_0, H13_1) degree 19 (D2: 17), others 22-24. Cross-checked against numeric
    det5 (lane/xcheck_h.py, .txt: ALL OK). No speed-up: S1 4-unknown slice 5.0 s (5.2 plain), rung 1 7.4 s (7.4),
    S1 and S2 5-unknown slices still killed at 2.6 GB. The extra conditions come at degree >= 19, above where F4
    finds the unit.
17. EQX (cluster, 65537): X8_R9 against X6_R7: ST3 326 s / 24.3 GB (358 s / 23.7 GB), S1R2 195 s / 22.9 GB
    (556 s / 23 GB; node noise: 65521 took 224 s). Memory unchanged: longer lists do not help.
18. **L2 read out exactly** (lane/l2_readout.py, .txt; -l 2, both primes alike): L2's plane cut by KC1 = 0 (t2 solved;
    gam, bet, rho, t1): (A) {N2, N4, N6, E1}, gam bet T != 0: 1,410 leading monomials, vdim 74,336 = 16 x 4,646
    (weights 4 on guard and target): 4,646 points with multiplicity; (A2) + KC2: [1]; (B) + D3..D7 of S2, target KC2:
    [1]. With S1R2 (KC1 = 0 on L2's non-Killing set) and W_n = +-E1 mu_n on KC1 = 0 (mu_2 = KC2 unit, mu_3, mu_4 =
    KC3, KC4 units deeper): L2's non-Killing set is exactly (A), and none of its points is in V5.
19. S4 subsets (--drop, -l 2): [1] with E + D (no N), with N + E (no D), with N + D (no E); not with E alone or one N
    with E. Redundant; no small certificate.
20. **Slope = strata, j = 1..4** (lane/slope_strata.py, .txt; D^k a from build_l5.py's prolongation, dump 'afix',
    both primes): on S_j, D^k a = 0 at Fix for k < j and D^j a = KC_j x unit (units 1, 1024, 4, -1024 mod 65537).
21. **S4 factorization** (scratch/s4fac.py on stratum.py --dumpeqs): on S4 every equation is divisible by KC4 (N's,
    E's once, D's twice); cofactors small (E1' 13 terms degree 4, N2' 16 terms degree 5); KC4, E1', N2' contain lFF,
    lGG only through Lam = lFF + omF^2 + gam^2 lGG, E1' with a constant coefficient. A route to an exact (over Q) proof
    for S4: Lam from E1', then resultants in gam, bet, omF. Not done.
22. Vanishing orders along the Killing locus in the KC chart: N, E order 1, D order 2 (S1, S2, S3). Blow-up chart
    (stratum.py --kcchart --blowup: e_k = e_j w_k, strict transforms): same degrees and terms, S1 4-unknown slice
    6.7 s (5.2 plain), 5-unknown slice still killed. The main system (no target) on the 4-unknown slice costs the same
    as rab (5.0 s, 24 elements): the cost is intrinsic, not from the Killing component.
23. **S4 cofactors** (lane/s4_cofactors.py, .txt; both primes, -l 2): dividing out KC4 (N, E once; D twice), the
    cofactor system with guard gam bet only (no target) is [1]: V5 ∩ S4 = {KC4 = 0} ∩ S4 exactly. In the Lam chart
    KC4, N2', E1' depend on (lFF, lGG) only via Lam; N4', N6', E2', E3', D' also on lGG.
24. **KC chart, fair comparison (correction of 15).** Item 15 compared different slices (lGG fixed in one chart, e4
    in the other). Fixing only coordinates the chart does not touch (gam, bet, omF, lFF) gives the SAME slice in
    both charts (the KC chart is a triangular automorphism of the rest). Same slices, 65537, 4 threads, 2.6 GB cap:
    S1 (bet, omF, lFF fixed): plain 5.6 s 0.58 GB, KC 4.8 s 0.38 GB; S1 (gam, omF, lFF fixed): plain killed at
    2.72 GB (107 s), KC [1] 40.7 s 2.03 GB; S2 (omF, lFF fixed): plain killed at 2.63 GB (123 s), KC [1] 53.9 s
    2.26 GB (blow-up chart 65 s 2.22 GB); S2 (gam, omF, lFF fixed): 0.8 s / 0.6 s; S3 (omF, lFF fixed): 0.3 / 0.2 s.
    So the KC chart saves memory, by 1.3-1.5x where both finish and more where plain fails at the cap.

## Resumed 13:44 (lane time to 14:59; 1 GB local share)
S2R3 [1] at both primes (148-164 GB, 1 h 35 - 1 h 54); S2C: all 7 coordinate slices [1] at both primes (4.3-108 GB
each, 2 h 36 per prime). So stratum 2: only isolated non-Killing points of V5 can remain (CLAIM + slice
genericity). result.md updated (main finding 4, table, summary paragraph). 14:19: ST1 at 65537 killed at 380 GB
after 4 h 53 in F4 degree 22 (818190 x 2842498); ST1 at 65521 cancelled. Still running: ST2, S1R3 (both primes).

## RESUME HERE (paused 11:30, 1 h 15 min of lane time left; S2R3, S2C since answered, see above)

Done: everything in items 1-24 and `result.md` (near final; header still says DRAFT). Pending cluster answers and
what each changes (all rab, -l 44; [1] = decisive, CLAIM once at both primes):
- **ST2** (stratum 2 top, 7 unknowns). [1] at both primes: every V5 point with KC1 = 0 is Killing (S2, S3, S4 all
  decided) -> result main finding 4 and the table; S2C and S2R3 become superfluous (may be cancelled). If it runs out
  of memory or time: record the cost; S2 rests on S2R3/S2C.
- **ST1** (stratum 1 top, 8 unknowns; extrapolated ~100 TB, not expected). [1] at both primes together with ST2:
  (R5_sigma) holds at all symmetric constants (CLAIM), the brief's top rung. Failure: S1 rests on rungs 1-2 (+ S1R3).
- **S1R3, S2R3** (rung 3): [1] -> no non-Killing component whose constant image has codimension <= 3, for S1 resp.
  S2; update the table and the "So (R5_sigma) ..." paragraph. If S1R3 finishes well under 380 GB, S1C (mode `S1c` of
  cluster/strat.sh, its input hashes are already in SHA256SUMS_strat.txt) becomes worth requesting.
- **S2C** (7 coordinate slices of S2, values equal at both primes): [1] on all 7 at both primes -> every non-Killing
  point of V5 in S2 is an isolated point of V5 (CLAIM).
- **Any non-unit answer**: the strata are exact, so it would be a real candidate: rerun its input with -l 2 locally or
  on the cluster, read out the points (vdim; pattern of lane/l2_readout.py), check them against the numeric rows
  (brief/l5w.py: the m-system must be consistent at the point), and against the controls kill = ctl.
Then: update result.md (header: final, time; table rows; "Unfinished runs"), the status line, sync, and hand back
(most important first: L2 artefact read out; exact strata = slope orders; S3, S4 top [1]; S1, S2 rungs and tops).
