Last updated 2026-11-21 13:59 by the brief writer of M64 (Claude Opus 5.5)

# M64 prior-art check: U3 / I9 / I19 (monomial pivots) and U2 / I8 (why stage 10)

Question as agreed (orchestrator and user): exploration lane on U3 and U2, aimed at Theorem 1 ((AX)(i) in full
strength). (1) Where do the monomial pivots come from (grading, scaling symmetry, torus action)? If such a structure
removed one parameter, what reduced statement follows? (2) Why is stage 10 the deciding stage? Part (1) first.

Scripts and logs of the first test: `swarm/M64/prior/` (`rawblocks.py`, `stageblocks.py`, `minors.py`, `scaling.py`
with their `.txt` logs; each runs in 30-80 s with `swarm/sw run M64 <script>`).

## Closest earlier attempts

**Gradings, scalings, weighted homogeneity (all negative for the full systems).**
- M32 (round 7): no weight vector with weight 0 on the symmetric coordinates makes even the stage-5 condition
  homogeneous (`swarm/M32/result.md` Sec. 4 item 4, `NOTES.md` "Direction 2").
- M46 (round 8): CORE10's 19 polynomials have no scaling symmetry ("three genuine parameters"); the B-tops (leading
  forms at infinity) have a 2-dimensional grading space (`swarm/M46/gradings.py`, `result.md` row 11, `NOTES.md` 06:20;
  not rerun by its referee).
- M48: the (AX0)(i) core has no scaling symmetry, only the sign symmetry (h, s, g1, k3v1) -> -( ) (`whom.py`,
  `symtest.py`, `result.md` row 2). M51 (checker) and M60 (`PRIOR_ART.md`): CORE10 has no weighted grading, also on
  h0 = 0. M52: the (ii-a) core has exponent-difference rank 9 of 10, the free direction being a6v, which sits in one row
  only, so no scaling reduces the plane to a line (`work/wh.py`, `result.md` Sec. 2, O2). X37 (`PRIOR_ART.md` item 4):
  the dilation grading is a mere rescaling on lines. X38 (`NOTES.md` l. 121) relies on M46 for the same point.
- K55 (M41): the only symmetry found, the parity (h0, g0, s0) -> -(h0, g0, s0) with a_n, s_j, ni_n odd and nr_n even.
- Weights used as monomial orders, not symmetries: K70 (Kummer-weighted F4: lines in seconds, planes not), M42/M46
  (weights at infinity), I18 (the M63 bigrading as weights; untried).

**The pivots themselves.**
- K42, CORE10 (`rounds/R8/cluster_out/M43_CORE10/core10.log`): 18 pivots, constants times monomials in (h0, g0, s0).
- M43 `rawpiv.py` and `swarm/M43/REVIEW.md` Error 1: s5v occurs in three raw stage-9 rows; s6v occurs only in three
  stage-10 rows and its column is a combination of the a7v and ni7 columns for all parameters (the a7v/ni7 minor is
  -13005619200 g0^5 s0), so s6v is free.
- M50, M62: an independent exporter gives the same 18 pivots once it uses qexp's c-jet pivot labels; with its own
  labels two differ by powers of g0. M62's pivot lemma (fact a4731932): unit-pivot eliminations generate I ∩ S
  whatever the pivot rows.
- M48 (`REVIEW.md` verdict 1): (AX0)(i)'s 18 pivots are constants times s, h, s g1, h s g1; k8v1 occurs in 6 raw rows
  always with coefficient const (2h + s) and in fixed proportion to k8v0, so it drops out (a free coordinate).
- M52 (`result.md` O2): (ii-a)'s pivots are constants times powers of h0, g0, 8h0 + g0; the non-unit factors L and
  N17 are affine in s1v.
