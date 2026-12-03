STATUS 09:17 | now: exact stratified formulation (strata S1..S4 along KC1..KC4; lane/stratum.py): S4 = [1] at both primes (workstation); requests ST1, ST2, ST3 (top strata) and S1R2 (rung 2, stratum 1) registered. L2's non-unit = artefact of the W_n pivots on KC1 = 0 (exact identity). PLEASE CANCEL LT, LTQ, L3 (they cannot give [1]) | since last: identity found and checked, line check g = 4 (4.1x better) | next: S3 locally with other formulations, read ST answers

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
