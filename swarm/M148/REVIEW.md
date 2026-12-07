Last updated 2026-12-07 01:25 by the referee of M148 (Claude Opus 5.5, cores 10-13)

# M148 review: invariant threefolds dominate the positions (S2-3, geometric dominance)

Scope. Independent lane, statement `statements/threefold_dominance.md` with its dictionary. This review covers
`lane/result.md` at c5bd5f1 (797 lines), `lane/NOTES.md`, `lane/work/` (33 Singular scripts, `run_all.sh`,
`minors_dir*.txt`, `initform.py`), `BRIEF.md`, `BRIEF_NOTES.md`, `brief/`. Context read: X78
`proj6_surfaces.md` (the earlier proof), X88 `proof.md` Sec. 1, the graph facts 5d4db2d5, bd5c8b3e, beca9ab9,
a282cf5c, 866bc8b6, 30ee138c, c0286807, the R17 proof map (follow-up 3). The rows the lane used are
`swarm/M146/attach/rows/` (sha256 of all six files equal to `swarm/M146/BRIEF_NOTES.md` and to the lane's copy).

All runs through `swarm/sw run M148` on cores 10-13. Files in `review/`:

| script / command | what it checks | output | time |
|---|---|---|---|
| `rerun_all.py COPY` (COPY holds copies of `lane/work/` and the rows as `rows/`; e.g. `mkdir -p scratch/M148rr && cp -r swarm/M148/lane/work swarm/M146/attach/rows scratch/M148rr/`, then `SW_CORES=10-13 swarm/sw run M148 swarm/M148/review/rerun_all.py scratch/M148rr`) | the lane's 26 scripts of `run_all.sh` and its 5 exploration scripts, through the fail-closed `qslib.singular.run` | `rerun_all.txt`, all outputs in `rerun_outputs.txt` | 25 s in all |
| `ref_check.py ROWS` (`SW_CORES=10-13 swarm/sw run M148 swarm/M148/review/ref_check.py swarm/M146/attach/rows`) | **own recomputation** in plain Python with exact Fractions and an own parser of `field.txt`, `rows_chart.txt` (no Singular, no `laurent.py`): Part F field facts, Part L Lemma 5, Part X Prop. 6 Step B (all symbolic in every constant), Part R the row identities of Props. 2 and 3 exactly at random rational points | `ref_check.txt` | 9 s, 42 MB |

Rerun result: 30 of 31 scripts `ok` with no `FAIL`/`NOT` line; their outputs equal the lane's own (git-ignored)
`work/out/*.out` up to Singular's redefinition warnings. `dir_Y0b.sing` is not `ok` (two `?` error lines, an index out
of range in a print statement); the lane says so and does not rely on it. `ref_check.py`: every check OK.

## Verdicts

Notation as in the lane: B = position image, K_B = C(B), Gamma the generic fibre of S -> B, L the algebraic closure of
K_B in C(S), Y = kappa/(tcd), kappa = (omega_F - 4)/12, tau0 = 2(c+d) - delta t, sigma = delta t + 2(c - d).

**1. The Theorem** (`result.md` Sec. 0, proof Secs. 1-6). Fix the 14 constants with delta != 0, all others
arbitrary (h_F = 0 and omega_F = 4 included). An irreducible D-invariant threefold S in the chart with R_0..R_7 in
I(S) and t not constant dominates (t, c, d). **ACCEPTED.**
Hypotheses used beyond the statement: (K1) (the eta^2-coefficient of R_0), (K3) (= graph fact beca9ab9), (K4) first
bullet (dim S <= 2 dim B, X88 (I) in bd5c8b3e). No exceptional set of constants. The proof was read line by line; its
steps are graded separately:

