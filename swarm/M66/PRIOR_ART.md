Last updated 2026-11-22 00:45 by the brief writer of M66 (Claude Opus 5.5)

# M66 prior-art check: the stage-10 obstruction at general (non-invariant) axis-type jets (I16)

Question (orchestrator and user, 22 Nov 00:24): exploration lane on `rounds/R9/IDEAS.md` I16, aimed at Theorem G / G*
[6493f896], [d9e8e3c6] and their finite inputs (AXG'_L) [1da07e86], (AXG_10) [2d14d9a0], (A*_L) [2a32ce71]:
the stage-10 (and stage-L) obstruction at general axis-type jets with W(0) != 0 in the terms round 9 found for the
invariant ones (count, triangular structure, functionals, canonical image, count model), and what it says about
(AXG_10) / (A*_10).

## Closest earlier attempts

- **M32 (round 7)** `swarm/M32/theorem.md` Sec. 3-4. Theorem G from (AXG'_L); re-centring Lemma 5, Prop. 6 (stage
  L+1 forces a tangent vector of Z_L with d(P + u11) = -2 s2 (T - tau)); the parity split and the linearised odd
  system M(e), square at stage 9; (TR_9). Count after constant-pivot elimination over a fixed 2-jet: 11 equations in
  9 unknowns at stage 9. Slices G9c-e `[1]` at fixed rational 2-jets; they miss Y' (K20).
- **M36 (round 7)** `swarm/M36/theorem.md`, `result.md`. A second real component Y' of the stage-9 axis-type
  variety with strain, off the symmetric type, also over elliptic 2-jets (certified: Krawczyk at two jets; (AXG'_9)
  refuted, [57782af9]). Lemma 1: with the 6-jet fixed, stages <= 12 are linear in levels 7..L, and the stage-9 fibre
  has 23 = 14 + 7 + 2 affine directions (levels 9, 8, 7). This is I16's "9 fibre directions" (7 + 2), measured in
  float. Count 14 - 11 = 3; stage 10 has 25 equations in the 14 variables (so the count 14 at stage 10 was already in
  M32's exporter). Stage-10 defect rho_10 in [4.7e-7, 3.7e-3] at 186 real points of Y' (float); direct stage-10
  searches found nothing with W != 0 and strain. Y' meets the symmetric type {P = u11 = 0} in a real curve (C6).
  Exact model with (P, u11) symbolic: 20 equations in 22 variables, degree up to 19, hopeless.
- **M37 (round 7)** `swarm/M37/theorem.md`, `result.md`; referee_round3 M37. Lemma H (the 2-jet is a tangent vector
  of H^2 plus two constants), Lemma C (first integrals of all orders), Prop. T (the 2-jet part of the re-centring
  tangency; T.2: Theorem G needs only that no curve of Z_L with strain is tangent to the velocity v), Prop. F,
  Theorem G* and (A*_L). Prop. T fails at 44 real jets of Y' and holds on a curve C of Y', where stage 10 still fails
  (defect ~1e-4; float). The referee: A vanishes on every invariant jet, so (A*_L) contains (AX)(i); (A*_9) false.
  Exact two-parameter slices meeting Y' (TS9e, TS10e: no answer after 22 h at 149-261 GB; TS10h, BS10 cancelled;
  `knowledge/attempts.md`, section (AXG_10) / (A*_10)).
- **M38 + MS10a/u/w (rounds 7-8)**: stage-10 numerical searches at points of U far from symmetry, about 370k runs, no
  zero, isolated zeros not excluded (K25; [b4e9106f]).
- **Invariant sector, round 9**: M63 (stage 10 = the re-centring condition at invariant crossing jets [d23b8cb5];
  z-exponent triangularity [584ee5f0]; five functionals [f306189d]; I16 is its Sec. 10 I-b), X39 (canonical image at
  every stage [eaaacfba]; the pooled engine `swarm/X39/review/ref_pooled.py`), M64 (gauge u = N/W and T-D syzygy
  [d3987f71]; count model `strata.py`; its general-jet line is I16's bookkeeping, heuristic, `result.md` Sec. 6.2),
  X40 (closure, K72). K71: the structure gave meaning and counts, no decision.
- **Y' as a pitchfork branch** (M40 `result.md` Sec. 6 step 5; M56 `result.md` Sec. 3; M65 `result.md` Sec. 4,
  unrefereed): at stage 9 the odd system is square, so non-invariant branches may leave the invariant family along
  H = {det M = 0}; never checked that Y' is such a branch. M65 Sec. 2.2 and N3 (unrefereed): in the general family
  the leading pivots should be complex numbers (strain s1 + i s2, Hess_perp chi), definite over R; an isotropy audit
  of Y' and of (A*_L) is suggested.
- K28 (scope): at general jets re-centring along e_z sees 21 of the 28 stage-10 conditions; the other 7 (z-free rows)
  were not examined.

## What is new

The counts are not new (M32's exporter: 11 at stage 9, 14 more at stage 10; M36's 23 directions; M64's
bookkeeping). Nobody computed the obstruction structure at non-invariant jets: the image of the fibre directions on
the z-type rows, its z-exponent filtration and pivots, explicit functionals, the canonical image at higher stages,
the general form of the re-centring identity (d23b8cb5 is proved at invariant crossing jets only; M37's Prop. T is
its 2-jet projection), the odd-sector linearisation at stage 10 at invariant jets (the stage-10 analogue of M32's
(TR_9) and of the pitchfork picture), or the real/complex structure of the general pivots (M65 N3). These, and what
they imply for (AXG_10) / (A*_10), are new. The count itself is now settled at sample jets by the first test below.

## Expected failure mode

- The same as K71: an explicit structure that gives meaning but no decision. (AXG_10) and (A*_10) contain (AX)(i):
  their restriction to half-turn-invariant jets IS (AX)(i) (A = 0 on invariant jets), the open bottleneck (K63). No
  general-jet structure decides (AXG_10) without deciding (AX)(i); the most a lane can give is a reduction of the
  non-invariant part.
- Y' has no exact description (image of high degree, many sheets; M36 C2, C3) and the exact two-parameter slices
  did not finish (TS10e). Statements on Y' far from the invariant family will be pointwise (numerical or certified
  at points) unless a structural argument covers all jets.
- Counts are expected dimensions (K9): the margin 11 on non-invariant 3-folds says nothing about emptiness.
- Numerics at real jets: float64 gives wrong ranks there (K46); use exact or multiprecision data (the first test used
  40-digit rationals of M36's certified jets).

## Cheapest decisive first test (run; 47 s in all)

`swarm/M66/prior/general_pooled.py`: the X39 referee's pooled engine with the parity restriction dropped and the
general axis-type 2-jet (P, h, u11, u12, u21) (M36's frame, h = -T). At general 2-jets levels 3 and 4 must be solved
jointly (the stage-4 condition Phi_0 is odd and constrains the 3-jet). It assembles all linearised equations of
levels L-3..L-1 at a 4-jet, takes the kernel (the fibre over fixed levels <= L-4, M36 Lemma 1) and its image on the
rows of Phi_(L-4). Logs: `prior/run1_general_and_inv.txt` .. `run4_complex_loci.txt`, driver `prior/run_all.sh`.
Measured (exact ranks over Q at rational points, or mod a 61-bit prime where said; as statements for all jets CLAIM):

1. **I16's count holds.** At random general 4-jets (two seeds), stages L = 8, 9, 10, 11: the fibre has 9 directions
   (dim ker = (L + 4) + 9; at L = 10: 23, M36's number); the z-free rows are always filled (7 of 7 at L = 10: the 7
   conditions K28 left open never obstruct); the z-type image has rank 7; cokernel 3, 8, 14, 21.
2. **Triangular in the z-exponent**: ranks on the rows with z^c, c >= 1, 2, 3, 4: 7, 4, 2, 0, i.e. 3 + 2 + 2 at
   c = 1, 2, 3 and nothing at c >= 4 (invariant: 2 + 1 + 1, M63).
3. **Invariant jet split** ((h, g, s) = (2, 3, 2), invariant 4-jet): invariant part 4 (2 + 1 + 1), odd part 3
   (1 + 1 + 1); cokernels invariant / odd: 0 / 3 (stage 8), 5 / 3 (stage 9), 5 / 9 (stage 10), 12 / 9 (stage 11).
   So the odd sector is square at stage 9 (3 + 3 functions, U12) and has 9 new functions at stage 10.
4. **At M36's two certified real jets on Y'** (hyperbolic jet A, elliptic jet E; 40-digit rationals, levels 3-4
   re-solved; stage-9 control |Phi_5(y)| ~ 1e-35): fibre 9, rank 7 (singular values sv_7/sv_1 = 2.8e-2 and 1.7e-1,
   sv_8 ~ 1e-14), cokernel 14. The jets' own Phi_6 modulo the image has relative residual 5.2e-2 and 5.0e-2: their
   6-jets do not extend to stage 10. This reproduces M36's rho_10 > 0 at the certified jets with an independent
   engine (numerical: float least squares on exact data).
5. **Strata** (stage 10): the total rank stays 7 at every special 2-jet tested (S = 0; s2 = 0 with u11 != 0; h = 0;
   h = P = 0; W = 0; symmetric-type 2-jet with non-invariant 3-4-jets). What changes: on S = 0 (u11 = 0,
   u12 + u21 = 0) the filtration is 7, 2, 0 (nothing at c = 3); mod a prime = 1 mod 4, on the isotropic strain cone
   u11 = +-i s2 it is 7, 3, 1. Reading (CLAIM, points): the c = 3 block is pivoted by the complex strain s2 + i u11,
   rank 2, 1, 0 as |S|^2 != 0, isotropic, S = 0; over R it drops only at S = 0 (M65's N3 prediction). The fibre
   jumps to 10 on W = 0 and on the complex cone h^2 + P^2 = 0 (P = +-i h), to 11 on h = P = 0 (Hess_perp chi = 0).

## Required reading

- `knowledge/INDEX.md` and in full K5, K9, K28, K45, K71, K72, K7, K20, K25, K46; `knowledge/attempts.md`, sections
  "(AXG_10) / (A*_10)" and "Q5".
- Facts (`swarm/sw facts show <id>`): 6493f896, d9e8e3c6, 1da07e86, 57782af9, 2d14d9a0, 2a32ce71, ab73d952,
  773c608c, b4e9106f; d23b8cb5, 584ee5f0, f306189d, eaaacfba, 7ba570a5, 97381efd, d3987f71, 892a2711, e6dbe69f.
- `swarm/M32/theorem.md` Sec. 3-4; `swarm/M36/theorem.md` (all), `result.md` Sec. 1; `swarm/M37/theorem.md` Sec. 1,
  3, 3a, 4; `swarm/ORCH/referee_round3.md`, sections M36 and M37; `swarm/M63/result.md` Sec. 2-5, 9-10 and
  `swarm/M63/review/ref_engine.py`; `swarm/X39/structure.md` Sec. 2 and `review/ref_pooled.py`; `swarm/M64/result.md`
  Sec. 1.1, 6; `swarm/M18/theorem.md` Lemmas 1-2; `swarm/M40/result.md` Sec. 6; `swarm/M65/result.md` Sec. 2.2, 7
  (N3; unrefereed); `rounds/R9/IDEAS.md` I16, I5, U2, U11, U12; this file's `prior/`.

## Recommendation

Launch. The question is well posed as an exploration once two things are changed:
- The count part is answered (first test above): the lane starts from it and does not re-derive it.
- "Should stage 10 decide (AXG_10)?" is partly mis-posed: (AXG_10) and (A*_10) contain (AX)(i) on the invariant
  family, where the margin is 2 and the question is walled (K63, K71); on non-invariant 3-folds the count gives 14
  functions (margin 11), which says nothing about emptiness. The brief therefore asks what the NON-invariant part of
  (AXG_10) reduces to, with (AX)(i) kept as an explicit hypothesis, and for the structure (named obstruction, the
  general re-centring identity, the odd sector at stage 10 near the invariant family, Y', the strata S = 0, W = 0,
  h = P = 0, the complex pivots of M65 N3), not for a decision.
Given up: the count model as a goal in itself (done, except on the strata where the fibre jumps); pressure at
stage 11 (I16's last sentence); any cluster or mod-p campaign (the user ranks ideas above them; TS10e shows the cost).
