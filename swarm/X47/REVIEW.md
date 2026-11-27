Last updated 2026-11-27 09:43 by the referee of X47 (Claude Opus 5.5)

# Review of X47: (AX0)(i) at stage 10 over Q by the one-prime lift at 65521

X47 (Astra/Codex, target lane, 26 Nov 23:37 to 27 Nov 08:45, several turns, ended at its context limit) asked for
(AX0)(i) at stage 10 over Q (ea4faafd, Theorem A0's only open input, 881d8f5d; R11 I101) in model J, in two pieces:
(A) h s g1 != 0 (M48's 17-row core) and (B) the plane h = 0 (M48's native core). Files read: `MISSION.md`,
`result.md`, `theorem.md`, `NOTES.md`, `cluster/README.md`, the four cluster logs `rounds/R11/cluster_out/X47_*` and
their `JOBS.md` rows, and the scripts behind every cited log (line by line: `native.py`, `plane.py`, `scaled.py`,
`supp.py`, `bcert.py`, `cluster/bplane.py`, `bpoint.py`, `sverify.py`, `hchart.py`, `hregular.py`, `hcdeflate.py`,
`hregci_global.py`, `h32flat.py`, `h32relation.py`, `hcwall_thin.py`, `h24runit.py`, `h24rflat.py`, `h24graph.py`,
`gsecond.py`, `gthird.py`, `aleftq.py`, `aplane.py`, `cluster/hfamily.py`; the others for their inputs and outputs).
The referee's scripts and logs are in `review/`; `review/ref_reruns.txt` lists every rerun with its command, time and
hashes.

Summary. Piece B is proved over Q: I reproduced BPLANE end to end on the workstation (6 min; both certificates
byte-identical to the cluster's), verified both identities with a second, independently written engine (Singular,
`verify2_sing.py`, with fault controls), checked the gcd with my own standard-library code, and reran the four special
fibres. The exact Cramer circuit D(h, s) g1^2 in the ideal over Q[h, s] is correct, so every piece-A jet over Q-bar
lies over the curve D(h, s) = 0 (D nonzero, not expanded). Of the lift at 65521 the following strata are closed and
checked: jet infinity over the parameter torus, the bounded finite s-edge, the bounded finite h-edge (two valuation
arguments, the order-4 simple-root chart, the two walls and the graph at z = 1/24) and the rank-two sheet of the
bounded finite g1-edge; the integral torus stratum is closed by the mod-p UNIT (CLAIM level). Every rerun reproduces
the lane's logs. Open: the g1-edge rank drop and its z-unit part, the h,s and other guard corners, parameter poles and
mixed jet infinity, and (over Q) the curve D(h, s) = 0. (AX0)(i), hence Theorem A0, is not yet proved.

## Verdicts

1. **Piece B over Q: no (AX0) stage-10 jet with h = 0 and s g1 != 0 over Q-bar, in model J** (`theorem.md`, "Piece B
   over Q"; `result.md` row 1). Chain: (a) `native.py` exports model J at h = 0 over Q (j48 `build_raw(10, '0',
   'sym', 0)`, nine monomial pivots in s and s g1: equivalent on s g1 != 0); regenerated, row hash 8518e7e7 = the
   cluster's. (b) `plane.py` solves g1 from s g1 + 16 z^2 - 2 z (so z != 0, 1/8) and eight further unknowns whose
   coefficients are s-powers times products of z, 8z - 1, 24z - 1, 32z - 1 (I checked the elimination: each step
   substitutes f cf^d at v = -rest/cf, divides only by guards; the direction "jet => residual zero" is all that is
   used). (c) `scaled.py`: k3v0 = u/s, k3v1 = v/s, then each row is s^(off) times a polynomial in t = s^2 (parity
   asserted termwise): a jet gives a zero of the twelve F_i with t != 0. (d) BPLANE 30677661: two identities
   D_j(z) t = sum C_ij F_i in Q[z, t, u, v] (rhs exponent (1, 0, 0) = t; in M55's printout "t" is the line parameter,
   here z). Referee: the generator reproduces system c3f5e5da; the full local rerun reproduces both certificates
   byte-identical (b9bb1939, 12ba9092; content 9325475a, e88b049f), both VERIFIED by cert_line.verify with controls;
   Singular's `verify2_sing.py` (no shared code) verifies both (remainder 0) and fails both fault controls
   (`review/v2sing.txt`). (e) gcd: `review/ref_gcd.py` (no flint) divides each D exactly by
   z^11 (8z-1)^9 (24z-1)^4 (32z-1)^8 (312z+1)(3z-5), confirms each multiplicity is exact, and shows the quotients
   (degrees 426, 439) coprime by a gcd of degree 0 mod a 62-bit prime with p-unit end coefficients (Gauss). (f) The six
   loci: z = 0, 1/8 contradict s g1 = 2z(1 - 8z) != 0; z = 1/24, 1/32: the stage-9 native rows (a subset of the
   stage-10 rows: j48 appends every level's compatibility rows also in a full step) give [1] over Q with s inverted
   (Singular std over Q, rerun: 11 s, 7 s); z = -1/312, 5/3: t^2 and t lie in the specialised F-ideal over Q (rerun).
   **ACCEPTED (exact, relative to model J, i.e. X29's exporter driven as in M48).** Evidence: `review/ref_reruns.txt`,
   `review/v2sing.txt`, `review/ref_gcd.txt`; cluster log; `plane_special.txt`, `bexception.txt`.

2. **Piece A over Q off a curve: D(h, s) g1^2 lies in the ideal of the 17-row core over Q[h, s, x, z, w, g1], D a
   nonzero polynomial** (`theorem.md`, "Exact fallback line" and "Generic two-parameter base"). The adjugate argument
   is right: with M = A[R, C] (1769 square) and cofactors adj(M) e[R] on C, zero elsewhere, the pivot rows give D e[R];
   each of the 77 other rows r has a verified left relation d_r A[r, C] = sum b_ri A[i, C], d_r e[r] = sum b_ri e[i]
   with d_r != 0, so d_r (residual_r) = 0 and the residual vanishes (domain). I read `aleftq.verify` (every pivot column
   of every relation is checked, and the rhs) and `aplane.py` (bivariate entries rebuilt from the Q core, every output
   monomial asserted to be a row of the line system, rows specialise coefficientwise at h = 3, the same 77 relations
   verified in Q[h, s]); flint mpoly division raises unless exact (tested). D(3, s) != 0: det A(3, s0)[R, C] =
   1676251574 mod 2^31 - 1 at s0 = 1710794921. Rerun: identical (aleftq 5 s, aplane 71 s, both modular controls).
   Consequence: every piece-A zero over Q-bar has D(h, s) = 0. D is a determinant circuit, not an explicit polynomial
   (degree <= 22997 in s on h = 3); nothing is known about its zero set. **ACCEPTED (exact, relative to model J).**

3. **Inputs** (`theorem.md`, "Inputs"). `coreq107.py` rebuilds the rational core (sha256 a8059a6b, 37 s), and its 17
   rows reduce to the mod-65521 core as a set (rerun). The integral torus stratum uses the UNIT of model J at 65521
   (charts AN and B, ec049f39 and 43c16443, joined by M83 Lemma S) through M83 Lemma U (a residue argument). Correct
   use; the UNIT itself is a reproduced msolve computation, CLAIM in the graph, so this stratum is closed relative to
   it. **ACCEPTED as stated (relative to the mod-p UNIT).**

4. **Jet infinity over the parameter torus** (`theorem.md`, "Jet infinity above the parameter torus"; `xinf.txt`).
   Weights (5, 1, 4): the coordinate maximising -v(x_c)/w_c gives a chart with integral y and v(tau) > 0. Charts x and
   w: the tau = 0 systems are UNIT mod p (residue argument). Chart z: tau^5 in Ibar + (tau^6) (T1 with k = 6 after
   multiplying by the unit 1 - tau a), and the 64-element basis over Q satisfies (G'0)-(G'3) (T2f by Lemma G''); then
   Proposition F (2e47fe33) gives tau^6 = 0. Rerun with M107's scripts on my own core pickles: identical (three charts,
   4-prime reconstruction, verify107 all True, Singular second engine for T1). **ACCEPTED (exact at 65521).**

5. **Bounded finite s-edge** (v(s) > 0, h, g1 units, x, z, w integral; `theorem.md`, "The s-edge"; `sverify.txt`).
   The 62-element basis G of J = I + (s^5) (Kummer cover (3, 2, 4), guard weight 4) is monic and p-integral, a
   Groebner basis over Q (verifyGB 1; a corrupted copy 0), every generator of J reduces to 0 (pruning terms divisible
   by the ten monomial members of G is legitimate: they lie in (G) over Z_(p)), and msolve's reduced basis of Jbar
   equals G mod p coefficientwise. Lemma G'' then gives T2f, and, by its own conclusion J_q = (G)_q, also
   s^4 in J_q at every q above p; since s^4 (1 - s a) lies in I_q, T1f holds with k = 5 and Proposition F gives
   s = 0. Rerun: identical. **ACCEPTED (exact at 65521).** A Singular std of Jbar from scratch (a second engine for
   (G'3)) did not finish in 1200 s (1.26 GB; `review/sing_t1.txt`); (G'3) rests on msolve's basis alone, with T1
   following from Lemma G'' itself.

6. **Bounded finite h-edge** (v(h) > 0, s, g1 units, x, z, w integral; `theorem.md` from "The first blow-up at h=0"
   to the end; `result.md` row 5). Checked step by step:
   - (a) b = s g1 + 16 z^2 - 2 z has v(b) > 0: the h = 0 rows with s g1 b inverted are [1] mod p (`hchart.txt`).
     Hence z and 8z - 1 are units.
   - (b) The chart v(b) < v(h) is empty: the (h, b) fan of all rows (`faces.chambers` in `hchart.py`) has the single
     break ray v(h) = v(b), so the open cone v(h) > v(b) has one initial ideal, which forces z = 1/24; rows 0 and 7 of
     the strict transform lie in (z - 1/24, b) and their 2 x 2 normal matrix at the residue has determinant
     -9 s^10/163840 (a unit), so z - 1/24 = b = 0, contradicting b != 0 (`hnormal.txt`). So a = b/h is integral.
   - (c) Simple-root open ((24z - 1)(32z - 1) a unit): row 7 has w-derivative L = z(24z-1)(32z-1)s^4/16, a unit;
     after h = L^2 H, w is the formal root and the other rows start at H^2 with H^2-coefficients q_i E (row 5 a guard
     unit times E; `hregular.py` asserts the cancellations). T1 at order 4 reduces (two cancellation lemmas, checked
     above: R[H] is a domain and E != 0) to H in a thin ideal mod H^2: msolve basis of 467 elements, Singular reduce 0
     (`hcdeflate_reg.txt`). T2 at order 4: the H-adic graded pieces are R, R, R/(E), R/(E, A_1..A_10), all
     p-torsion-free: R/(E) as R/pR is a domain and E mod p != 0; for the top piece `hregci_global.py` verifies
     q_7 A_i - q_i A_7 = E L_i (exact flint division, p-integral, q_7 a guard unit), so K = (E, A_1, A_7); its image mod
     p has height 3 everywhere (D != 0: two coprime projected generators in (z, s, a); D = 0: dimension 0, length 440),
     so it is a regular sequence in the regular local rings of R/pR, every mod-p syzygy is Koszul and lifts, and R/K is
     p-torsion-free. Proposition F closes the open.
   - (d) P/h is integral at both walls: the first normal rows are F_i = P U_i + h V_i(h) (exact); with P inverted
     the wall systems are empty mod p, so P = 0 in the residue; at z = 1/32, U_0 is a guard unit times a p-unit
     (asserted in `h32flat.py`); at z = 1/24 the common zeros of the U_i are exactly the graph a = -1/(27 s),
     w = (s^-2 + 5)/432 (`hannwall.txt`). The pole of P/h over that graph is excluded by formal uniqueness
     (`hann_wallpole.txt`: the 3 x 3 Jacobian of U_0, U_1, U_6 in (z, w, a) is 1/78517370880 = 2^-27 3^-2 5^-1 13^-1
     times an s-power, a p-unit; `hann_pole_graph.txt`: compatibility polynomials divisible by E, E_a and V_0 equal
     p-units times s-powers times K); I re-derived the argument (the root over Q[x, s, 1/s, 1/K][[d]] has P = 0, the
     map from L_0[[d]] is injective, Hensel uniqueness at the actual zero gives P = 0, a contradiction).
   - (e) Wall z = 1/32: chart with r eliminated by U_0. T1 relative at order 2 from HWALL2 (relative_T1 = 1; I
     regenerated its input 01645226 with the current generator, whose later fix touched only the 1/24 branch). T2:
     graded pieces S/(P, c) and S/(P, c, B_i) = S/(P, c, B_0, B_12) (`h32flat.py`, `h32relation.py`: P prime since
     its w-coefficient -8 s delta and constant part are coprime; p, P, c and P, delta, c regular; the second-group
     identities are E-divisible after projection, and delta-regularity and p-regularity of S/(P, c) remove the
     inversions), height 4 mod p (delta = 0: dimension 0, length 84; delta != 0: coprime projections and the x-pivot-zero
     section of length 440).
   - (f) Wall z = 1/24 off the graph (alpha = 27 s a + 1 != 0): row 6 solves r (its r-coefficient is D_r, and
     D_r = -alpha/27 on the wall; guards s, z, 8z - 1, 32z - 1, D_r, not 24z - 1). T1 relative at order 2 (577-element
     basis, H reduces to 0; input fda0c7a2) and T2 from R/(E) and R/(E, B_0, B_11) with height 3 (`h24rflat.py`; its
     dimension test inverts only these guards, so it covers the wall).
   - (g) The graph alpha = 0, r integral (`h24graph.py`, read line by line): the residue lies over the six roots of
     F = 369360 s^6 + 29070 s^4 + 327 s^2 + 14 (two cubics mod p, squarefree) with K(x, s) = 0; all 17 rows vanish at
     h = 0 on the exact graph over Q[s]/(F) for every r; the (x, s) minor of rows 0, 6 (s-derivative at fixed alpha) is
     a nonzero constant in each cubic field, the 3 x 3 minors in (x, s, h) generate (1) in F_{p^3}[r]; Ũ_0 = (24z - 1)
     times a guard unit, every Ũ_0 Ṽ_i - Ũ_i Ṽ_0 is divisible by E with a guard-unit quotient at i = 6. The formal h = 0
     solution through the graph and the polynomial difference identity with a unit 3 x 3 minor force h = 0.
   All the scripts above were rerun from a regenerated core: identical output. Second engine for the decisive mod-p
   T1 steps (`review/sing_t1.txt`): Singular std from the msolve input itself gives T1 = 1 at the 1/24 wall (577
   elements, 233 s); on the simple-root open it did not finish in 900 s, but agrees with msolve on the slices
   z = 13, 17, 1/3 (36 elements each); the wall-1/32 T1 (HWALL2, 12.6 GB) is msolve only. **ACCEPTED (exact at
   65521).** It does not use HSTRICT3, HANN3 or HREG4FLAT.

7. **Bounded finite g1-edge** (v(g1) > 0, h, s units, x, z, w integral; `theorem.md`, "The finite g-edge" and
   "Rank-two closure"). (a) z in m forces W = w - h^3 s in m: dividing the z = g1 = 0 rows by W and inverting h s W
   gives [1] mod p (`goff.txt`). (b) On the sheet z = W = g1 = 0 every row vanishes; with n = (z, W, g1), rows =
   M(x, h, s) n + sum_{d >= 2} F_d(n) (expansion kept to degree 6, enough: the lowest degrees are at most 4,
   `gcone.txt`). I re-derived the step: at a centre of normal rank two with V_j a unit, t = n_j/V_j has the least
   valuation, two rows with a unit complementary minor give n = tV + t^2 E with E_j = 0, and, since F_d(V) = 0
   identically, each row yields grad F_d(V).E + F_{d+1}(V) = 0 in the residue field. `gthird.py` adjoins these 17
   affine equations in the two free components of E: [1] in each chart V_g, V_z, V_w (rerun; msolve control on the
   g chart in `gthird_control.txt`). **ACCEPTED (exact at 65521)** for residues with z = 0 and normal rank two. Not
   covered: rank drop (V = 0, a curve; and the finite set where all cross-product multipliers vanish), the z-unit part
   of the edge (T1 at order 2 there, from `gpure.txt`, is not rerun; T2 missing).

8. **Partial fans and the residual table** (`faces.txt`, `triple.txt`, `mixed.txt`, `hscorner.txt`, `hszfan.txt`,
   `glowrank.txt`, `greduce.txt`, `gpure.txt`). Not rerun. The method (an empty initial system mod p closes a cone of
   a Newton fan; integer hulls, rational slopes) is sound in principle, but the completeness of the fans and the
   individual closures ("every isolated pole with the other parameters units closes", "z residue 0 or 1/8 at the h,s
   corner", the cone counts) are internally checked only. **CLAIM.** Missing: a rerun of `faces.py`, `triple.py`,
   `mixed.py` and an independent check of the fan enumeration.

9. **The lane's cluster readings** (`result.md`, "Failed variants"). HSTRICT3: normal form of h^3 is one nonzero term
   (h^3 itself, confirmed locally by the lane's HANN3 probes): order 3 fails on the whole strict chart; superseded by
   verdict 6. HWALL2: wall 32 relative T1 = 1 (used in 6e); wall 24 inconclusive (constant guard 217 iv^4 - 1 from the
   shadowing loop, which I confirmed in the old `at24`; `at32` uses comprehensions, whose names do not leak).
   HREG4FLAT: no reconstruction at 7936 bits; superseded by the complete-intersection argument. HANN3 never ran on the
   cluster. All four readings **correct**. Cluster-result checks: addendum A.

10. **What is proved over Q for (AX0)(i), and what remains for Theorem A0.** Over Q-bar (relative to model J): no
    (AX0) stage-10 jet with h = 0 and s g1 != 0 (verdict 1), and none with h s g1 != 0 and D(h, s) != 0 (verdict 2).
    So (AX0)(i) is open only over the curve D(h, s) = 0 of piece A (g1 = 0 is outside (AX0), s = 0 is the
    conclusion). The lift at 65521 that would settle all of piece A at once now has these strata closed: integral
    jets over the torus (relative to the UNIT), jet infinity over the torus, the bounded finite s- and h-edges and the
    rank-two z = 0 sheet of the bounded finite g1-edge (verdicts 3-7). It still needs: the g1-edge at rank drop and
    with z a unit; the corners (h, s), (h, g1), (s, g1), (h, s, g1) with bounded jets; parameter poles; mixed jet
    infinity with a nonunit parameter. Theorem A0 (881d8f5d) remains conditional on (AX0)(i).
    Use of the lifting lemmas: every closed stratum uses Proposition F with (T1f) mod p and (T2f) (2e47fe33, the family
    form of cec55bc5's Corollary T; here A = Z_(p) and all parameters are ring variables, the guards inverted), with
    (T2f) from Lemma G'' (s-edge, jet infinity) or proved directly (h-edge: p-torsion-freeness of each H-adic graded
    piece, R/(E) because R/pR is a domain and E mod p != 0, the complete-intersection pieces by Koszul lifting), or no
    lift at all (residue UNITs, unit normal matrices, formal uniqueness, the rank-two sheet). M83's Lemmas U and S give
    the torus. Theorem L (0ccb5a02) and Propositions K and V (0a191581) are not used. All uses are correct.

## Errors and overstatements

1. `result.md` first paragraph and `theorem.md` cover table: "Piece A is closed on the parameter torus". For integral
   jets this rests on the mod-p UNIT of model J (ec049f39, 43c16443), a reproduced msolve computation that the graph
   holds at CLAIM; say "closed relative to the UNIT at 65521".
2. `theorem.md`, cover table, row "One or more parameter poles, all three jet coordinates integral": "Every isolated
   pole with the other parameters units closes" and the fan counts are internally checked only (verdict 8).
3. `theorem.md`, "Generic two-parameter base": "an explicit D(h,s) certificate at the g-edge". D is a determinant
   circuit, not an explicit polynomial; as a Lemma C' certificate it gives T1 at order 2 only off D mod p = 0, which
   has not been computed.
4. `theorem.md`, "The first blow-up at h=0": "by the initial equations on the open cone in hchart.txt" cites only the
   representative (2, 1); the claim for the whole open cone v(h) > v(b) rests on the fan in `hchart.py` (one break
   ray v(h) = v(b), printed in `hchart.txt`). Correct, but say so.
5. `rounds/R11/JOBS.md` (orchestrator rows, append-only; not edited): the BPLANE OUT row writes the gcd in t
   ("t^11 (3t-5) ..."); the variable is z = k3v3 (t = s^2 is the target). The HSTRICT3 OUT row misread D1 = 0 as a
   zero normal form; the NOTE of 11-27 02:19 corrects it.
6. `cluster/README.md`, BPLANE: "the large certificates retained by the orchestrator". They are not needed for
   checking: `cluster/bplane.py` regenerates them byte-identical in 6 minutes on three cores (verdict 1).

## Graph changes

- New fact **23824c47** "(AX0)(i) on h = 0 over Q (X47)" (finite statement, part of d5c9a75c): proved, exact |
  ACCEPTED (verdict 1).
- New fact **6957894c** "(AX0)(i) off the curve D(h, s) = 0 over Q (X47)" (finite statement, part of ea4faafd): proved,
  exact | ACCEPTED (verdict 2).
- New fact **d4dedf66** "Strata of the one-prime lift of (AX0)(i) at 65521 (X47)" (lemma, group (AX0)(i)): proved,
  exact | ACCEPTED (verdicts 4-7); notes on the integral torus stratum (verdict 3) and the open strata.
- d5c9a75c "(AX0)(i) on the lines s = 1, s = 2, h = 1 and on h = 0": open -> partial (its h = 0 part 23824c47 is
  proved); note.
- ea4faafd "(AX0)(i)": open -> partial (parts 23824c47, 6957894c); `missing` rewritten (only D(h, s) = 0 of piece A is
  open over Q; the lift's open strata); note.
- ec049f39, 43c16443 (charts Q != 0, Q = 0): notes (over Q off D(h, s) = 0 by 6957894c; their UNIT closes the
  integral torus stratum of the lift, d4dedf66); ec049f39's `missing` narrowed to the curve D(h, s) = 0.
- 881d8f5d "Theorem A0": note on what of its hypothesis is now proved.
`swarm/sw facts check` passes.

## Knowledge changes

- K84 (`knowledge/methods.md`): rewritten to add the complete-intersection (T2) route (exact few-generator coefficient
  ideals of the top H-adic piece with full residue height replace a basis over Q; HREG4FLAT's 466-element
  reconstruction failed at 7936 bits), the cancellation of a common order-two coefficient that reduces an order-k T1
  to membership of H in a thin ideal, the adapted wall charts with relative T1 ((c z - 1) h^k adjoined), the formal
  uniqueness argument for a pole over a graph, the second-order normal equations at a rank-two sheet, and a generator
  pitfall (a for-loop over exponent tuples rebinding generator names made a guard constant). Index line.
- K67 (`knowledge/methods.md`): two bullets: a plane that reduces to a line (piece B: guard equation, z-pivots, the
  sign parity t = s^2, two K65 certificates, an exact gcd of six linear factors); the left-relation Cramer circuit
  (D(h, s) target in the ideal from a square minor and verified sparse left relations, without expanding D or the
  cofactors; 71 s). Index line.
- `knowledge/attempts.md`, (AX0)(i): a line for X47 and its review; the closing "Over Q" line rewritten.
- `knowledge/review_log.md`: section "Referee of X47 (27 Nov)".

## Ideas and unexplained observations

Added to `rounds/R11/IDEAS.md`:
- I101: state set (tried by X47: partly).
- I106 (new): shrink D(h, s) = 0 over Q by independent Cramer circuits (another target, support or column order) and
  K67's resultant test mod p: if two circuits share no curve, piece A reduces to finitely many (h, s) points. This
  route needs no lift and bears directly on Theorem A0.
- I107 (new): the remaining strata of the lift at 65521 (g1-edge rank drop and z-unit T2; the h,s corner in its
  pivot sector; guard corners, poles), with the lane's first tests.
- U43 (ledger): X47 adds the same pivot walls 24 k3v3 - 1 and 32 k3v3 - 1 in model J ((AX0)): in the native h = 0
  elimination (piece B) and as the h-edge's row-7 w-derivative z(24z - 1)(32z - 1)s^4/16; observation extended.
- The lane's own observation (several infinity fans meet the balance v(s) + v(g1) = 4 v(h)) is recorded in I107's
  entry rather than as a regularity (necessary conditions only, mod p, unrefereed).

## Open ends

- No pending cluster requests (all four X47 requests ended; HANN3 was never submitted and is superseded).
- Smallest next steps: I106's first test (a second Cramer circuit at h = 3 with another target or support and the
  gcd of the two line determinants mod a prime: minutes); I107 (the g1-edge rank-drop normal schemes; the z-unit
  order-2 coefficient ideal).
- The fans of verdict 8 need a rerun before any of their closures is used.
- The BPLANE certificates on the cluster and in the group pool can be deleted (regenerable byte-identical,
  verdict 1); the orchestrator decides.

## Addendum A (2026-11-27 09:43): cluster-result check of BPLANE (30677661) and HSTRICT3 (30679652)

- **BPLANE.** Log `rounds/R11/cluster_out/X47_BPLANE/BPLANE_30677661.txt`, OUT row 11-27 00:15 and NOTE 00:16.
  Input: the job generated its input itself; the committed generator regenerates native10 (b86768f4, row hash
  8518e7e7), the support (28c9108d) and system.json c3f5e5da, as logged. Code: checkout 357cc25f+dirty; bplane.py,
  native.py, plane.py, bcert.py, scaled.py, M55's cert_line.py and recon_fast.py, M48's j48.py are unchanged between
  357cc25f and HEAD (supp.py changed only in its case-A branch; the B support hash agrees). Reading: two "IDENTITY
  VERIFIED ... rhs (1, 0, 0)" lines (rhs t = s^2), negative controls "detected", VERIFIED file sha256 b9bb1939 and
  12ba9092, 192 primes, deg D 460 and 473, gcd factorisation and "Remaining gcd ... degree 0". Reproduced locally
  byte-identical and verified by a second engine (verdict 1). Grade: **ACCEPTED**; facts 23824c47, d5c9a75c,
  ea4faafd changed.
- **HSTRICT3.** Log `rounds/R11/cluster_out/X47_HSTRICT3/HSTRICT3_30679652.txt`, OUT row 11-27 00:52, NOTE 02:19.
  Input 776ebba1 regenerated locally by `cluster/hfamily.py --write-only` (same hash; hfamily.py, hthick.py, hchart.py,
  edgeforms.py unchanged since the job's checkout 8f3f209c); msolve -g 2 -l 2 exact basis of 565 elements; Singular
  `D1 = rem3==0` = 0 and `remainder_terms = size(rem3)` = 1: the normal form of h^3 is one nonzero term. The OUT row's
  reading ("zero normal form gives T1") is wrong, the NOTE's ("not zero; T1 at order 3 fails") is right. Meaning: a
  lower bound (order >= 4 somewhere on the strict chart); no fact rests on it. Grade: reading **correct as corrected by
  the NOTE**; no graph change.