- **1a. Prop. 1 (five boundary types).** hD extends to the weighted velocity compactification, is tangent to h = 0
  and equals the velocity-leading field (K3)(2) there; the closure Sigma of the centre of a place at infinity is a
  boundary component, hence hD-invariant, and pushes forward to a vector field tangent to B. On the conics the induced
  field c d_c + rho d d_d - (1+rho)^2 d_rho has first integrals t, cd(1+rho); a moving centre would give
  dlog c = -drho/(1+rho)^2 on a complete curve (simple poles against a pole of order >= 2), so only (0:1:-1),
  (0:0:1), (0:1:0) remain; at a != 0 the fields xi_1, xi_2 with first integrals d, c - kappa/(2td) (resp. mirror).
  **ACCEPTED** (hand; I checked the induced fields, first integrals and the residue argument). One unstated standard
  step: "Sigma is such a component" uses that S-bar meets {h = 0} in pure dimension 2 (Krull in each chart), and the
  invariance of minimal primes of a differential ideal in characteristic 0.
- **1b. Lemma 2 and Prop. 2 (type (a), uses delta != 0; rows R_3, R_5).** On B = {F(t, cd) = 0}: s = lambda tau, and
  comparing two expressions for Ds gives m beta_m = Q(a), beta_m = (c-d)(1/(16tcd) - lambda) - delta t/4, whose
  constant term in c is -delta t/4 != 0; so C(S) = K_B(a) with one place at infinity, deg Q = 2, deg eta <= 3, and the
  weight-10 leading forms of R_3, R_5 in (a, s, m, eta) with weights (1,1,2,3) satisfy
  64 t^2 T_5 - 384 T_3 = -8 m^5 t^3 c d (c+d), forcing c + d = 0 on B. **ACCEPTED.** Hand part checked; the identity
  reproduced (`fam_a.sing`, symbolic) and recomputed by my own code (top weight 10 and the identity, exact at three
  random rational points); (1.1) recomputed symbolically.
- **1c. Prop. 3 (types (b), (c); rows R_0, R_1; delta != 0 only at lambda = -1/2).** u = u_1 a + u_c, rho = r_2 =
  2d(1+lambda) v + rho^(2) a^2 + ...; in (a, u, v, rho) with weights (1,1,2,2) every row's leading form is cof * Lam,
  Lam = 9a^2 + 12au + 8u^2 + 8dv - 8rho; the Newton polygon of R_0 leaves theta = n/n_a in {2, 3/2, 4/3} or
  lambda = -1/2; the residue of Lam/a computed from R_0 and from R_1 must agree, giving Theta = 0, hence
  16(32u_1+41) theta u_1 = P(u_1) with P irreducible, impossible (residues of dlog t are integers, dlog c = lambda dlog t
  forces a constant lambda to be rational); theta = 3/2, 4/3 give 96u_1^2 + 104u_1 - 81 = 0, irrational; lambda = -1/2
  gives B = {tc^2 = k_0}, a in L, a constant, t constant. **ACCEPTED.** I rederived (3.1), (3.2), (3.4), (3.6), (3.7)
  by hand, checked the Newton polygon case by case and the residue arguments; C1 (rows 0, 1), C2, C3 on both sides were
  recomputed by my own code (exact, three random points per case), C4 by the rational-root test; the lane's symbolic
  `fam_bc.sing` and its direct-substitution checks `check_branch*.sing` rerun.
- **1d. Prop. 4 (normal form; uses delta != 0 through Lemma 2).** From (K3)(3) with a unit cofactor:
  s - Ya is regular everywhere; with (1.2) (or Lemma 2 if the linear parts are proportional) u, v are affine in a over
  L, C(S) = L(a), (U, V) = (Y, 0) or (0, Y), eta = +-(Y/2) a^2 + e_1 a + e_0, D|_L = a xi + zeta. **ACCEPTED.**
- **1e. Lemma 5, Lemma 6, Prop. 6 (no rows; delta != 0 in Step A and at k_1 = 0).** The a^1-coefficients of
  D(u +- v) and the a^2-coefficient of D eta = E give xi w = M w + b for w = (s_0, m_0, e_1); M_0 has eigenvalues
  -1/2, 1, 5/2, b has no positive power of t, so u_0, v_0 = O(t^(1/4)) in Puiseux series; the t^1-coefficient of the
  tangency of zeta is delta (x F_x - d F_d), so B = {cd - kappa/(2t) = k_1}; there s_0 = -(Y/2) tau0 and line 1 of
  (5.1) fails (coefficients of d, 1/d at t = infinity, resp. t^1 d^0 = -+delta/2 on {Y = 2}). **ACCEPTED.** All hand
  steps checked; my own code verifies symbolically (all 14 constants) the degree bounds and top parts of D, A^(1) =
  the printed alpha_a, alpha_u, alpha_v, that b_E has t-degree 0 in both directions, all three lines of (5.1) in both
  directions from `field.txt` with symbolic xi g, zeta g, the formula (6.3) for Xi, its limit on B_k1 and Xi on B_0
  (both directions). This last hour's argument is correct; it is the cleanest part of the proof.

