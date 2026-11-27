Last updated 2026-11-27 02:44 by the referee of X45 (Claude Opus 5.5)

# Review of X45: the g0-edge of (AX)(i) at 65521 by valuations

X45 (Astra/Codex, exploration lane, 26 Nov 22:24 to 27 Nov 02:11, three turns) asked whether the g0-edge of M93's lift
of M88's W11ALL (0ff527cf) at p = 65521 can be closed by a pointwise valuation argument in M40's model (R11 I98, I83),
stratum by stratum, and whether the method transfers to another edge (I99). Files read: `MISSION.md`, `PRIOR_ART.md`,
`theorem.md`, `result.md`, `strata.md`, `NOTES.md`, every script behind a cited log, `cluster/README.md`, the cluster
logs `rounds/R11/cluster_out/X45_*` and their `JOBS.md` rows. The referee's own scripts and logs are in `review/`
(`ref_reruns.txt` lists every rerun with command, time and hash).

Summary: the bounded-stratum valuation theorem is correct and complete. I re-derived every step, reran all exact
checks (identical output), tied the lane's rational stage-10 rows to M40's engine at four more primes, checked the
descent to the free-zero section and U35 row by row over Q with my own code. Both cluster units pass the
cluster-result check and reproduce locally; Singular agrees on slices. What the lane established for the lift at
65521: on {v(g0) > 0} with bounded M40 low jet and h, s units, every counterexample has kappa_6 and W2 in m (CLAIM, one
prime); the ordinary part of the corner h = g = 0 is excluded (CLAIM); on the h0-edge the stratum with integral raw
coordinates reduces to the native plane h0 = 0 (d8c90967). Left: kappa_6 = W2 = 0 (a whole residue family survives),
poles of the low jet, the h-corner's exceptional loci, the s-corner and parameter infinity.

## Verdicts

1. **The finite-order passage** (`theorem.md`, "From nominal equations to the witness slice"). A point of the raw
   conditions of qexp's L = 11 export with g0 != 0 gives a harmonic jet with T, D zero through degree 7 (8da8c3b8,
   M71 Proposition E). With u* = N/W and M64's identities (d3987f71: u*.B = 1, u*(F) = 0, W^2 [u*, B] = T A',
   W^2 div u* = -D, the syzygy), the lowest syzygy degree gives 2 d_y tau = d_z d; f of degree 9 with d_z f = tau,
   2 d_y f = d exists (integrate in z, then a polynomial in x, y), and u = u* + f A' has u.B = 1 exactly and bracket
   and divergence zero through degree 8. I re-derived both corrections (also the second one for nominal L = 10: B.R = 0,
   div R = -B.grad(div u), the horizontal field v). Truncation to chi of degree 10 and u of degree 9 is consistent with
   M40's stage-10 rows (u.B - 1 through degree 9, bracket and divergence through degree 8; read off `rows_q.py`'s
   `residual`). The low jet is u*'s, so it is canonical. The K45 section: on h g s != 0 the 28 x 19 stage-9 matrix has
   rank 14 = the rank of its 14 non-free columns, its kernel projects onto the five free coordinates and F1..F5 kill
   it (f306189d, exact; referee point check `review/ref_descent.txt`, 6 rational points). ACCEPTED (proved).
   Evidence: hand derivation re-derived by the referee; f306189d, d3987f71, 8da8c3b8.

