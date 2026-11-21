Last updated 2026-11-21 14:00 by the brief writer of X39 (Claude Opus 5.5)

# X39 prior-art check: is the obstruction a derivative of lower stages, along the axis or the symmetry line? (I1, I15)

Read: `rules/REFEREE.md` ("Prior-art check and brief"), `rules/COMMON.md`, `knowledge/INDEX.md` (K7, K27, K28, K45,
K71, tool pitfalls), `knowledge/attempts.md` ((AX)(i)), `swarm/sw facts render --index` and facts d23b8cb5, 584ee5f0,
f306189d, ae63ff29, 73f54d5f, 7a77245e, `rounds/R9/IDEAS.md` (I1, I3, I5, I15, U1, U2), `rounds/R10/IDEAS.md` (I8),
`swarm/M63/` (`result.md`, `REVIEW.md`, `NOTES.md`, `review/ref_engine.py`, `review/ref_stages.py`),
`rounds/R8/panel/answer_astra.md` Sec. 4 and `answer_opus.md` Sec. 5, the `theorem.md` of M18, M25, M27 (Sec. 1-3),
M32 (Sec. 4), M37 (Sec. 1-3a) and M40. Searched `swarm/*/result.md`, `REVIEW.md` and `theorem.md` for line and axis ODE
formulations, "symmetry line", "level 5", and for formal-integrability words (involutive, Cartan-Kuranishi, Spencer;
the only hits, in X16, are unrelated).

## Closest earlier attempts

- **M25: the line ODE system** (`swarm/M25/theorem.md`; fact 7a77245e, accepted in outline).
  - The stellarator-symmetric problem is a system of ODEs on the symmetry line l.
  - The UNKNOWNS close. Near l, chi is fixed by four real line functions (k, h, a, g), because T = 0 determines
    gamma_(n+4) with pivot -(n+4)(n+3)(n+2)(n+1) V00, and V00 = -2gk(a+i) is non-zero iff W != 0 (Prop. 2 (i)).
  - Levels 1 and 3 are evolution equations: (E1) gives s', and (E2)-(E4) give g''', k'''' and h''' (pivots s a,
    h a, h a^2).
  - Each level n >= 5 adds n real constraints ("Count", Sec. 2).
  - On the generic branch this is a vector field on a 12-dimensional phase space plus constraints (Prop. 5).
  - So "closure in finitely many functions along the symmetry line", in the sense of unknowns, is known. The
    constraints are not finite in number: there are n new ones at each odd level n.
- **M27: (AX) is the Fuchsian point of that system** (`swarm/M27/theorem.md` Sec. 1-3; K6).
  - At the crossing a = 0, the level-3 pivots s a, h a vanish to first order.
  - Lemma F is the Fuchsian induction along the symmetric family (`fx2_fuchs_sym.py`):
    - its indicial factors (j-2)(j-1)j(j+1)(j+2) are universal: no resonance depends on (h0, g0) (Remark 2);
    - its coefficients carry 16h0 + g0, 8h0 + g0 and 8h0^2 - 4h0g0 - 1.
  - It cannot start at j = 0, 1. That step is (AX), at stage 10 (Theorem A).
  - So "(AX)(i) as a statement about the line ODE system" is already the project's formulation.
  - M31's exports label every row as a Cartesian Taylor coefficient T[a,b,c] or D[a,b,c] at the crossing
    (`swarm/M31/runs/i3_L10.json`: stage a+b+c+4; the stage-10 rows have a odd). Differentiation along l is built
    into CORE10.
- **M32 Lemma 5** (`swarm/M32/theorem.md` Sec. 4, proved).
  - Re-centring in ANY direction d gives a tangent vector of Z_L at the truncation.
  - d = e_x is I1's mechanism (re-centring along the symmetry line). d = e_z is the axis mechanism of M37 Prop. T,
    M40 Theorem 2 and M63.
- **M37: the axis** (`swarm/M37/theorem.md` Lemma H, Lemma C, Prop. T, T.4, Prop. F).
  - Along an axis the second jet is a curve z(l) in the hyperbolic plane plus two constants (W, d).
  - All (F, G)-Taylor coefficients of H, W and psi are constant along the axis: infinitely many first integrals.
  - In the chart (F, G, chi) the near-axis hierarchy has constant coefficients.
  - Its naive count (Remark C.2, "not a proof"): at order n, n + 2 free functions and 2n + 1 ODE conditions; the
    cumulative balance +1, -1, -4, -8 is the Garren-Boozer overdetermination (`refs/near_axis_quasisymmetry.tex`
    l. 111, 129, 1595).
  - T.4 iterates the re-centring tangency on M36's real stage-9 component Y'. The first step leaves a curve C_1
    (numerical); C_2 is empty near the points examined.
  - So along the axis the unknowns do not close: each order brings new functions. Heuristic reason: on the axis B0
    is tangent to the curve, so the leading part 2W (u0.grad_perp)(B0.grad_perp)^3 chi_(n+4) of M25's Prop. 2
    vanishes and nothing determines the higher transverse coefficients.