Evidence for 1: proof read; lane scripts rerun fail-closed; every computational input recomputed by own code. The
rows and the field themselves equal the X88 referee's independent engine coefficient by coefficient
(`swarm/M148/brief/rerun_check_own.txt`); the trust base for the level-5 rows R_1, R_3, R_5 remains c0286807.
Nothing is missing for ACCEPTED.

**2. Where delta != 0 and which rows are used** (`result.md` Sec. 7). Four uses of delta != 0 (Lemma 2; Prop. 3 at
lambda = -1/2; Prop. 6 Step A; Prop. 6 Step B at k_1 = 0); rows used directly R_0, R_1, R_3, R_5 (two top weights at
the three conic points), the others only inside (K3). **ACCEPTED** (I found no further use). Also the side claim that
for delta = 0 beta_m vanishes identically iff B = {16 tcd + 1 = Ct}: checked by hand.

**3. Appendix A** (second proof of Prop. 6 from rows R_0, R_1, R_2: Cramer solution of the order-a^(d_l - 1) system,
limit values (A.3), tangency). **Accepted in outline.** Scripts rerun (`dir_de`, `check_tinf`, `dir_tan_Bk`,
`dir_tan_B0`, `dir_Y0`, `check_point4/5`); the limits (A.3) agree with what (5.1) predicts (the lane's Remark (3); I
checked the direction-1 values of s_0 and e_1 by hand). Not rederived independently; not needed for the Theorem.

**4. Appendix B** (for omega_F != 4 the second-order system of rows 0,1,2,3,6 on a line bundle forces
omega_F in {109/22, 67/16} with the stated B; then tangency fails by unit ideals). **CLAIM** (one engine, rerun,
not rederived; not needed). For ACCEPTED: a second engine for the minor factorisation of m_5 and the unit ideals.

**5. Sec. 9 explorations.** (i) On a type-(b) threefold D eta = E gives a field-only relation G(a, v) = 0 whose
weight-2 part is Lam's, and the invariance conditions of {G = 0} generate (2 lambda + 1) (`explore_typeb*.sing`);
(ii) for delta = 0 the locus {c = d, u = v, eta = 0} is D-invariant, and the rational candidate u = v = u_0(t, c) at
omega_F = 4 is not (`explore_delta0*.sing`); (iii) for delta = 0, omega_F != 4 the line-bundle normal form is still
impossible (via Appendix B). **CLAIM** (scripts rerun; exploration; not used).

## Errors and overstatements

No mathematical error found. Precision notes:
- `result.md` l. 499 (Sec. 8 heading) "outputs of my runs are in `work/out/`": `.gitignore` l. 14 ignores `*.out`, so
  these transcripts are not in git. The rerun outputs are in `review/rerun_outputs.txt` (in git once committed).
- l. 531: `dir_Y0b.sing` fails the fail-closed runner (two `?` lines); harmless, not relied on.
- l. 95-97 ("the top part of each row vanishes at the centre ... Hence by (K3)"): correct, but note that the
  restriction to the two conics at a = 0 comes from R_0's top part 16 t^2 cd (us - eta)(eta + vs) alone (the conic
  statement of (K3) is about all 24 generators); at a != 0 it is (K3)(3) for the eight rows. No change of result.
- l. 124-125 ("So Sigma is such a component"): add "since S-bar meets {h = 0} in pure dimension 2".
- Script header comments use the numbering of earlier drafts (the lane says so, l. 539-541).

## Relation to the graph