2. **The exact inputs** (`theorem.md`, "Integral rows, slopes and rank"; `rows_q.py`, `audit.py`, `rank.py`,
   `rank_intrinsic.py`, `compare10.py`). Rerun on a scratch copy: identical output and pickle hash (b657716b). The 28
   stage-5..9 rows equal M56's Q-model coefficientwise; the 12 stage-10 rows equal M40's native engine at 65521 (lane)
   and at 65519, 65497, 67108859, 67108837 (referee, `review/ref_compare10_primes.txt`). Denominator LCMs 960 / 5760 / 1
   (Omega) / 1920 (F1..F5): integral at 65521. All 40 rows are jointly affine in the levels 6-9 coordinates (so
   F_i(y_lo, b + t k) = F_i(y_lo, b) + t dF_i.k exactly, with dF_i.k independent of b); F1..F5 have no level-9
   variable; Omega and F1..F5 agree with M63 Sec. 5 and M97's `u35.py`. A k0' = 30 g E and [g^0] A k1 = kappa_6 E;
   the g^0 and g^1 coefficients of delta_i = kappa_6 dF_i.k0' - 30 g dF_i.k1 are (0; 0, 0, 1200 P3, -4800 (h+2s) P3,
   2240.3600 h s P5 - 400 Omega_0 P3) over Q; E_5(0,1,0) + 4 P3 = 4 g X. My own script re-derives k1 (its e8_3 entry
   from row (9,(4,1,0))) and checks 13108f34 row by row over Q (`review/ref_u35_rows.txt`). Minors at g = 0: the
   12-minor 28278471496166277120000 h^3 s^3 = 2^47 3^8 5^4 7^2 h^3 s^3, the 14-row divided minor
   1696708289769976627200000 h^3 s^3 = 2^49 3^9 5^5 7^2 h^3 s^3 (Bareiss, exact), units at 65521 for h, s units.
   Test A in a second, coordinate-free engine (M103's definition engine): 12 unit pivots, residual = 15 W_x times a
   rank-1 matrix with a unit entry. ACCEPTED (exact, computer-assisted; relative to the lane's rational rows, which
   equal M56's Q-model at stages 5-9 and M40's engine at stage 10 modulo five primes).

3. **The valuation theorem** (`theorem.md`, Statement and "The two exclusions"): at a place above 65521, g in m, low
   jet in O, h, s, kappa_6 units: v(g^2 e7_1) = 0, v(g e7_1) < 0, v(P5) >= v(g). Read line by line. The 13-column
   minor is kappa_6 times the 12-minor (column operation with k1), so b' = y - t k(g) has v(b') >= min(0, v(t g^2));
   for i <= 4, dF_i.k(g) = delta_i / kappa_6 lies in g^2 O by P3 = g X; if v(t g^2) > 0 everything reduces to a native
   g = 0 stage-9 jet with F1..F4 = 0 and h s kappa_6 != 0, which Z_0's core covers (its pivots: constants, monomials
   in h, s, and (monomial) x kappa_6 for e5_1, e6_2, read in `swarm/M97/prior/z0lib.py`; F1..F4 free of the g = 0
   free set); the cited Z_0 inputs 2644417c, 4bfa8567 are M97's. If v(g e7_1) < 0 and P5 is a unit, H(b') has
   valuation >= min(0, v(t g^2)) > v(t g) = v(t dH.k(g)) (2240 . 3600 = 2^10 3^2 5^3 7 is a unit), so H != 0.
   ACCEPTED (proved) as an implication from Z_0 over the algebraic closure of F_65521 (98b7cf3a, CLAIM, used at
   65521); the exclusion of a unit P5 with v(g e7_1) < 0 needs no Z_0.

