Last updated 2026-11-26 14:03 by the batched short referee of M101 and M102 (Claude Opus 5.5)

# M101 review: the face s = 0 (R11 I84, I87), prior-art check without a lane

Refereed: `PRIOR_ART.md` (items 1-4, Sec. 4 T1-T6, Sec. 6) and `prior/`. The user decided on 26 Nov that no lane is
launched. Evidence words: `rules/COMMON.md`. My scripts and logs: `review/`; every run through `swarm/sw run M101`
on cores 12-15, at most two at a time (about 25 core-minutes in all).

Summary: the check's computations reproduce. Of its three named weak points, the first is closed: the free family's
level-7 part at s = 0 is exactly e7_0 (exact on the Q-model; already in M63's accepted verdict 6), so Lemma 2 holds at
s = 0 and Pi is constant on the s = 0 families wherever h g != 0. The second (one engine) is answered for the facts
that matter. The column identity of item 1 holds in a second engine (the M96 referee's, from the definitions), where
it is the stream s(Im zeta^7). The span facts behind the reduced Cramer rule hold there at random rational jets,
including the coefficient -3 of e_122. The point tests themselves stay on one jet engine. The third (no E_A orbit
tested) stands. One mis-identification (Errors 1) and three understatements (Errors 2-4). New fact 634ee970.

## Verdicts

1. **Column identity at s = 0** (item 1, T1): on M56's Q-model, o7_1 + 6 o7_2 - 20 o7_3 + 6 o7_4 = -1920 h (e_311 -
   e_131) plus entries on the rows 500, 320, 140, on all 28 rows, identically in the 33 even coordinates and h, g.
   **ACCEPTED (exact; two engines).**
   - Rerun `prior/s0_columns.py` (59 s): output identical. The printed jet-free entries add up by hand (row 311:
     120(g + 4h) - 120(g + 32h) + 1440h = -1920 h; row 131: -480h - 120(g + 12h) + 120(g + 32h) = 1920 h; rows 302,
     122: 360 - 360, -1080 + 1080).
   - Second engine (`review/ref_s0_columns.py`, `.txt`, 0.1 s; the M96 referee's code loaded unchanged): the odd
     level-7 kernel element s(Im zeta^7), completed through level 8 at the invariant background (3-jet symbolic), has
     a zero stage-8 column and the z-type stage-9 part 6720 (2h + s) (x^3yz - xy^3z), nothing else on z-type rows. At
     s = 0 this is 13440 h (e_311 - e_131) = -7 x (-1920 h)(e_311 - e_131), with the factor -7 of g(Re zeta^7) =
     -7 x o7_0 (75e0c575's note). Completions differ by odd level-8 kernel elements, which are z-free ((T1)), so the
     comparison mod the z-free rows is convention-free.
   - With (T1) (ACCEPTED, identity in s): Z lies in col C at every jet with s = 0, h != 0.
2. **Lemma 2 at s = 0; Pi constant on the free family** (item 1). For s = 0, h g != 0: K(y), kappa^T M and Pi(y)
   are the same at every point of the free family; I87's term 13440 h t (kappa_311 - kappa_131) is identically zero.
   **ACCEPTED (exact).**
   - The weak point named by the check (the family's level-7 part 2h e7_0, "observed on slices") is closed:
     `review/ref_family_s0.py`, `.txt` (exact over Q on the Q-model, 87 s). The stage-8 even rows have a constant
     Jacobian in level 7 of rank 2 (kernel e7_0, e7_1 and two more at s = 0); the stage-9 rows cut that kernel through
     the constant level-8 block (rank 3) to a 9 x 4 matrix W whose non-zero rows are triangular with pivots 30 g,
     -2880 h, 2880 h on e7_1 and the two others, and whose e7_0 column vanishes identically. So the level-7 part of
     every direction is a multiple of e7_0 where h g != 0, and e7_0 is a direction. This is also M63 REVIEW verdict 6
     (ACCEPTED): "also at s = 0, h g != 0, where it is g(Im zeta^7)".
   - Then Lemma 2's proof (M96 `theorem.md` Sec. 2) goes through: (i) from verdict 1; (ii) M changes along the
     family by t dM/de7_0 + w_6 dM/de8_6 ((T3)), and at s = 0 dM/de7_0 = D/(2h) has its columns in Z ((T3): D lives
     on the rows 500, 320, 140, 311, 131 with rows 311 + 131 = 0, an identity in s; T1's print: D at s = 0 has row
     311 = -13440 h on q11 only); (iii) as written.
   - Needs h g != 0 (W's pivots), not only h != 0 (Errors 2). Closes K45's open item at s = 0 for h g != 0.
3. **The s = 0 identity in general form** (Sec. 6): for s = 0, h != 0 and every kappa in K(y): kappa_500 = kappa_320
   = kappa_140 = 0, kappa_311 = kappa_131 and q (kappa.c_P - kappa.c_u) = 5 k104 F1 + 4 k113 F2 + 3 k122 F3 +
   2 k311 F4 + 3 (k302 - 3 k122 + 8 h k311) G, G = [x^3 z^3](Phi_6). **ACCEPTED (proved; exact as a level).**
   - My derivation, shorter than the check's sketch: apply kappa^T to (RC) at y itself (d23b8cb5 with M40 Lemma 1;
     M(y) does not involve level 9). The left side is kappa.c_P q - kappa.c_u q. On the right, kappa^T R Phi_6 =
     5 k104 [x z^5] + 4 k113 [x y z^4] + 3 k122 [x y^2 z^3] + 3 k302 [x^3 z^3] + 2 k311 ([x^3 y z^2] + [x y^3 z^2]),
     by (T1) and verdict 1. Rewritten with l1..l4 at s = 0 (f306189d) this is the formula. Neither (LK) nor Lemma 2
     (ii) is needed. All terms are coordinate functionals of f306189d's s = 0 left kernel of A, so both sides are
     independent of the level-9 and free coordinates (h g != 0).
4. **Span facts at s = 0** (T5): e_311, e_131 and e_302 - 3 e_122 lie in the span of the odd columns of levels 6-8,
   identically over Q(e3_*, e4_*, h, g), and at every jet where h G0 != 0 (the maximal minors found are
   c h^4 e3_3 G0 and c h^5 G0). At s = 1, e_311 and e_302 - 3 e_122 do not. **ACCEPTED (exact; two engines, the second
   at sample jets).**
   - Rerun `prior/s0_span_bareiss.py` (0.6 s): identical output. Read: fraction-free Bareiss with exact `fmpz_mpoly`
     division (an inexact step would raise); a target is in the span iff appending it keeps the rank; one non-zero
     maximal minor at a jet makes the generic statement hold there. Sound.
   - Second engine (`review/ref_s0_span.py`, `.txt`, 3 s): W = all odd first-order perturbations of levels 6-8 that
     solve the linearised level-6..8 equations at an invariant background through level 4 (random rational 3-jet,
     4-jet, h, g); V = their stage-9 columns. Each element of W is a tangent vector of M40's jet space with a zero
     column on stages <= 8, so V lies in col C, whatever M40's normalisation of the higher levels. At two random jets
     with s = 0: dim W = 10, the stage-7 and stage-8 columns of W vanish, dim V = 6, and V contains e_500, e_320,
     e_140, e_311, e_131 and e_302 + c e_122 for exactly c = -3 (searched over c in [-12, 12]). Controls at the same
     jets with s = 3/4 and 1/2: e_311 and e_302 - 3 e_122 are not in V, e_311 - e_131 is.
5. **The reduced Cramer rule at s = 0 and its corollary** (item 2, item 3's first sentence): for s = 0, h g G0 != 0,
   kappa_311 = kappa_131 = 0, kappa_302 = 3 kappa_122 for every kappa in K(y), hence q S (1, -1)^T = L' (F1, F2,
   F3)^T, L' = [5 k104, 4 k113, 3 k122]; if moreover q != 0 and F1 = F2 = F3 = 0, then (1, -1) lies in Pi(y) (no rank
   assumption): y lies in E_A. **ACCEPTED (exact).** Verdicts 3 and 4 combined. The corollary: L' F' = 0 gives
   kappa.(c_P - c_u) = 0 for all kappa in K(y), so c_P - c_u lies in col C.
6. **G0 = Omega_0 / (-13440 h)** (T6, graded CLAIM mod 53 by the check). **ACCEPTED (exact, by hand).** M63's
   Omega_0 = -6720 h (2 [x^2]u_y + 3 [xy]u_x - 20 h q) (M63 REVIEW verdict 6, ACCEPTED), and the Q-model's extras give
   [x^2]u_y = u1_200 = e3_1, [xy]u_x = u0_110 = -2 e3_2, q = 2 u2_200 = -2 e3_3 - 4hs. At s = 0: Omega_0 =
   -6720 h (2 e3_1 - 6 e3_2 + 40 h e3_3) = -13440 h G0, identically. The guard of verdicts 4-5 is Omega_0 = 0, the
   locus where rank A drops at s = 0 (f306189d).
7. **Point tests** (T2, T3, T4): rank C = 26, dim K = 2, rank L' = 2, the identity, constancy on the family, at 2703
   jets of 8 slices mod 53, 65519, 65521 (M40's engine), and the off-cover span tests mod 2^31 - 1. **CLAIM**,
   consistent with verdicts 1-5.
   - My own code at the rational orbits (`review/ref_s0_identity.py`, `.txt`: the M96 referee's `ref_identity.py`
     with the s = 0 checks added; the same jet engine as the check; about 9 min). 11 rational orbits: (1, 22, 0),
     (13, 8, 0) mod 53 (the check's slices; 8 orbits, 2 on H), and the new slices (3, 5, 0) mod 17 (1 orbit; (2, 9, 0)
     and (1, 4, 0) have none), (5, 8, 0) and (-4, 9, 0) mod 65519 (1 each). All pass: (RC) solved, Lemma 2 (iii) at
     two random family points, M96's (CR) with F4 (true at s = 0 since kappa_311 = 0), kappa^T R A = 0, the span facts,
     the reduced form, rank L' = 2, G0 != 0. None is in E_A (as the check says: about one F_p-point of E_A per
     component, K54).
   - rank L' = 2 and rank C = 26 at every jet: observed only.
8. **The guard locus** (T6 second half): at random jets on G0 = 0, s = 0, rank C = 25 and e_311, e_302 - 3 e_122 not
   in col C (mod 2^31 - 1, 4 jets, one engine). **CLAIM.** Not rerun. Whether the cover meets Omega_0 = 0 at s = 0 in
   E_A is not known.
9. **(ii-a) at s = 0** (item 3): where s = 0, h g q Omega_0 != 0 and rank L' = 2, the first target at stage 10 is:
   at no jet of E_A do the coordinate of (F1, F2, F3) on ker L', F4 and G vanish together. Three functions on E_A.
   **Accepted in outline.** It is verdict 5 with f306189d's s = 0 left kernel (where Omega_0 != 0 a stage-10 jet
   exists iff F1 = F2 = F3 = F4 = G = 0; F5 = -Omega_0 G). It sharpens 4fdfb117's localisation and lists no point of
   E_A (K88). Missing for ACCEPTED: rank L' = 2 on E_A (observed off E_A only); "finite modulo the free families" is
   M92's outline (verdict 2 there).
10. **I84: the chain method at s -> 0** (item 4). Nothing escapes at E_A ends; there is no analogue of Lemma L. The
    ends with q != 0 are regular limits, and only the Gamma ends (q -> 0, q/s bounded) are unexplained. **Accepted
    in outline** as a reading of M92 REVIEW verdicts 1, 2, 4 and K45 (no new computation). The s-pivots of M70's EC9
    (`swarm/M94/elimpivots.txt`: e3_0 with -24 s, e4_0 with 96 s^2, ...) belong to the chart that holds e7_4 (K45);
    the even Jacobian in the s = 0 coordinates has rank 28 (CLAIM, M92). "A near-failure of (i) can accumulate at an
    E_A end only if the limit fails the first target": heuristic, as labelled.
11. **Recommendation** (no lane; I84, I87 not carried over): agreed. I87's premise is false, and what replaces it is
    proved here. I84 has no question that changes a plan; the Gamma ends are kept as a ledger line (Ideas below).

## Errors and overstatements

1. `PRIOR_ART.md` item 1, parenthesis: the combination "is the s-type harmonic level-7 direction, M96 Sec. 5's idle
   direction (2h+s) g(Re zeta^7) + s s(Im zeta^7) read at s = 0". The idle direction at s = 0 is 2h g(Re zeta^7),
   whose stage-9 column is z-free (the M96 referee's check; U38). The combination has the z-type content of
   -(1/7) s(Im zeta^7), the stream part of the idle direction alone (verdict 1). The computation is unaffected.
2. `PRIOR_ART.md` item 1 heading and Sec. 6 ("closes K45's open item ... for h != 0"): the constancy of Pi on the s = 0
   families needs h g != 0 (verdict 2: pivot 30 g); Z in col C needs only h != 0.
3. `PRIOR_ART.md` "weak points" (as relayed by the orchestrator) and item 1 ("on s = 0 the family's level-7 part is
   d7 = 2h e7_0, K45"): K45 does not prove it, but it is proved (M63 REVIEW verdict 6; verdict 2 here). Understated,
   not wrong.
4. T6 graded "CLAIM mod 53": the identity is exact by hand (verdict 6). Understated.

## Graph changes

- **New fact 634ee970 "Odd system and Cramer rule on the face s = 0 (M101)"** (lemma, group Q2 invariant jets,
  proved): (a) verdicts 1-2, (b) verdict 3, (c) verdicts 4-6; evidence exact | ACCEPTED (verdicts 1-6) and CLAIM
  (point tests, verdict 7); depends on 75e0c575, d23b8cb5, ae63ff29, f306189d and the tools.
- **75e0c575** (Odd system at invariant stage-9 jets ... (M96)): the note "At s = 0 ... need not lie in col C: a
  candidate mechanism ..." replaced by a pointer to 634ee970 (Z stays in col C where h != 0).
- **6cde18ab** (Stratified Cramer rule ... (M96)): a note on s = 0 pointing to 634ee970.
- **4fdfb117** (Theorem 1, restricted container form): a note: at s = 0, F1 = F2 = F3 = 0 forces E_A, and the first
  target over E_A is three functions (634ee970; verdict 9, outline); "Missing" unchanged.
- `swarm/sw facts check` passes.

## Knowledge changes

- **K45** (methods.md; index line): the s = 0 sentence "Whether Pi depends on the free coordinates at s = 0 is open"
  and the "candidate mechanism" clause replaced: at s = 0 the family's level-7 part is e7_0, Z stays in col C (a
  level-7 combination carries -1920 h (e_311 - e_131)), so Pi is constant on the s = 0 families where h g != 0
  (634ee970); evidence and source updated.
- **K71** (mathematics.md, Scope): "g = 0 and s = 0 predicted only" -> s = 0 proved (634ee970: F4, F5 drop out where
  Omega_0 != 0), g = 0 predicted only.
- **K88** (mathematics.md, Scope): one sentence: at s = 0 the first target over E_A is three functions (verdict 9);
  listing E_A stays the wall.
- `attempts.md`, (AX)(ii-a) first target: a line for M101 (I87 with I84: premise refuted, the s = 0 Cramer rule;
  where it stopped; scope).
- `review_log.md`: rows for K45, K71, K88 and the attempts line.

## Ideas and unexplained observations

- `rounds/R11/IDEAS.md` **I87**: tried by M101's check: did not work as posed (premise false: Z stays in col C; t does
  not enter); what replaces it worked (634ee970). Not to be carried over.
- **I84**: tried by M101's check: answered in substance by M92 and K45 (no rank drop in the e7_0 chart; E_A ends are
  regular limits). Not to be carried over; the one unexplained piece is the new ledger line U39.
- **U39 (new)**: E_T's ends on Gamma = {s = 0, q = 0} (44 of M92's 120 witness ends, q/s bounded). Their limits have
  nr2 = 0, where the (ii-a) second target excludes a stage-10 limit only if ni2 != 0. Whether such ends carry
  near-failures of (i) is the s-edge of I56. Kept as a ledger line under I56's goal, with a numerical first test
  (r = -2 ni2 and the orders of F1..F5 at the limits of M92's 44 Gamma ends).

## Open ends

- Stage 10 at the certified real E_A jet 5b284e96 (F1, F2, F3 there, and L' F' = 0): the only test of the identity at
  an E_A jet; needs a float stage-10 evaluator at s = 0 (about half a day, the check's estimate). Optional.
- rank L' = 2 on E_A, and the locus Omega_0 = 0 on the s = 0 cover (rank C = 25 there?): not studied.
- No cluster request is pending.