**1 / 1a-1e.** Through the dictionary the Theorem is exactly the first sentence of A level-5 invariant threefold
dominates the positions; p >= 1 at its generic position prime (X78) [5d4db2d5] (w_0 != 0 is delta != 0; every complex
profile). Already proved (X78 verdict 1, ACCEPTED); M148 is a **second, different proof**, sharing with X78 only the
inputs [beca9ab9], [bd5c8b3e] (I) and the rows. It agrees with X78's frame (X78's first integral q - C/t at the
isolated directions is M148's d x = cd - kappa/(2t); X78's t^(1/4) Euler equation is M148's exponent 1/4 of Lemma 6)
and replaces X78's four computed cases (W11 coefficients -108 cd delta, -108 R delta, the cylinder faces, the unit
ideal of five principal polynomials) by one identity of R_3, R_5, one second-order comparison of R_0, R_1, and a
field-only end. Contradicts nothing. Proposed evidence entry for [5d4db2d5]:

> [exact | ACCEPTED] Second proof of the first sentence (M148 `result.md` Secs. 1-7; M148 REVIEW, verdict 1). Fix
> complex profiles with w_0 != 0 (delta = w_0/(2i)), h_F and omega_F arbitrary. If an invariant threefold S (eight
> rows in I(S), t not constant) does not dominate, B is a surface (bd5c8b3e (I)). The closure of the centre of each
> place at infinity of the generic fibre is an invariant boundary component, so B is invariant under the
> velocity-leading field pushed to the positions; this leaves five centres: (a:u:v) = (0:1:-1), (0:0:1), (0:1:0) on the
> conics, with B invariant under c d_c - d d_d, d d_d, c d_c, and the two isolated directions, with B invariant under
> -2t d_t + Y c d_c, resp. -2t d_t + Y d d_d, Y = (omega_F - 4)/(12 tcd). (0:1:-1) is excluded by the leading-form
> identity 64 t^2 T_5 - 384 T_3 = -8 m^5 t^3 cd (c+d) of R_3, R_5 (forces c + d = 0); (0:0:1), (0:1:0) by comparing
> R_0, R_1 one order below their common leading factor (an ODE 16(32u+41) t du/dt = 96u^3 - 632u^2 - 1293u - 288
> without algebraic solution, or 96u^2 + 104u - 81 = 0 against a rational residue). Then S is a bundle of lines
> u = Ua + u_0, v = Va + v_0 over B; the field alone gives a linear system along t with exponents 1/4, -1/2, -5/4 at
> t = infinity, so u_0, v_0 = O(t^(1/4)); tangency of the order-a^0 part of D to B at t = infinity forces
> B = {cd - kappa/(2t) = k_1}, kappa = (omega_F - 4)/12, where the a^1-equation for u_0 + v_0 fails. delta != 0 is
> used in four places. Rows used directly: R_0, R_1, R_3, R_5 (their two top weights at the three conic points);
> R_2, R_4, R_6, R_7 only through [beca9ab9]. Evidence: proof read line by line; the lane's Singular scripts rerun
> fail-closed (25 s); the referee's own Python recomputation of every computational input (field facts, Lemma 5 and
> the end of the proof symbolically, the row identities exactly at random rational points). Uses: [bd5c8b3e],
> [beca9ab9], [c0286807]. Files: `swarm/M148/lane/result.md`, `swarm/M148/lane/work/`, `swarm/M148/review/`.
> Verdicts: swarm/M148/REVIEW.md#Verdicts.

Also add to the note of [5d4db2d5]: "R17 follow-up S2-3 (geometric dominance) done by M148; X78 verdict 1 and M148
are two proofs."

**2.** Not a separate fact; belongs in the evidence text above.

**3-5.** Not for the graph (alternative proofs of a step, explorations). Item 5 (ii)-(iii) concern delta = 0, outside
every fact (w_0 != 0 throughout; an elliptic axis has w_0 real and nonzero).

## Open questions

1. **Field-only conic types.** Can the types (0:1:-1), (0:0:1), (0:1:0) be excluded with the field and (K3) alone, as
   the isolated directions are? Concretely (type (b)): with u = lambda tau - sigma and eta = r_2 - A, D eta = E gives
   G(a, v) = 0 of degree 3 in a, 2 in v; is {G = 0} D-invariant only if lambda = -1/2 (M148's exploration says the
   ideal is (2 lambda + 1), CLAIM), and does the resulting parabola bundle v = mu a^2 + ... die by the field alone?
   Same for type (a) starting from Lemma 2 (m quadratic in a). If yes, dominance uses the level-5 rows only through
   their velocity-leading parts.