- M63 (facts 584ee5f0, f306189d; `REVIEW.md` verdicts 4-7): on the jet side (M40's model) the stage-L free block is
  triangular in the z-exponent with pivots 8 s f_xxy (G), 8 (2h+s) psi_xxx (SH), -g n(n-1)(n-2) x^(n-3) (SB),
  -8 h k_xxy (K), (8/3) h s f_xxxy (X0) at L = 9, 10, 11, and the combination F8 = (2h+s) G - s SH has zero column.
  The lane proposed I19 (are CORE10's 18 monomials products of s, g, h, hs?) as the U3 test.

**U2 (why stage 10).**
- K7 (all cases, mod p); M40 `result.md` Sec. 5 (heuristic count, confirmed case by case: E_det a surface for (i), E_T
  a curve for (i) and isolated points for (ii-a), E_q a curve); M32 ("5 equations in 5 unknowns" at stage 9);
  M63 (exact cokernels 5, 5, 12 at stages 9, 10, 11 for h g s != 0; 6 where Omega_0 = 0 at s = 0, >= 6 at h = 0);
  I16 (predicted cokernel 14 at general, non-invariant axis jets; untested); K5 (no pointwise statement at stage <= 9
  at axis points without symmetry).

## What the first test measured (run 21 Nov, cores 12-15, 3 GB)

1. **No diagonal torus action, parameters included** (`rawblocks.py`): the exponent differences of all 55 raw
   conditions of M31's symbolic export (qexp, L = 10, (h0, g0, s0) symbolic) have rank 27 of 27 variables. Exact. New
   only in scope: earlier tests were on CORE10 (M46, M51, M60), not on the raw export.
2. **No uniform scaling with any lift** (`scaling.py`; CLAIM: one prime 32003, two points). M31's four degree-drop
   planes h0 = s0, 4h0 + 5g0 = 0, g0 = 2h0, 2h0 + s0 = 0 (`swarm/M31/result.md` Sec. 5 item 3) have normals in general
   position (every three independent), so a connected group of LINEAR maps of the parameter space that preserves the
   stage-9 cover acts by uniform scalings. Test: the factorisation pattern (degrees, multiplicities) of the
   characteristic polynomial of T = nr2 + c ni2 on the stage-9 fibre of CORE10 is an F_p-isomorphism invariant. At two
   random points of F_32003^3, lambda = -1 (K55, positive control) gives the same pattern; lambda = 2, 3, mu^2, mu^60
   give different patterns (e.g. 3 factors of degrees 11, 253, 272 against 7 factors with an F_p-point). So no uniform
   scaling (weights dividing 60) lifts to an F_p-isomorphism of the stage-9 fibres. New.
3. **The source of the monomial pivots is a filtration of the per-stage linear blocks** (`stageblocks.py`,
   `minors.py`; exact over Q). At stage w the unknowns first appearing are a_(w-3), ni_(w-3), nr_(w-3), s_(w-4);
   CORE10 pivots a_(w-3), ni_(w-3), nr_(w-3) and s_(w-5) there. Sort the raw rows T[i,j,k], D[i,j,k] by the middle index
   j (in M31's frame B0 = e_y: chi = Re(c_1 w) + ..., w = y + iz, c_1(0) = 1; so j is the exponent along the axis, the
   analogue of M63's z-exponent):
   - j = 0, D-rows: a_(w-3) with coefficient const s0 g0^k, ni_(w-3) with const g0^k (8m h0 + g0 + 8m s0), m = 1, 2, 3;
     every 2x2 (a, ni) minor is a constant times s0 g0^k (stages 7-10): the non-monomial part of the ni column is
     proportional to the a column.
   - j = 0 T-rows and the first j = 1 D-rows: nr_(w-3) with const h0 g0^k (monomial), besides s_(w-5) (jet-dependent).
   - the other j = 1, 2 rows: only s_(w-5), monomial (const h0 g0^k, k = 0, 1, 2, 2 at stages 7-10) on the j = 1
     T-rows, with factors 16h0 + g0 + 8s0, 32h0 + g0 + 16s0, g0 + 8s0 on the D-rows.
   - the other rows (T with j >= 2, D with j >= 3; 6 rows at stages 9 and 10): no top unknown, the obstruction rows.
     By their labels D[1,5,0], D[1,4,1] correspond to M63's [x z^5], [x y z^4] (M31's (x, y, z) is M40's (x, z, y) up
     to signs: symmetry line x in both, axis y in M31 by qexp's header, z in M40); not checked beyond the labels.
   - one dependent column per stage, at every stage 5-10: (w - 3) s0 [s_(w-4)] = 2 h0 [a_(w-3)] + s0 [ni_(w-3)], the
     analogue of M63's F8 = (2h+s) G - s SH, of M43's free s6v and of M48's k8v1.
   So the block of each stage is triangular in j with leading coefficients that are single monomials, the analogue of
   M63's structure in M31's coordinates (the identification is not proved); CORE10's 18 pivots are then these
   monomials multiplied by earlier pivots and divided by contents (fraction-free elimination). Not yet done:
   predicting each of the 18 exponents from this, and the dictionary (a, ni, nr, s_(w-4), s_(w-5)) <-> (G, SB, K, F8,
   X0) with its parameter-dependent change of basis.
4. **A prediction of the guard lines** (`minors.py`, `stageblocks.py`): at s0 = 0 every a-column vanishes (factor s0),
   so the monomial minors are lost and the ni coefficients become g0^k (8h0 + g0), g0^k (16h0 + g0), g0^k (24h0 + g0);
   the a-unknowns lose their own-stage pivot and must be taken from later rows, where their coefficients are
   jet-dependent, which is where M52's non-units sit (L in the a3v-coefficient of E0, N17 in the a6v-coefficient of
   c17). The first two linear forms are the guard line of (ii-a) (M52, K43) and the exceptional line of (ii-b) (K7,
   M54); at stage 5 the coefficient of s1v in the only condition D[0,0,1] is 16h0 + g0 + 8s0 (X37's
   "(16h + g) b1 = -g y2"). 24h0 + g0 = 0 has not been seen anywhere in the repository. Untested prediction: it is
   special for some (ii-a) or (ii-b) row at stage 9-10.

## What is new in the proposal

- Against M46/M48/M51/M52/M60: those tested diagonal weightings of finished cores. New here: the raw export with the
  parameters weighted (item 1), the non-diagonal uniform scaling (item 2), and the reading of the monomial pivots as a
  filtration of the per-stage linear problem in the export's own coordinates (items 3-4), which links CORE10, M48's
  core and M52's core to M63's jet-side structure.
- Against M63: M63 explained the pivots of ONE stage on the jet side and proposed I19; the export-side blocks, the
  dependent column per stage and the s0 = 0 linear forms are new.
- For U2: M40 counted its own three sets; a count across all K7 cases with M63's exact cokernels, the I5 consequence
  (a stage-9 criterion using k of the 5 obstruction dimensions fails on a set of expected dimension 3 - k) and an
  out-of-sample test (I16) are new.
- Not new and not to be redone: diagonal weighted homogeneity of the cores; weighted F4 (K70); the M63 structure
  identities (exact, ACCEPTED); I1 and I15 belong to X39 (Astra, briefed in parallel).

## Expected failure mode

- Part (1), parameter reduction: walled, for the natural symmetry classes. The two continuous scalings of the vacuum
  system (x -> lambda x; B -> mu B, u -> u/mu) and the rotations are used up by the normal form (B0 = u0 = e_z,
  curvature 1); K55 is plausibly their discrete remnant (lambda = -1 composed with the half-turn about the axis is the
  mirror in the plane normal to the axis; heuristic, unchecked). Items 1-2 exclude diagonal torus actions and linear
  actions on the parameters with a lift defined over F_p. Remaining loopholes, none with a candidate: nonlinear
  actions on the parameter space, symmetries of the stage-10 ideal that do not respect the stage filtration, lifts
  defined only over extension fields. The monomial pivots come from a filtration of the LINEAR top-level problem; the
  three parameters interact in the nonlinear stage-9 core, where no symmetry exists. So the structure explains U3 and
  predicts guard loci, but will not give a two-parameter statement.
- Part (2): the count will likely explain U2 as an expected-dimension phenomenon (stage 9 square for (i), stage 10
  overdetermined by 5 on a 3-dimensional cover). It stops where K63 and K71 stop: that the expected emptiness is the
  actual one (no excess intersection on V9) is the theorem itself.
- Process risk: drifting back into F4 campaigns, censuses or plane runs, which the user ranked below ideas. The useful
  computations here are exact and take seconds.

## Cheapest decisive first test

Done (above). It decided the main hope of part (1) negatively for the natural classes (items 1-2) and located the
source of U3 (items 3-4). Cost: about 4 minutes of CPU in all.

## Required reading

- `knowledge/INDEX.md` (tool pitfalls), entries K42, K55, K58, K59, K7, K28, K63, K67, K70, K71, K9, K20, K33.
- `knowledge/attempts.md`: (AX)(i) and (AX)(ii-a) sections.
- Facts (`swarm/sw facts show <id>`): 584ee5f0, f306189d, d23b8cb5, 73a41666 (CORE10), fc3ae9bc, 383be15b, a4731932,
  c6e4bc52, 73f54d5f.
- `rounds/R9/IDEAS.md`: U2, U3, U6, U7, I5, I19 (also I16, I18); `rounds/R10/IDEAS.md` I8, I9.
- `swarm/M63/result.md` (Sec. 2-6, 9), `REVIEW.md`; `swarm/M63/review/ref_engine.py`, `ref_stages.py` (the
  independent exact engine for the jet side).
- `swarm/M31/qexp.py` (header: the line model and its unknowns), `swarm/M43/theorem.md` Sec. 2 and
  `swarm/M43/REVIEW.md` Errors 1-2 (s5v, s6v), `swarm/M48/REVIEW.md` verdict 1 (k8v1), `swarm/M52/result.md` Sec. 2,
  O2, `swarm/M40/result.md` Sec. 4.3, 5, 7 (counts and the (R_A) failure), `swarm/M62/result.md` Sec. 10 (U6).
- This directory's `prior/*.txt`.

## Recommendation

**Launch**, with the question changed in three ways:
1. Part (1)'s parameter-reduction hope is stated as walled for the natural classes (items 1-2 and the normal-form
   argument), with the reduced statement that a C*-action would have given written out in the brief. The lane does not
   search for a symmetry by computation; it may test a concrete candidate if its own analysis produces one.
2. Part (1) becomes: finish the explanation of U3 exactly (the dictionary between the line model and the jet model,
   CORE10's 18 pivot exponents predicted, M48's and M52's cores read the same way) and test its predictions (the s0 = 0
   guard lines, 24h0 + g0, U6). I19 as literally posed ("products of s, g, h, hs") is vacuous for monomials in three
   variables; the brief replaces it by the exponent-and-row prediction.
3. Part (2) is a count model with explicit predictions per K7 case, an I5 corollary, and I16 as the out-of-sample test,
   graded heuristic where it is heuristic; it is not expected to settle (i).
What the user gets if it works: U3 and U6 explained, the guard loci of (ii-a), (ii-b) and (AX0) predicted from the jet
structure, and a quantitative statement of what U2 is (and is not). No route to Theorem 1 is expected from this lane;
the brief says so.