4. **The two-link coordinates for every kappa_6** (`theorem.md`, "The two-link coordinates"). y = b + w k1 + t k0',
   A y = M (b, V, U) with M = [A_s, E, D], V = 30 g t + kappa_6 w, U = g w; the S-minor is a unit for h, s units
   whatever kappa_6, so b, V, U are integral, g^2 t = (g V - kappa_6 U)/30. I re-derived the four residue equations
   f_i(b) + V B_i - U J_i/30 and the fifth H(b) + V B5 - U J5/30 - beta T/30 = 0 with T = w P5, g T = U P5, hence
   res(U) res(P5) = 0. `wall.py` encodes exactly these residues (eq9: wall(f) + V [LAST] + U [g^1](df.k1); eq10:
   V [g^1](df.k0')/30 - U ([g^2] delta + alpha X|_0)/30). ACCEPTED (proved).

5. **R2 (kappa_6, h, s units, P5 in m): WALLPK** `[1]` at 65521 (job 30668865). Cluster-result check (addendum A).
   Reproduced locally (master-ws, `-l 44`, 100 s, 3.95 GB); Singular `[1]` on the slices (3, 7), (11, -5) of the plain
   input, while the control without the kappa_6 guard is positive-dimensional (`review/ref_slice_singular.txt`).
   CLAIM (one prime, the lift's prime; cluster-result checked).

6. **R1 with W2 a unit.** U = 0 branch: KU2ndW2g16 `[1]` (job 30669864; addendum A), reproduced locally with `-l 44`
   (3.7 s) and with exact `-l 2` (3.3 s); Singular `[1]` on two slices, control without W2 positive-dimensional.
   P5 = 0 branch: `double_projection.py`, `double_small.py`. The 2x2 minors of the four equations affine in e3_1 are
   necessary even where the affine rank drops; the resultants in e4_4 with the 22-term equation (coefficient
   const . h^2 L4, L4 = 3h^2 + 3hs + 2 e3_3) lie in the ideal; the transported W2 guard is nonzero on L4 != 0; the
   projected ideal (156a4944, length 138) is finite; its basis added to the 11 equations gives `[1]` (7b14634c; the
   tiny system's inverse variables reuse the names zg0, zg1, but the 11 equations carry no guard rows, so there is no
   clash); L4 = 0 gives `[1]` (96e70ee8). Rerun: identical hashes and answers; Singular `[1]` on the plain KP2ndW1 at
   (3, 7) and (11, -5). Argument ACCEPTED; the units are CLAIM (one prime; exact F4 for KP, `-l 44` and `-l 2` for KU).

7. **The corollary: kappa_6 and W2 in m** (`theorem.md`, Corollary; `result.md` first paragraph). With verdicts 3-6:
   kappa_6 a unit leaves only res(U) = 0 (Z_0) or res(P5) = 0 (WALLPK); kappa_6 in m with W2 a unit leaves KU or KP.
   W2 here is the g^0 part of [x^2] W on the symmetry line, a 25-term polynomial in levels 3-4 (`wzero.py`, rerun).
   CLAIM at 65521 (one prime), argument ACCEPTED.

8. **R1, kappa_6 = W2 = 0 ("higher-order zero").** Both projected systems vanish identically on e3_3 = 0,
   e4_4 = h^3 s with the other entries free (`r1_affine.txt`, rerun); at (3, 7) the unguarded systems are
   positive-dimensional (`r1_sample.txt`; Singular dim 3 for KU2ndA1 at (3, 7)). So no residue unit can close this
   stratum; it needs a transverse (next-order) argument. Accepted as stated: an obstruction to the method, not a
   counterexample (exact at one prime and one point; the family identity exact mod 65521).

9. **R3 (a low coordinate with a pole).** On the unit-hs EC9 chart, bounded core coordinates force all lows but e5_1
   to be integral and v(e5_1) >= -v(g) (`core_low.txt`). For a pole of e5_1 alone with kappa_6 a unit: M is free of
   e5_1, (b, V, U) = B0 + z B1, the U-entry of B1 at g = 0 is -kappa_6/30 (`slope_proof.txt`, rerun: 4 (3 e3_0 -
   e3_2 + (h - s) L)), and the fifth equation, affine in z with z-free coefficients, gives P5/g = (T/z)/(U/z) in O: I
   checked this step. So the residue test "EC9 at g = 0, P5 = 0, h s kappa_6 != 0" is necessary; the slope identities
   that make the three slopes multiples of P5 are mod 65521 (`low_pole_identity.txt`), not re-derived. I83's chart
   misses these branches (g e6_2, g^2 e7_1 have the pole of e5_1): checked. Accepted in outline (the slope-by-g step
   of `strata.md` R3 is not detailed enough to check); the (3, 7) sample `[1]` is CLAIM (rerun, 8e9eb1d2); the global
   test is unfinished (45 s locally); core poles and kappa_6 in m with a pole are open. FIBRE gave no count (both
   contractions stopped at 58 GB): unfinished, not a result.

10. **R4, the ordinary h-corner** (h, g in m, s a unit, low jet in O, s kappa_6 (24 e3_3 - 1)(32 e3_3 - 1)
    (4 e3_3 s - 3 e3_0) a unit). The direction q (e7_5 = s, ...) has A q in h O^28 exactly (`corner.py`, rerun); at
    h = g = 0 its F1..F3 slopes vanish and its F4 slope is 7680 s (4 e3_3 s - 3 e3_0); the 13-row minor with the D
    column is 60 times the 12-minor -30684105356083200000 s^2 (24 e3_3 - 1)(32 e3_3 - 1)(kappa_6/120) (rerun); with
    the F4 row and the q column (zero at h = g = 0 except its F4 entry) the 14 x 14 determinant is a unit, so b,
    tau = g^2 (e7_1 - 12 s e7_5)/kappa_6 and e7_5/s are integral. The residue system (stage 9 with -30 D tau, F1..F3
    with J_i tau) is encoded by `corner_wall.py` (rerun, ecb09fcd); `hsmall.py` eliminates with pivots whose factors
    are 24d - 1, 32d - 1, d, 8d - 1 only (d and 8d - 1 are units because kappa_6 s = -60 d (8d - 1) there) and gives
    `[1]` (411c96f0, exact `-l 2`, rerun 9.6 s). The residue system contains tau = 0, so c4630cbc is not even needed.
    Argument ACCEPTED; the unit CLAIM at 65521. The exceptional loci (24d = 1, 32d = 1, 4ds = 3a, kappa_6 in m) and
    low-jet poles at the corner are open.

11. **R5 (s in m; parameter poles).** Named and priced, not attempted: the s0 edge needs M101's e7_0 section and a
    native rank computation, parameter infinity a weighted projective chart. Accepted as a status.

12. **D3: the h0-edge.** At a place with h0 in m, g0, s0 units and all 28 raw qexp coordinates integral, reducing the
    raw W11ALL rows (export 5ea8f2d2, M88 REVIEW l. 40; coefficients integral at 65521, no h0 in a denominator by Fact
    E) lands on the native plane export (f33e0798 = d8c90967's raw): `transfer.py` (rerun after regenerating the plane
    export, 26 s) matches all 85 native rows up to units of F_65521[g0, 1/g0], plus one duplicate. d8c90967's core uses
    monomial pivots in g0, s0 only. ACCEPTED (exact transfer, proved argument) as an implication from d8c90967 at
    65521; the exclusion itself is CLAIM. Raw-coordinate poles and g0 in m (R4) are not covered.

13. **13108f34 over Q** (D1's (I4)-(I5)). The g^0 and g^1 identities hold over Q on the lane's rational rows, for the
    F_i (lane) and row by row (referee's own script). ACCEPTED (exact, relative to the rational rows of verdict 2).

What is new: the bounded-stratum lemma without (N), at one place above p (319e2825 was over R under (N)); the
divided 14-minor (the rank drop at kappa_6 = 0 is not a loss of divided rank); the residue-unit closures of R1 (W2 a
unit), R2 and the ordinary h-corner; the residue family e3_3 = 0, e4_4 = h^3 s at kappa_6 = W2 = 0; I83's chart missing
single-pole branches; the h0-edge transfer (I99's first half).

## Errors and overstatements

No mathematical error found. Precision points:
1. `theorem.md` l. 45 ("identities over Q before reduction"): exact for the lane's rational rows; that these are M40's
   stage-10 rows over Q rests on agreement modulo primes (65521 in the lane; five primes with this review).
2. `result.md`, R4 row: "computed by inverting s, kappa, 24e3_3-1 and 32e3_3-1" omits that the ordinary open also
   needs 4 e3_3 s - 3 e3_0 a unit (the F4 slope pivot); `strata.md` R4 states it correctly.
3. `result.md`, R3 row ("The EC9 g=0 equations plus P5=0 with hs kappa inverted suffice"): the reduction of the three
   slopes to P5 is an identity mod 65521 only, and the slope-by-g step of `strata.md` R3 is not written out; fine for
   a test at 65521, but not a characteristic-0 statement.
4. W2 is the g^0 part of [x^2] W (`wzero.py` takes the coefficient of g^0); "W2 in m" means its residue at g = 0, which
   is the same thing, but `result.md` should say so.

## Graph changes

New facts:
- 00066630 "Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45)" (implication, proved,
  ACCEPTED; assumes 98b7cf3a and 1adf35ab).
- 1adf35ab "X45's residue systems at the g0-edge have no point mod 65521 (R1 with W2 != 0, R2, ordinary h-corner)"
  (finite statement, open; CLAIM, one prime, cluster-result checked).
- 20033f92 "The integral part of W11ALL's h0-edge above 65521 reduces to the plane h0 = 0 (X45)" (implication, proved,
  ACCEPTED; assumes d8c90967).
Changed:
- 13108f34 (U35): new evidence entry exact over Q, ACCEPTED (verdict 13); status open -> proved; `missing` rewritten.
- Notes on 319e2825 (its p-adic counterpart without (N)), 98b7cf3a (used at 65521 by 00066630), 68342c39 (test A in
  a second engine; the divided minor), 0ff527cf (what the lift at 65521 now has on two edges), d8c90967 (used by
  20033f92).
`swarm/sw facts check` passes.

## Knowledge changes

- K84 rewritten (methods.md and its index line): a bullet on the pointwise route (divided coordinates with a unit
  minor, exact chain identities over Q, a residue unit mod p; no (T2), no basis over Q) and where it stops (a residue
  family; low-jet poles); Scope and Evidence extended with X45.
- K45 rewritten in one sentence (Scope and index line): at h = g = 0 the extra direction e7_5 moves F4 (slope
  7680 s (4 e3_3 s - 3 e3_0)) and F5, not F1..F3, so it is not a free direction for the stage-10 functions there.
- `attempts.md`, (AX)(i): one line for X45.
- `review_log.md`: a section for this review.

## Ideas and unexplained observations

Set in `rounds/R11/IDEAS.md`:
- I98: tried by X45, partly worked (the bounded stratum closed at 65521 except kappa_6 = W2 = 0; residual strata
  listed).
- I83: tried by X45, did not work as posed: not needed for the bounded stratum, and as a chart it misses the
  single-pole branches (g^2 e6_2, g^3 e7_1 needed); its special fibre was unfinished at 58 GB.
- I99: tried by X45, partly worked: the integral-raw-coordinate part of the h0-edge is excluded by d8c90967 at 65521;
  raw poles remain (I99's first test, the back-substitution on M93's h0 charts, not run).
New: I104 (the single-pole class: the global residue test), I105 (kappa_6 = W2 = 0: a transverse obstruction along
the residue family).

## Open ends

- No cluster job of X45 is pending (FIBRE elements 0 and 2 stopped at their 58 GB cap, the rest cancelled; WALLPK
  g4, DOUBLE KP and double, HCORNER cancelled while pending, superseded).
- Smallest next steps: I104 (generation seconds; one modest exact solve); I105 (hours, local); the h-corner's four
  exceptional charts. A second prime is not needed for the lift (it is at 65521); WALLPK and KU rest on one engine
  (msolve) plus Singular slices, and KU also on an exact `-l 2` rerun.
- The R2 three-jet projection (`polar_projection.py`, de485780) crashed msolve master (SIGSEGV, 35 s): a solver
  fault on a valid input, not a result; not reported upstream.

## Addendum A (2026-11-27 02:44): cluster-result check of WALLPK g16 and DOUBLE KU2ndW2 g16

Reading: both answers are complete (`#length of basis: 1 element`, `[1]:`, "No solution"), characteristic 65521,
`-g 1 -l 44` (sound for a `[1]` at this prime: rules/CLUSTER.md), master builds master-spr (30668865) and master-v3
(30669864), both admitted (commit 0ae16f24, `qslib/msolve_passes.jsonl`). Inputs: the setup jobs 30668798 (checkout
a3be3282) and 30669861 (368a7478) regenerated every input on the cluster from the lane's generators and matched
`cluster/r2_hashes.txt` and `r1_hashes.txt`; the solve jobs re-checked the hashes as their generator step (-S). The
referee regenerated both from the current checkout: PK2 3af4bd22 -> PK2g16 9c1d5fda, KU2ndW2 08e700a9 -> KU2ndW2g16
247de1fd, identical. The generators changed after a3be3282 only in `rows_q.py` (f45e9a2), without changing the
pickle (hash b657716b both ways). Weights: the jet variables squared and the two Rabinowitsch variables at
exponent 16; a `[1]` of the weighted input is a `[1]` of the input (7ec0b7a5: the substitution is surjective over the
algebraic closure). Local reruns: verdicts 5, 6. Grade: CLAIM at 65521 (one prime), checked. Facts: 1adf35ab (new).