2. **The position boundary t = infinity for surfaces.** Does M148's second boundary (Lemma 6's indicial exponents and
   the tangency of the t-leading part delta t(-t d_t + c d_c - d d_d) of the order-a^0 field) exclude the
   line-bundle-like normal forms that occur for invariant surfaces (M146's statement) or at the moving centres of
   X84's surface proof?
3. (Low priority, not needed by any fact.) Does the statement hold at delta = 0? First candidates: Sec. 9 item 4.

## What it answers

R17 follow-up S2-3 (X88 open question 2) asked for a projected-boundary proof of dominance in place of X78 v1's four
computed cases. **Answered:** a complete, correct proof in the spirit of X88 (III), at the full scope the project needs
(every complex profile with w_0 != 0; h_F = 0 included, as X89 and (T) at h_F = 0 need). It is not a "one boundary
direction, no cases" proof: there are five boundary types, three of them need the order below the boundary. But the
closing computations are three exact identities of seconds each plus a field computation, the hand text is about 400
lines (Secs. 1-7), and the last step uses no rows at all. Premise and dictionary: correct. The statement is exactly the first
sentence of [5d4db2d5] (w_0 != 0 <-> delta != 0; the eight rows; t varies); dropping "D != 0 on C(S)" is right (I checked
that stationary points lie over h_F = (c + d - delta t/2)^2 + 2 delta tc with a, u, v, eta determined, so they form a
set of dimension <= 2). What follows: [5d4db2d5] (first sentence) now has two independent proofs; with N = 0 (X89,
CLAIM) the threefold half of (T) becomes "one boundary frame + N = 0" at every profile, h_F = 0 included. Surfaces at
h_F = 0 ([30ee138c]) remain open; nothing here touches them directly.

## Tools and techniques

- **Boundary components push the leading field to the position image** (Prop. 1): each point at infinity of the
  generic fibre makes B invariant under an explicit vector field, so B lies in a one-parameter family of orbit
  closures. Reusable for any invariant variety over a position subvariety (surfaces, M146).
- **Comparing two rows one order below a common leading factor** (Prop. 3): when all leading forms share a factor
  Lam, the residue of Lam/a computed from two rows must agree; one cheap identity replaces a unit-ideal computation.
  This is follow-up 5's weighted-leading-form lemma in action; M148's (L) (Sec. 1) is a clean statement of it.
- **Rational residues kill first-order ODEs on curves**: theta u = R(u) with R having irreducible denominator over Q
  has no algebraic solution, since the residues of dlog t are integers; a constant solution must be rational because
  dlog c = lambda dlog t. Short and formalizable.
- **The position boundary t = infinity** (Lemma 6, Prop. 6): an indicial matrix bounds the growth of algebraic
  solutions in Puiseux series, and the t-leading part of the order-a^0 field must be tangent to B. This is new in the
  project and may apply wherever a normal form leaves a linear system along an orbit of t.

## Important

Nothing in the graph is shown wrong or incomplete. Process: the lane's run transcripts (`work/out/*.out`) are
git-ignored by `.gitignore` (`*.out`); an independent lane's `RULES.md` does not tell it to write transcripts as
`.txt`, so its evidence outputs silently stay out of git. Here the rerun outputs are in `review/rerun_outputs.txt`.
A line in the independent-lane template ("write outputs you cite as .txt") would prevent this.

## Next steps

1. Graph merge: add the evidence entry above to [5d4db2d5]; mark S2-3 done.
2. A short development lane (1-2 h, Claude): make M148's main line (Secs. 1-7, without the appendices) the project's
   proof text of dominance, with (L) stated once and the three identities as certificate files in follow-up 5's
   format; optionally try open question 1 (parabola bundle, field only), which would cut the use of level-5 rows to
   their velocity-leading parts.
3. After M146's review: give its surface problem M148's Prop. 1 and the t = infinity boundary (open question 2), as
   a fresh or development lane.
4. delta = 0: no lane (not needed).
