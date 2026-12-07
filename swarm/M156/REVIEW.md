# Review of M156: the composition (N) <= (T) for C^6 fields, without analyticity (7 Dec 2026)

Referee: Claude Opus 5.5, cores 12-15. Read: `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `NOTES.md`, `composition.tex`
(all of it, line by line), `count/jet_count.py`, M147's `composition.tex` and REVIEW, M153 scoping Sec. 5 item 4 and
REVIEW verdict 6, M145 `hierarchy.md`, the proof files of (C5) and (C6) (see verdict 9), the graph facts [2f15dd88],
[aaa52484], [38754102], [c398917b], [c0286807].

**Headline.** The text is correct. Every step of the top layer was re-derived by hand. The count k = 6 reproduces and
was re-derived by a second engine written for this review: real tube coordinates, no level-2 substitution. Both engines
agree on every order. The second engine also confirms "Q^(7) before cancellation" for H04 and H40, and that these terms
cancel exactly. The C^infinity readings of (C5) and (C6) hold: their proofs see the data only through the function
field of the orbit closure, resp. a component of a conic. Grades: ACCEPTED throughout, except two incidental items.
Five small text errors, none mathematical (Errors 1-5).

## Reproduction

| What | Command | Time | Result |
|---|---|---|---|
| lane's count, on a copy | `SW_CORES=12-15 SW_MEM_GB=1 swarm/sw run M156 swarm/M156/review/jet_count_copy.py` | 59 s | `review/jet_count_rerun.txt`; identical to `count/jet_count.txt` up to timestamps |
| independent count, q-free | `... swarm/sw run M156 swarm/M156/review/indep_orders.py qfree` | 2 s | `review/indep_orders_qfree.txt` |
| independent count, c-free, and top coefficients | `... swarm/sw run M156 swarm/M156/review/indep_orders.py cfree` | 2 s | `review/indep_orders_cfree.txt` |
| build | `latexmk -pdf composition.tex` on a copy in the scratchpad | s | 10 pages; one cosmetic hyperref warning (Errors 4); the PDF is not committed |

`review/indep_orders.py` (sha256 `711a69a775db89fa99254f4863a68b42539719cd4d7caccee89f375e62431d19`) shares no code with M145 or the lane. It was written from the
definitions:
- the metric a^2 ds^2 + dy1^2 + dy2^2, a = 1 - k1 y1 - k2 y2;
- F = |grad chi|^2, G = <grad chi, grad F>, H = <grad chi, grad G>, W = det(grad F, grad G, grad chi) as (1/a) times a
  3x3 determinant in (s, y1, y2);
- Laplace as d_s(chi_s/a) + div_y(a grad_y chi) = 0, solved on r^2 (homogeneous) polynomials;
- h_G = G L_F + h L_G solved by a series ansatz.

K stays a free chain (k1, k2): there is no (L2) substitution. Fibre coefficients are converted to [Z^a Zb^b] at the end.
Sanity checks:
- Laplace holds through fibre degree 3.
- The pivot determinants are in the ratios 12^2 : 24^2 : 40^2 (M145 (12)).

## Verdicts

1. **Theorem 1 and Corollary 2** (`composition.tex` §0, §2-7).
   - **Statement.** Assume (T) at h_F != 0 [a282cf5c]. Let (B, u) be a pair with B in C^6, u in C^1 along an embedded
     closed curve Gamma, with W(p) != 0 at one point. Then W = w_0 != 0 on Gamma. If h_F != 0, then (t, a, c) is
     constant on all of Gamma, Gamma is a circle, and h_F > 0. So no C^6 pair is elliptic at a single point
     (Corollary 2).
   - **Grade: ACCEPTED**, as an implication from (T) at h_F != 0 and the inputs in their C^6 form (verdicts 3, 9).
   - **Check.** By hand, every line, in the order of the proof: Props. 6, 7, Lemmas 9, 10, Props. 11, 12, §7. Specific
     points are in verdicts 5-8.
   - **Missing:** nothing.

2. **Corollary 3, (N) for C^2 (indeed C^1) pairs through Weyl's lemma.**
   - **Check.** A C^1 field with curl B = div B = 0 is locally grad chi with chi in C^2 harmonic, hence C^infinity (mean
     value property / Weyl). This is classical. It is the only regularity input, as the brief asked.
   - **Grade: ACCEPTED.** The statement is stronger than the graph's (N): definiteness at one point, C^1 witness.

3. **Lemma 5, regularity, including (d).**
   - **The chain.** gamma in C^(k+1); T, Bishop frame and tube map Phi in C^k; K in C^(k-1), g in C^(k-2); q_j in
     C^(k+1-j) (D^j chi composed with gamma, times C^k frame vectors); F, G, H in C^k, C^(k-1), C^(k-2); h, w in
     C^(k-2) (H o (F, G)|_Sigma^-1). Correct.
   - **(d)** follows from three facts:
     - f o Phi in C^r for f in C^r, r <= k;
     - Leibniz at y = 0 for degree-m parts of C^m factors;
     - Schwarz, d_s commuting with fibre parts of C^(m+1) functions.
   - **The tight spots at k = 6:**
     - G_4 differentiated once needs G o Phi in C^5. It is.
     - F_4 contains q_4', so H_4 contains q_4''', and q_4 is C^3.
     - R_4 needs H o Phi in C^4 and h in C^4.
     - S_3 needs W o Phi in C^3.
     - Laplace at degree 3 needs chi o Phi in C^5.
   - So levels <= 5 are identities of continuous functions at k = 6, and levels <= 4 at k = 5.
   - **Grade: ACCEPTED** (by hand; the derivative orders are verdict 4).

4. **The count k = 6** (`count/jet_count.py`, `.txt`). **ACCEPTED (exact; a second, independent engine).**
   - **q-free raw identities.** The highest s-derivatives of (Q, q3, q4, q5) are 3,1 in R_2; 3,3,1 in R_3; 3,3,3,1 in
     R_4; 2,0 in S_1; 2,2,0 in S_2; 3,2,2,0 in S_3. They are the same in every [Z^a Zb^b] coefficient, in both engines.
     So levels <= 3, 4, 5 need k = 4, 5, 6, equal to the floor m + 2. K enters with at most 2 derivatives (k >= 3).
   - **c-free.** Both engines agree on every coefficient:
     - P_3, P_4, P_5 have Q-orders 0, 2, 2 and c_3-orders -, 0, 2.
     - R_4 [Z^0 Zb^4] has (Q, c3, c4, c5) orders 4, 3, 3, 1; [Z^1 Zb^3] has 5, 3, 2, 0.
     - The lane's table matches line for line.
   - **Before cancellation.**
     - c_3*, c_4*, c_5* have Q-orders 2, 4, 6.
     - The rows have C3 2, W11 3; H03 5, H12 4, H21 4, H30 5; W12 5, W21 5, H22 5; H13 6, H31 6, **H04 7, H40 7**.
     - So the brief's "k = 7 classically" is k = 8 before cancellation, as the lane says. Only H04 and H40 need Q^(7).
   - **After cancellation** (the review's top-coefficient maps, exact at two random rational points):
     - c_3*, c_4*, c_5* genuinely contain Q'', Q^(4), Q^(6). This confirms (C1)'s "the same before cancellation".
     - In H04 and H40, the Q^(7) terms from c_4''' and from c_5' cancel exactly (sum 0). This agrees with the
       files' order 6.
     - H13 and H31 keep Q^(6).
   - **What binds.** Among the jets only q_4''' in R_4 (k >= 6), together with the floor from H and h in C^(k-2) at
     fibre degree 4. q_5' needs only k >= 5 (Errors 1). Without (L2), K enters the c-free coefficients with up to 4
     derivatives and c_4* with 3. This never binds: K is C^(k-1), and (L2) makes K, g in C^k.

5. **The bootstrap, Lemma 10.** **ACCEPTED.**
   - On an arc with Q != 0, (C3)(ii) gives P in C^1 with P' = D(P). It needs K, g in C^1 and Q in C^3; C3 and W11 are
     classical from k = 4 (orders 2, 3 before cancellation).
   - D is polynomial on M, so P is C^infinity by induction. Then Q = Q(s_0) exp(int u), K from K'/K = a - 2c, and
     g = aK are smooth.
   - On such an arc all c_j = c_j* and P_j are smooth (c_5 from S_3 = 0 with c_3'', c_4''), and M145's induction runs
     verbatim.
   - At Q == 0, (L2) is linear with constant coefficients.

6. **psi-free ellipticity; definiteness at one point with a C^1 witness** (Props. 6(c), 7(b), (c)). **ACCEPTED.**
   - The form alpha:
     - curl(B x u) = [u, B] + B div u - u div B uses first derivatives only.
     - The Jacobian of a C^1 curl-free field is symmetric, so beta_p is symmetric, and beta_p = Hess psi_p for any
       local primitive.
   - W(p) = -beta_p(Z_p, Z_p):
     - G = alpha(Z) by the identity (a x b).(c x d) = (a.c)(b.d) - (a.d)(b.c) and u(F) = 0.
     - dG_p = beta_p(., Z_p) needs only alpha(p) = 0.
     - W = grad G.(B x grad F) = -dG(Z).
   - kappa > 0 on all of Gamma comes from the C^1 u-flow preserving dF (Dphi_r invertible), and Gamma being closed.
   - In the flow box, alpha = (h dF - G dG)/w. The terms with second derivatives of F, G carry lambda(p) = mu(p) = 0, so
     w_0 beta_p = h_F dF dF + h_G(1, 0) dG dF - dG dG. Symmetry forces h_G(1, 0) = 0.
   - This settles M147 REVIEW Errors 3.

7. **Constancy on the whole axis, Prop. 11** (M153's (a), (b) written out). **ACCEPTED.** This upgrades M153 REVIEW
   verdict 6 (accepted in outline).
   - **Step 1.**
     - A maximal I_J exists: a nonempty family of ideals of a Noetherian ring has a maximal element. Then I_J' = I_J
       for open J' in J.
     - Prime: 1 is not in I_J; the local argument works.
     - D-stable by the chain rule.
     - I_J is the ideal of P(J), so V(I_J) is the Zariski closure of P(J).
   - **Step 2.**
     - n = 0: each coordinate takes finitely many values on the connected J.
     - n >= 2: (C4) through the Nullstellensatz (Lambda is a finitely generated C-algebra; I(V(I_J)) = I_J).
     - n = 1: (C5) gives kappa, tau, c constant. Then y = omega t, x = 2 Re c from Im a', u = 2i tau, v = -2i tau,
       eta = 0. So P is constant, a contradiction.
   - **Step 3.**
     - |Q| = |c| for real data, and c* != 0 because P* is in M. So limits of O stay in Gamma_*.
     - D is locally Lipschitz and D(P*) = 0, so the constant is the unique solution.
     - P is frame-invariant and the constants are the same on every arc (Prop. 7(a)).
   - **Case Q == 0 on Gamma.** (C6) on overlapping arcs.

8. **Endgame, Prop. 12.** **ACCEPTED** (M147's argument, now with the Frenet frame of a C^7 periodic curve with
   kappa > 0).

9. **The C^6 interface of the inputs.**
   - **(C1), (C2): ACCEPTED.** They are M145 (8), (10)-(12) at finite regularity, through verdict 3.
     - c_n = c_n* holds on A_0 for n = 3, 4 (Q in C^5), and for n = 5 where Q is C^6. This is consistent with
       verdict 4.
     - (11) reads F_1, G_1, H_1, W_0 only.
   - **(C3)(i): ACCEPTED.**
     - C3 and W11 hold on A_0. H12, H21 and the five rows of order 5 (H03, H30, W12, W21, H22) also hold on A_0
       (verdict 4). All thirteen rows hold on smooth subarcs.
     - The parenthetical second route works: the genuine rows have order 5 before cancellation, and M145's Corollary
       applies in Frac(Lambda/I).
   - **(C3)(ii): ACCEPTED.** It is the chain rule on X88's substitutions; eta in C^1 needs Q in C^3.
   - **(C4):** unchanged. The ideal form is equivalent by the Nullstellensatz and dim = trdeg.
   - **(C5) read for C^infinity data: ACCEPTED.**
     - **Scope of the check.** I read the set-up of every proof file of [c398917b] at h_F != 0 and grepped them all for
       any use of the real arc (arc, subarc, trajectory, continuation, analytic, real). The files: X75 `result.md`,
       `arclength.md`, `alt1.md`, `alt2.md`, `alt3.md`; X73 `curvature_ends.md`, `constant_curvature.md`.
     - Every argument starts "at a place over k = infinity of an algebraic orbit". It works with Puiseux/Laurent series
       in a local parameter and the derivation D = (Dt) d/dt. The arclength lemma builds complex arclength and a
       meromorphic Bishop lift on the complex curve. alt2 even holds "over C" on any convergent Puiseux leaf.
     - The only bridge from the real arc to C(S) is the text's Steps 1-2, which are analyticity-free.
     - The constant-curvature theorem [90f798f4] reads correctly in C(S). Read on a real C^infinity arc it also holds:
       both its branches (x moving with u != 0; u == 0, the helical case) are local on subarcs where x' != 0, so
       x' == 0 on the arc.
     - Reality enters through K Kb not identically 0, and also through the real constants and beta in iR (Errors 2).
     - I did not re-check the place computations themselves; they are ACCEPTED facts.
   - **(C6) read for C^infinity data: ACCEPTED**, line by line (X73 `zero_quadrupole.md`, 30 lines).
     - E = g gb - h_F k is constant, and r^2 = h_F k^2 + E k + delta^2/4.
     - The conic is never a double line: the minor on the (r, 1) block is -delta^2/4 != 0.
     - On a subarc with k' != 0 the map s -> (k, r) is injective. Avoiding the crossing parameter puts it in one
       component. The irreducible case then ends with delta^2(4 omega_F - 17) != 0. The reducible case needs g = 0 with
       gb != 0, which is impossible for real data.
   - **(C7):** no C^k form; used only in Remark 4. Correct.

10. **The three corrections to M147.** **ACCEPTED**, with Errors 3 for the wording of (1).
    - (2): Steps 1-3 run on an arc give [38754102] on the whole arc. The hypotheses are (L2) with K, g in C^1, and the
      rows of levels <= 5 read classically with Q in C^6 (the bootstrap still applies, since C3 and W11 need only
      Q in C^3), or the data of a C^6 flow box. The Q == 0 arcs go through (C6).
    - (3): verdict 6.

11. **The h_F = 0 caveat.** The lane says "(T) at h_F = 0 implies (D) for C^6 pairs" also needs the h_F = 0 part of
    [c398917b], read for C^infinity data, and that it did not check this.
    - I read the set-ups of X75 `alt1_zero.md`, `alt1_half.md`, `alt1_rone.md` and M137 `b_proof.md`. They are place
      computations like the rest (b_proof l. 9: "a place over k = infinity of X73's alternative 1"). (C6) holds for
      every h_F.
    - **Grade: accepted in outline** for C^6 pairs. M147 REVIEW's ACCEPTED implication for C^2 pairs (analytic by
      harmonicity) is unaffected.

12. **Side observation** (result.md, Structure): c_n = c_n* forces regularity gains along the axis. **CLAIM
    (heuristic), not used.** Its hypothesis, that the top Q-coefficient maps of c_n* are nonzero, is confirmed at
    sample points (verdict 4).

## Errors and overstatements

1. **`result.md` l. 22: "The binding entries are q_4 with three s-derivatives and q_5 with one in H_4".**
   - q_5' needs only k >= 5. Among the jets only q_4''' binds.
   - Correct: "The binding entry is q_4''' in R_4 (q_4 in C^(k-3)), together with the floor m + 2 from H, h in
     C^(k-2); q_5' needs only k >= 5."
   - `composition.tex` l. 170 already has it right ("k >= 4, 5, 6, 5").
2. **`composition.tex` l. 252 and `result.md` l. 74: "Reality enters only through K Kb not identically 0".**
   - X75 `alt3.md` (third residue T = -57904/3711) uses real profile constants and beta purely imaginary.
   - Correct: "Reality enters through K Kb not identically 0 and through the reality of the profile constants and of
     omega (X75 alt3); all hold for the field's own data (Prop. 7(d))."
   - Harmless.
3. **`composition.tex` l. 533 and `result.md` l. 94: "[c0286807] are (now) ACCEPTED (exact)".**
   - That grade is M145 REVIEW's (verdicts 1-2, 6 Dec). The graph entry still reads "exact | no referee grade" until
     round 17's merge.
   - Write "graded ACCEPTED (exact) by M145 REVIEW, verdicts 1-2". Line 196 of the text already says this.
4. **`result.md` l. 15 and `NOTES.md` l. 1: "latexmk ... no warnings".**
   - The build gives hyperref's "destination with the same identifier (name{equation.2})" four times, from
     `\tag{L2}`, as in M147 (its Errors 7).
   - Cosmetic.
5. **`result.md` l. 162, `composition.tex` l. 546-547: "(not checked here)".** Now checked in outline by verdict 11.

No error in an accepted fact was found.

## Relation to the graph

- **[2f15dd88] (N): new evidence item.** New: a top layer without analyticity, and the C^6 interface. Proposed text:
  > [exact | ACCEPTED] Analyticity-free top layer with a C^6 interface (M156 `composition.tex`; M156 REVIEW verdicts
  > 1-9).
  > - Statement. Assume (T) at h_F != 0 [a282cf5c]. No pair with B in C^6 and u in C^1 satisfying the equations of
  >   (N) along an embedded closed curve is elliptic at a single point of the curve, that is, has
  >   beta_p(v, w) = <D_v(B x u)(p), w> definite on the normal plane at one p.
  > - The top layer uses no analyticity of B, u, Gamma or the axis data, no analytic continuation, no analytic ODE
  >   theory and no tube primitive. In their place:
  >   - the prime ideal of a maximal subarc (Noetherianity);
  >   - uniqueness for P' = D(P) at the zero P* of D;
  >   - the bootstrap P' = D(P) => P smooth.
  > - Inputs:
  >   - (C1)-(C3) are M145's Theorem (H) read at finite regularity. k = 6, because the level-5 data h_FFFF and the
  >     fibre-degree-4 part of H - h(F, G) need B in C^6.
  >   - [c398917b] and [8af2d63b] use the data only through the function field of the orbit closure, resp. one
  >     component of a conic.
  > - The C^2 (indeed C^1) statement of (N) follows by Weyl's lemma, the only regularity input.
  > - Count: exact, two engines (the lane's copy of M145's engine; the referee's real-coordinate engine).
  > - Uses: [a282cf5c], [c398917b], [8af2d63b], [90f798f4], [64f35a61], [c0286807].
  > - Files: `swarm/M156/composition.tex`, `swarm/M156/count/jet_count.py`, `swarm/M156/count/jet_count.txt`,
  >   `swarm/M156/review/indep_orders.py`, `swarm/M156/review/indep_orders_qfree.txt`,
  >   `swarm/M156/review/indep_orders_cfree.txt`.
  > - Verdicts: swarm/M156/REVIEW.md#Verdicts.
- **[aaa52484]: note.**
  > The extension to a C^1 witness and definiteness at one point has a written proof (M156 Prop. 6(c), Corollaries
  > 2-3; M156 REVIEW verdict 6). kappa > 0 on all of Gamma follows from the u-flow and closedness, so Z_p != 0 and
  > W(p) = -beta_p(Z_p, Z_p) != 0. This replaces the reference to X53 v4 for that extension.
- **[38754102]: scope note.**
  > It holds on the whole arc, without analyticity, for two kinds of data (M156 Prop. 11 run on an arc, Lemma 10;
  > M156 REVIEW verdicts 5, 7, 10):
  > - real data with w_0 h_F != 0 satisfying (L2) (K, g in C^1) and the rows of levels <= 5 read classically (Q in C^6);
  > - the axis data of any C^6 flow box.
- **[c398917b], [90f798f4], [8af2d63b]: one note each.**
  > The proof sees the solution only through the function field of the orbit closure: places, Puiseux expansions, the
  > derivation on C(S). For [8af2d63b] it sees an irreducible component of r^2 = h_F k^2 + E k + delta^2/4 met in
  > infinitely many points. So it holds verbatim for real C^infinity data on an interval (M156 (C5), (C6); M156 REVIEW
  > verdict 9). For [c398917b] this covers the h_F != 0 part (ACCEPTED) and the h_F = 0 part (accepted in outline,
  > verdict 11).
- **[c0286807]:** no change from this lane. M145 REVIEW's proposed upgrade to ACCEPTED (exact) must be merged for the
  composition's citation (Errors 3) to match the graph.
- **M153 open question 1** (which k; do the inputs use more than finite jets) is answered.
  - k = 6.
  - (C1)-(C3) use Q-jets of order <= 6 (<= 7 before cancellation).
  - (C5) and (C6) use the function field or the conic only.
  - Only (C7) uses all jets, and (N) does not use it.

## Open questions

1. **A jet-level interface for a formalization.** Lemma 5(d) is the only analytic bookkeeping left: Leibniz and
   Schwarz on the tube. Can levels <= 5 be defined directly on the 6-jet of B along Gamma, as identities among the
   Taylor coefficients of B at axis points? Then (C1)-(C3) would be pure jet algebra, and Lemma 5(d) a single lemma:
   the jet of a C^6 field is C^0 in s with the right derivative relations. This is a design question for M153's M1.
2. **Other uses of analyticity next to (N).** [c398917b], [90f798f4] and [8af2d63b] read for C^infinity data, and
   [38754102] holds on whole arcs. Which other facts still use analyticity of real solution data? Candidates are the
   pressure and level-6 chain ([e8042d77], [195cd454]) and the transcendental (T) analyses. For level 6 the same floor
   gives k = 7. The review engine checks this by raising NMAX to 6.

## What it answers

- **The brief.** All three parts are answered.
  - The new composition is written: Theorem 1 and Corollary 2 for C^6 pairs, with no analyticity in the top layer.
    Corollary 3 gives (N) for C^2 fields through Weyl's lemma. The Killing statement moved to Remark 4, for analytic
    pairs.
  - The C^6 interface is given for each input, with k = 6 counted and reproducible.
  - The three corrections to M147 are carried.
- **Premise.** The brief asked the right question for formalization. It changes no mathematics about equilibria: a
  harmonic field is analytic. Its value:
  - The proof of (N) now has one regularity input on top of algebraic or finite-jet inputs.
  - The statement of milestone M1 is fixed: Theorem 1 and Corollary 2 for C^6 pairs, with (C1)-(C6) in their C^6
    form as axioms. Weyl's lemma is needed only for the C^2 form.
- **For the equilibrium problem.** (N) stands as before. A counterexample could only live in an error inside
  (C1)-(C6), now including their C^6 readings (verdict 9), Lemma 5, or Weyl's lemma. (D) still reduces to (T) at
  h_F = 0, for C^6 pairs too (verdict 11, in outline).

## Tools and techniques

- **The maximal subarc ideal.** It gives a prime ideal for the orbit of a C^1 solution of a polynomial ODE on an arc,
  replacing the identity theorem. It applies wherever an argument passes from a real arc to the Zariski closure of
  its orbit, such as the (R5)/(T) and pressure chains.
- **Global constancy by ODE uniqueness at a zero P* of D**, with |Q| = |c| keeping limits in the chart. This replaces
  analytic continuation along a closed axis.
- **The bootstrap P' = D(P) => P smooth.** It removes all jet orders above those of the field rows (C3, W11) from any
  regularity count on {Q != 0}.
- **The review's order engine** (`review/indep_orders.py`, 2 s). It uses real tube coordinates and no (L2)
  substitution, and reports per-coefficient derivative orders and top-coefficient maps. Raise NMAX for level 6.

## Important

- No accepted fact is shown wrong.
- For the round-17 merge:
  - M145 REVIEW's upgrade of [c0286807] to ACCEPTED (exact) should be merged. The new composition cites that grade
    (Errors 3).
  - [aaa52484]'s one-point, C^1-witness extension now has a direct written proof (verdict 6).

## Next steps

1. **Text fixes** (optional, about five lines): Errors 1-3 and 5. Errors 4 is cosmetic.
2. **Graph merge:** the items under Relation to the graph.
3. **Formalization (when Lean resumes): milestone M1.**
   - The statement is Theorem 1 and Corollary 2 for C^6 pairs, with (C1)-(C6) in their C^6 form as axioms.
   - Consider open question 1 before writing the interface.
   - Weyl's lemma is a separate library item, needed only for Corollary 3.
4. **Nothing further is needed** for (N) from this lane's side.