- **M40** (round 8; K28). v(y) in Pi(y), from the second-jet part of the axis re-centring. (R_A) fails at
  (1, 3, 39) mod 53.
- **M63** (round 9; facts d23b8cb5, 584ee5f0, f306189d; K71).
  - With the whole axis re-centring vector, invariant stage 10 is M(y) xi(y) = 0. M(y) is the ODD linearised
    stage-9 system.
  - The structure is triangular in the z-exponent, with five explicit functionals; the same holds at stages 9 and 11
    (counts 5 and 12).
  - It read the five functionals heuristically as "one essential z-free condition per stage 5..9, differentiated
    5..1 times along the axis" (I15; REVIEW verdict 12: heuristic).
  - It did not compute I1. Its reading, also heuristic: "the compact form is along d_z, not d_x".
  - No functional is a unit (K71).
- **Panel, round 8.**
  - Astra Sec. 4 (I1): every invariant monomial of Phi_6 has odd x-exponent, so d_x of the re-centred Phi_5 gives all
    twelve coefficients. Its first test is a chain-rule comparison with the Cartesian `phi_coeffs`; its deliverable
    is a compact arithmetic circuit.
  - Opus Sec. 5 (I3): the linear part of stage 10 along the symmetric family, i.e. Lemma F at j = 0, 1 with level 5.
    It is local only.
  - M60 left I1 optional and did not attempt it ("re-expresses the same stage-10 functions modulo I_9"). M42 did not
    do I3 (verdict 11).

## What is new

- M25, M27 and M31 use the line ODE as a formulation (Taylor coefficients at the crossing). They never asked which
  stage-L obstructions, after the absorption by the fibre, are derivatives of lower ones. The obstruction spaces
  (M63's left kernels) did not exist before round 9.
- M63 related stage 10 to the odd stage-9 system through d_z. Nobody compared the obstruction spaces of consecutive
  stages, along d_x or by second-order derivatives that preserve the invariant sector, or asked whether the tower is
  generated by finitely many functionals. The first test below does this, and it changes the question.
- Not new: closure in finitely many unknown functions (M25 for the line; M37 Remark C.2 and the pivot argument for
  the axis); the line re-centring itself (M32 Lemma 5 with d = e_x).

## Cheapest decisive first test (run; 7 s)

- Files:
  - script `prior/p1_line_derivative.py`; it executes the head of the M63 referee's independent engine
    `swarm/M63/review/ref_stages.py` verbatim (python-flint over Q, no code of M16/M21/M40/M63);
  - logs `prior/p1_line_derivative.txt` (stages 9-15) and `prior/p1_stages6to9.txt`.
- Objects:
  - K^(L) is the stage-L obstruction space at an invariant crossing jet: the left kernel of the five fibre-direction
    columns (G, SH, SB, K, X0) on the z-type invariant rows of Phi_(L-4). The z-free rows are met by the
    level-(L-1) kernel (M63 verdict 1).
  - For lam in K^(L-1), the lift lam o d_x is a functional on the stage-L rows:
    [x^a y^b z^c] -> a lam[x^(a-1) y^b z^c]. d_x commutes with the half-turn about e_x.
  - On Z_(L-1), lam o d_x applied to Phi_(L-4)(y) is the derivative of the stage-(L-1) obstruction function along
    the x-translation (chain rule; M32 Lemma 5 with d = e_x).
  - In the same way, lifts of K^(L-2) by d_xx (along the line twice), d_zz (along the axis twice), d_yz and d_yy.
- Measured: which lifts lie in K^(L), and whether K^(L) lies in the span of all lifts.
- Evidence: exact over Q at 3 random rational points per stage with h g s != 0 and at 2 with s = 0 (CLAIM: points,
  not identities). The T3 items are identities over Q in (h, g, s, 3-jet, 4-jet).

| stage L | dim K^(L) | K^(L-1) o d_x in K | K^(L-2) o d_xx | o d_zz | o d_yz | o d_yy | new (not in span of lifts) |
|---|---|---|---|---|---|---|---|
| 6, 7, 8 | 0, 0, 0 | | | | | | (s = 0: K7 = K8 = 1) |
| 9 | 5 | | | | | | 5 (start) |
| 10 | 5 | 4 of 5 | | | | | 1 |
| 11 | 12 | 4 of 5 | 4 of 5 | 5 of 5 | 5 of 5 | 4 of 5 | 0 |
| 12 | 12 | 11 of 12 | 4 of 5 | 5 of 5 | 5 of 5 | 4 of 5 | 0 |
| 13 | 21 | 11 of 12 | 11 of 12 | 12 of 12 | 12 of 12 | 11 of 12 | 0 |
| 14 | 21 | 20 of 21 | 11 of 12 | 12 of 12 | 12 of 12 | 11 of 12 | 0 |
| 15 | 32 | 20 of 21 | 20 of 21 | 21 of 21 | 21 of 21 | 20 of 21 | 0 |

At s = 0 every lift transfers completely; the one new functional appears at stage 11 instead of 10 (new: 0, 1, 0,
0, 0 at stages 10-14 and 0 at 15).

T3, identities over Q:
- M63's stage-9 functionals composed with d_x annihilate the stage-10 columns identically:
  l1^(10) = l1^(9) o d_x, l2^(10) = l2^(9) o d_x, l3^(10) = l3^(9) o d_x, and l4^(10) = (1/3) l4^(9) o d_x (with the
  same coefficient 12(h+2s)).
- The d_x-pull-back of M63's stage-10 l5 is NOT a stage-9 functional. It fails on exactly one column, that of X0
  (the persistent direction of level L-3, pivot 2240 h s, which carries Omega).
- The negative control is rejected.

What it measured:
1. **I1 in strong form holds for 4 of the 5 functionals.** The strong form says: the stage-10 obstruction is the
   derivative of the stage-9 obstruction along the symmetry line.
   - It holds exactly for l1-l4 and fails for the fifth, the functional with the jet-dependent coefficient
     Omega/(2240 h s). At s = 0 it holds for all five.
   - Geometric reading: four of the five stage-10 conditions say that the x-translation (M32 Lemma 5) is tangent to
     the hypersurfaces {f_i = 0}, i = 1..4, of the stage-9 equations. The fifth condition is new.
   - This is the line counterpart of M63's axis statement (where the axis re-centring meets the ODD stage-9 system).
2. **I15's low-order premise is false.**
   - At h g s != 0 there is no invariant obstruction at stages 6-8. The numbers K6 = K7 = K8 = 0 are robust, because
     a larger fibre only shrinks K. So a'(0) and a'''(0) of a(l) = [x] C_1(l) are absorbed: they are not stage-6 and
     stage-8 functions.
   - At a general axis-type point every z-free row is absorbed by the stream of the previous level (M63 verdict 1).
     So C_1 = 0 is not a condition along the axis, and not the axis lemma.
   - Only the top derivatives are obstructions.
3. **Unexpected: through stage 15 the tower is generated by six functionals.**
   - For s != 0 these are the five of stage 9 and one new at stage 10. Every obstruction functional of stages 11-15
     is a translation-derivative lift of a lower one.
   - Along the axis (d_zz, d_yz) every functional transfers. Along the line (d_x, d_xx) and by d_yy exactly one is
     lost at each step.
   - If this holds for every L, the system completed by six integrability conditions has no further ones. In
     Cartan-Kuranishi terms, the invariant problem at the crossing becomes formally integrable after stage 10
     (stage 11 at s = 0). That would be a candidate explanation of U2 / K7 ("why stage 10 decides", R10 I8).

Scope and caveats:
- Random points (CLAIM), except T3.
- The five directions are assumed to span the fibre at stages 12-15. M63 verdict 6 proves this for stage 10, and the
  argument repeats whenever the previous stage has rank 4, which is observed at every stage 9-15.
- One engine: the referee's, which is independent of M16/M21/M40/M63.
- s = 0 was tested only at generic (h, g). The loci h = 0, g = 0, 2h + s = 0 and Omega_0 = 0 were not tested.
- I replaced the panel's I1 test by this one. The panel's test is a chain-rule check (true by construction); this one
  measures the structure.

Numerology (heuristic, for the lane):
- The z-type invariant rows of Phi_k number sum over odd n <= k of n (n per normal degree n = b + c, after removing
  the one z-free row per normal degree).
- Minus the 4 absorbed by the fibre, dim K = ((k+1)/2)^2 - 4 = 5 + 7 + ... + k (for k odd; the same for k + 1).
- This is M25's count of line constraints (n per level n >= 5), with 4 = 1 + 3, the four evolution equations of
  levels 1 and 3 for the four line functions.
- At generic line points M25 measured 5 and then 9 new conditions at nominal stages 9 and 10 (a matter of nominal-stage
  bookkeeping). So the dictionary is not literal.

## Expected failure mode

- **Generation may well be provable; it will not decide (i).**
  - The leading terms of the columns are constant-coefficient operators on harmonic data, the same at every stage
    (M63, 584ee5f0). A finitely generated annihilator is what Noetherianity predicts.
  - But naming generators does not decide (i). The common zeros of the generators and of their first derivatives on
    the 3-fold cover are still the elimination of K63/K71.
  - The question is whether the tangency form (line or axis) allows a dynamical argument (first integrals as in M37
    Prop. F, invariant sets as in T.4, the Fuchsian structure of M27) or only restates the elimination.
- **The Fuchsian route stops where Lemma F stops.** Levels 1 and 3 carry no information at j = 0, 1 (the factor
  j(j-1)). The j = 0 problem, with s0 a parameter, is not a perturbation of the symmetric family. I3 (the tangent
  cone at s0 = 0) is local by construction.
- **Exceptional strata change the generators.** This is already visible at s = 0, where the new generator moves to
  stage 11. A statement for all parameters needs every stratum (K7).
- **Engine artefacts.** The lifts were tested at random points with one engine. An identity proof, and a second engine
  (M63's sympy engine `e7_indep.py` / `e8_indep3.py`, or M40's engine), are needed before a claim leaves the lane
  (K57, `rules/COMMON.md` Standards).

## Required reading

- This directory: `MISSION.md`, this file, `prior/p1_line_derivative.py` and its two logs.
- Facts (`swarm/sw facts show <id>`):
  - d23b8cb5, 584ee5f0, f306189d, ae63ff29, c6e4bc52 (M63, M40);
  - 73f54d5f ((AX)(i)), 80cae07b (Theorem 1), 7a77245e (M25's line system).
- Knowledge: K6, K7, K27, K28, K45, K71 (in full), K42, K55; `knowledge/attempts.md` (AX)(i).
- Lanes:
  - M63: `result.md` (all), `REVIEW.md` (verdicts 1-7, 12), `NOTES.md` (H0-H4, items 8, 12, 13),
    `review/ref_engine.py`, `review/ref_stages.py`;
  - M18 `theorem.md` Lemma 1, Remarks 1-2;
  - M25 `theorem.md` Sec. 0-2, 4-6;
  - M27 `theorem.md` Sec. 1-3;
  - M32 `theorem.md` Sec. 4;
  - M37 `theorem.md` Sec. 1, 2, 3, 3a;
  - M40 `theorem.md` Sec. 0-3.
- Ideas: `rounds/R9/IDEAS.md` I1, I3, I5, I15, I16, I18, U1, U2, U3, U7; `rounds/R10/IDEAS.md` I8.
- Panel: `rounds/R8/panel/answer_astra.md` Sec. 4, `answer_opus.md` Sec. 5.

## Recommendation

**Launch**, as an exploration lane, with the question re-posed by the test. What the brief changed against the
question, and why:
1. **"Along the axis or along the symmetry line?"**
   - Measured: along the line, 4 of 5 at each step (I1's strong form is false by exactly one dimension, and true at
     s = 0); along the axis, at second order, 5 of 5 (at first order d_z changes the sector, M63).
   - The brief asks the lane to explain this split rather than to choose a direction.
2. **"Do the essential conditions close up as ODEs in finitely many functions?"**
   - For the unknowns this is answered by prior art: yes along the line (M25), no along the axis (M37 Remark C.2;
     the M25 pivot vanishes when B0 is tangent to the curve).
   - The open and newly supported question is the closure of the OBSTRUCTIONS: finite generation of the tower, with
     new generators only at stages 9-10 (9 and 11 at s = 0) through stage 15.
3. **I15's literal first test is answered negatively and dropped.** a'(0), a'''(0) are absorbed (no invariant
   obstruction at stages 6-8), and C_1 = 0 is not a condition along the axis.
4. **I1's computational deliverable (a compact arithmetic circuit) is dropped.** The user wants structure, not
   faster eliminations, and M60 noted that it re-expresses the same functions modulo I_9.
5. **"What (AX)(i) becomes" is made concrete.** It is a tangency statement on the stage-9 cover (four line
   tangencies plus one new function), or the Fuchsian statement of M25/M27 at j = 0, 1. The lane is to judge whether
   either can be proved for all parameters at once, and over R, or only restates the elimination of K63.
