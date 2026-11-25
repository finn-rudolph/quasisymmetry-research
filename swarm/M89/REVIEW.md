Last updated 2026-11-25 08:24 by M89, referee (Claude Opus 5.5)

# M89 REVIEW: `swarm/M64/review/ref_u2jet_sym.py` (fact e78f3c05 at s0 != 0) and Theorem 1's restricted container form

Task: `rounds/R11/LANES.md` (M89), `rounds/R11/IDEAS.md` I71 (a). A referee reading of the 62-line script that M64's
referee wrote and ran, which grades the s0 != 0 case of e78f3c05 (nr2 = q/2, ni2 = -r/2); then the candidate fact of
I71. I wrote neither the script, nor the container theorem, nor Remark C2 or its second reading.

Read: `rules/COMMON.md`, `rules/REFEREE.md`, `knowledge/graph/README.md`; the script and its two outputs;
`swarm/M64/review/referee_log.txt` (l. 37-39), `ref_u2jet.py` and its three outputs; `swarm/M31/qexp.py` (all: QEng,
canon, line_series, chi, chi_at_stage, fields, solve_stage); `swarm/M27/theorem.md` Sec. 0-1, Sec. 3 (AX, Theorem A,
Remark 3); `swarm/M40/theorem.md` Sec. 0, 2 (Theorem 2, Cor. 2.1); `swarm/M40/PRIOR_ART.md` check 3;
`swarm/M40/REVIEW.md` v4; `swarm/M25/theorem.md` Sec. 2.1-2.2, Lemma 3, Prop. 4 (b); `swarm/M64/REVIEW.md` header,
v1, v2, v8, Errors; `swarm/M50/e50.py` (docstring); `rounds/R10/container_theorem.md` (all, with the second reading
SR1-SR3); the facts e78f3c05, 8da8c3b8, 0daabb1d, 30948700, ae63ff29, 13aaadad, b439afee, 892a2711; I70, I71.

Runs (cores 8-11, `swarm/M89/review/referee_log.txt`): the script rerun with s0 = 0 and s0 symbolic, 0.05 s each, both
outputs identical to the stored files (twice); e50 at two new rational points with s0 != 0 (1 s each); an independent
engine `swarm/M89/review/ref89_u2jet.py` (sympy, 0.4 s) with two negative controls, and `ref89_compare.py` (13 s), the
full 2-jet of u from qexp against it.

## Verdicts

1. **e78f3c05 at s0 != 0** (statement: at an axis-type point in normal form, complex (h0, g0, s0) with g0 != 0, on
   every invariant stage-L jet, L >= 6: nr2 = q/2, ni2 = -r/2, q = d_x^2 u_z(0), r = d_x^2 u_y(0) in M40's frame).
   **ACCEPTED (exact, computer-assisted; an identity in qexp's coordinates with (h0, g0, s0) and every line unknown
   symbolic, only g0 inverted), relative to qexp's coordinates (M25's harmonic expansion and Lemma 3, 0daabb1d) and
   the frame map (x, y, z)_40 = (x, -z, y)_31, whose orientation is now checked against M40's whole normal form. It
   holds for all s0, not only at s0 = 0; checked by an independent engine (all symbolic) and by e50 at five rational
   points (four with s0 != 0), and re-derived by hand (below).**
   - The script, line by line. l. 5-8: qexp from `swarm/M31` (unchanged since 5a493a2), `QEng(6, 'sym', 'sym', S0)`
     with S0 = `'0'` or `'sym'`: h0, g0 symbolic, s0 a ring variable or 0. s0 enters qexp's line data only where it
     should: a1 = g0/2 - 2h0 + 2s0, Im p = h0 - g0/2 - 2s0 (qexp l. 80-81) and s(X) in (E0) (l. 203, 218); my engine
     solves a1 and p from k(0) = 1, h(0) = h0, g(0) = g0 and gets these values. l. 9-10: `solve_stage(5)`, `(6)` solve
     the c_5 jets (pivots rational x g0, Fact E); they cannot reach the three coefficients (c_5 enters chi at transverse
     degree 5, hence N and W at transverse degree >= 2, and the three coefficients have transverse degree <= 1; in my
     engine c_5 occurs only in [y^2], [yz], [z^2] of u_z). l. 11-13: chi to degree 6, `fields`: B, F = |B|^2, G =
     B.grad F, N = grad F x grad G, W = N.B (qexp l. 340-352), exact to total degree 3, enough for degree 2. l. 14-19:
     W(0) = 2 g0 for s0 symbolic too; the inverse inv0 = zg/2 is asserted (W0 inv0 = 1 after `canon`, the termwise
     g0 zg = 1, a normal form of Q[g0, 1/g0]), so a W(0) depending on s0 would stop the script. l. 26-49 (`u2`): the
     degree-<=2 parts of N_i and W, w = (W - W0)/W0 without constant term, 1/W = (1/W0)(1 - w + w^2), exact to degree
     2; products truncated at degree 2; the coefficient at a key (i, j, l) = exponents of (x, y, z) in M31's frame
     (qexp `chi`, l. 306-328). l. 52-54: [x^2]u_z, [x^2]u_y, [xz]u_x in M31's frame. l. 57-59: the frame map, u_y^40 =
     -u_z^31, u_z^40 = u_y^31, [x y]_40 = -[x z]_31 (y_40 = -z_31). l. 60-62: canonical forms compared with ni2, nr2
     and 2 s1 + 2 ni2 - 2 s0 (a difference of canonical forms is canonical, so `is_zero` is a valid test). Nothing
     assumes s0 = 0; only the docstring's first line is stale (Errors 1).
   - The outputs say what the fact quotes: `ref_u2jet_sym_s0_sym.txt`: [x^2]u_y(40) = -ni2, [x^2]u_z(40) = nr2,
     [x y]u_x(40) = -2 s0 + 2 s1v + 2 ni2, "True"; `..._s0_0.txt` the same with the s0 term absent. So q = 2 [x^2]u_z
     = 2 nr2 and r = 2 [x^2]u_y = -2 ni2 for all s0; the "-2 s0" of M64's Errors 6 sits in [xy]u_x only. Reruns
     identical; M64's cited files are in git (`git ls-files`).
   - Independent engine (`ref89_u2jet.py`, sympy sparse polynomials, no code from qexp, e50 or M64's scripts): chi to
     degree 5 from the written formulas (M25 Sec. 2.1, Lemma 3 (b), (E0); M27 (1.1)), u = N/W to degree 2 with all 19
     unknowns and (h0, g0, s0) symbolic. Delta chi = 0 to degree 3; u_y + i u_z = m on l to order X^2; with the frame
     map, M40's normal form holds entry by entry (B(0) = u(0) = e_z; Hess chi(0) = [[0, h0, 1], [h0, 0, 0],
     [1, 0, 0]], i.e. P = 0, T = -h0; grad u(0) with u11 = 0, u12 = h0 - g0/2, u21 = 2s0 - h0 + g0/2; W(0) = 2 g0);
     q = 2 nr2, r = -2 ni2, [x y]u_x = 2 s1 + 2 ni2 - 2 s0. Controls: the other orientation (x, z, y)_31 gives
     chi_xy = -h0, the wrong u21 and r = +2 ni2 (rejected); +2 g a instead of -2 g a in 24 gamma_3 breaks u_c = m
     (rejected). `ref89_compare.py`: the whole 2-jet of u = N/W (13 non-zero coefficients, c-jets left free) from qexp's
     `fields` equals this engine's. Also d_xz u_x(0) = -2 nr2 - 2 h0 s0 in M40's frame, which with the identity
     d_xz u_x = -q - 2hs that M40's prior-art check found on M40's model (check 3) is again q = 2 nr2 at s0 != 0.
   - e50 (`ref_u2jet.py`): at (1, 6, 1) and (-7/4, 3/5, -9/2) both entries exact (`swarm/M89/review/ref_u2jet_*.txt`);
     with M64's referee's (2/3, -7/5, 3/4), (-5/2, 11/3, 1/7), (3, 5, 0): five points, four with s0 != 0. e50 shares
     qexp's model and formulas, not its code.
   - Hand derivation (mine; not graded by anyone). (i) For every chi with B, k, W != 0 on l, the line functions of u
     = N/W satisfy M25 Lemma 3 (a) u_c c_1 = 1 - i a (u_c = u_y + i u_z, c_1 = B_y - i B_z on l) and (b), off shell
     (0daabb1d). qexp's chi has c_1 = (1 - i a)/m, whose lambda = c_1'/c_1 = k + i h defines qexp's (k, h), and c_3 =
     gamma_3 c_1^2 / conj(c_1) with gamma_3 = (b) at qexp's (k, h, a, g). The imaginary part of (b) fixes g from (k,
     h, gamma_3), the real part then fixes g a; with g(x0) = g0 != 0 the witness's line functions are qexp's a and g
     (and s by (E0), k(x0) = 1). (ii) So u_c = (1 - i a)/c_1 = m on l as power series at x0: [X^2](u_y + i u_z) = nr2
     + i ni2 in M31's frame (and [X^1] = p, [X^0] = 1). (iii) The frame map is w_40 = i w_31, a rotation by pi/2
     about l; vectors turn like w, so (u_y + i u_z)^40 = i m on l and [X^2]: r/2 + i q/2 = -ni2 + i nr2. The
     orientation is forced by M40's normal form: B(0) = e_z gives z_40 = y_31; chi = y + xy - h0 xz + O(3) in M31's
     frame gives chi_xz = 1 only with x_40 = x_31 and chi_xy = -T = h0 only with y_40 = -z_31; at order 1 this gives
     d_x u_z^40 = Re p = -1 and d_x u_y^40 = -Im p = u21, as M40's grad u(0) requires. (iv) A jet of N_L has the
     witness N/W through degree L - 3: for curl-free B, u.grad F = B.grad(u.B) + B.[u, B] and u.grad G = B(u.grad F)
     + [u, B](F), and W u = (u.B) N + (u.grad F)(grad G x B) + (u.grad G)(B x grad F) (M25 Lemma 1 (b) on jets; for a
     field u = N/W exactly, M24 Step 0). No step uses s0 = 0. This would make the level "proved" once another referee
     reads it (Open ends).
   - Scope (unchanged): the two coordinates; the uniqueness of the CORE10 point with given (nr2, ni2) stays with the
     users (M81 REVIEW v1-2), and that M40's engine and qexp describe the same jets is the tools' validity (388e24d8).

2. **Theorem 1, restricted container form** (I71's candidate; new fact 4fdfb117): for a field as in Theorem 1 and its
   normal-form data (h0, g0, s0) at a crossing, (h0, g0, s0) lies in (pi(E_T(R)) cap D_ell) cup ((pi(E_A(R)) cap
   D_ell,0) x {0}), E_A = {invariant stage-9 y over (h, g, 0), g != 0, q(y) != 0, (1, -1) in Pi(y)}; so no such field
   has data at a crossing outside pi(E_T(R)) cup (pi(E_A(R)) x {0}). **ACCEPTED (exact, relative to qexp; a
   composition of ACCEPTED statements, each step read against its source), with the (ii-a) second target and (ii-b)
   as its only finite inputs, both proved; it needs e78f3c05 only at s0 = 0, so verdict 1 is not used.**
   - s0 != 0: Theorem C (a) (30948700, SR1 ACCEPTED): pi(E_T(R)) cap D_ell, no (AX) input.
   - s0 = 0: Theorem C (b) (SR1; uses dc3f3ff7, cefabb8d): D_ell,0 and nr2 != 0 at x0. The stage-9 truncation y of the
     field's stage-10 jet at x0 is a real invariant jet over (h0, g0, 0) (Step 2 of the proof), so v(y) in Pi(y)
     (ae63ff29, M40 Theorem 2, ACCEPTED; no hypothesis on h, s; J need not be invariant), and v(y) = q(y)(1, -1) at
     s = 0 (Cor. 2.1 (b)). q(y) = 2 nr2 != 0 by e78f3c05 at s0 = 0 (exact | ACCEPTED, M64 v8; the field's witness is
     u = N/W, M24 Step 0; y in M40's normal form and the line data in qexp's are one jet, both with k0 = 1 and
     |B(x0)| = 1, up to the rotation w_40 = i w_31). Pi(y) is a real subspace, so (1, -1) in Pi(y) and y in E_A(R).
     This is Remark C2, which SR2 grades "ACCEPTED (exact, computer-assisted, relative to qexp)"; the composition with
     (a) is SR2's own sentence ("With (a): Theorem 1 holds, with no open finite input, ..."), read here once more
     against the files.
   - For whichever of the two reachable normal forms ((h, g, s) -> -(h, g, s), SR1 item 2): each is a real invariant
     jet over its own data, and the statement holds for each.
   - What it says: Theorem 1 needs the (ii-a) first target (f55883cb) only over pi(E_A(R)) cap D_ell,0, and (AX)(i)
     only over pi(E_T(R)) cap D_ell; with f55883cb, 30948700's full form. What it does not say: E_A was never computed
     (I70); pi(E_A(R)) may be empty, finite or larger.

## Errors and overstatements

1. `swarm/M64/review/ref_u2jet_sym.py` l. 1: "the 2-jet dictionary at s0 = 0 with (h0, g0) symbolic": the script takes
   s0 from its argument and was run with s0 symbolic; l. 3 already carries the -2 s0 term. Correct: "with (h0, g0)
   symbolic and s0 = argv[1] (0, sym or a rational)". Harmless; not edited (another referee's file).
2. `swarm/M64/REVIEW.md` Independent work (l. 26-27): "it holds at s0 = 0, and in general up to a background term
   -2 s0 (Errors 6)" reads as if the whole dictionary held only at s0 = 0. Correct: [x^2]u_y = -ni2 and q = 2 nr2 hold
   for all s0 (the stored s0-symbolic run); only [xy]u_x carries -2 s0. Verdict 8's "exact with h0, g0 symbolic" omits
   that run. e78f3c05's first entry quoted the Independent-work line as its verdict; it now quotes verdict 1.
3. e78f3c05's `missing` (before this review): "U = c_1 (u_c)'' ... (M25 Lemma 3 (b), Sec. 2.2)": U is defined in M25
   Proposition 4 (b); what the hand proof needs is Lemma 3 (a) and (b) (verdict 1). Replaced.
4. `rounds/R11/LANES.md` and I71 say "60 lines": 62. Immaterial.

## Graph changes

- e78f3c05 "Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates)": the first entry (exact, all
  (h0, g0, s0)) grade none -> ACCEPTED, quoting verdict 1; engines and files extended (ref89, e50 at five points);
  checked_by sympy added; `missing` rewritten (level proved: another referee's reading of the hand derivation); notes
  rewritten. The s0 = 0 entry (M64 v8) and the M40 v4 entry unchanged.
- New 4fdfb117 "Theorem 1, restricted container form: pi(E_T(R)) cup (pi(E_A(R)) x {0})" (implication, group Theorem
  1; assumes dc3f3ff7, cefabb8d, both proved; exact | ACCEPTED quoting SR2 and verdict 2; depends_on 30948700,
  ae63ff29, e78f3c05); `layout.toml`: after 30948700.
- 30948700 "Theorem 1, container form: (AX)(i) replaced by pi(E_T(R))": the C2 note bullet points to 4fdfb117.
- 13aaadad "Stage 10 excludes the real E_T jet (M65)", b439afee "Stage 10 excludes the 1464 certified real E_T jets
  over h = 1 (M81)": notes: the dictionary they use (E_T jets have s != 0) is ACCEPTED for all s0 (verdict 1). Levels
  and grades unchanged (exact | ACCEPTED); the "grade none" dictionary under them is gone.
- `swarm/sw facts check`: see the end of this file.

## Knowledge changes

- K57 (`knowledge/process.md`): one sentence on a cheap independent symbolic engine (sympy sparse polynomial rings with
  truncated products: 0.4 s here; the same formulas in sympy expressions did not finish in 25 min).
- `knowledge/attempts.md`, (ii-a) first target, Statement: Theorem 1 needs it only over pi(E_A(R)) cap D_ell,0
  (4fdfb117).
- `knowledge/review_log.md`: rows for both.

## Ideas and unexplained observations

- I71 (`rounds/R11/IDEAS.md`): (a) worked (verdicts 1-2): e78f3c05 ACCEPTED for all s0, the candidate fact is
  4fdfb117. State: (a) done; (b) open.
- I70: its premise now rests on ACCEPTED pieces: the first target is needed only over pi(E_A(R)) cap D_ell,0
  (4fdfb117); "It rests on q = 2 nr2 (I71)" replaced.
- Observation, not added to IDEAS (no decision depends on it): in M40's frame the engine gives d_y^2 u_z(0) =
  -(q + 4hs) = -v_1(y) identically, beside d_xz u_x(0) = -q - 2hs; presumably the level-3 relations of M40 Lemma 1.

## Open ends

- e78f3c05 at level proved: another referee's reading of the hand derivation in verdict 1 (half an hour). Nothing
  downstream needs it; every user is exact.
- E_A (I70): with 4fdfb117 the first target matters for Theorem 1 only over pi(E_A(R)) cap D_ell,0; computing E_A is
  the s0 = 0 counterpart of M81's work.
- I71 (b) (a Hensel-lifted rigid point bounds the container) is open.

`swarm/sw facts check` (2026-11-25 08:18, this review's changes): 197 facts, 0 errors, 1 warning (the known one:
0e3b3ff8 assumes the refuted accd84a5). At 08:18 the working tree also held M61's referee's concurrent edits of
3bf648c8 and b9112a7a, whose two "file not found" errors (`swarm/M61/review/ref_runs.txt`, `restrict_g6.txt`, not yet
written) are not from this review; on a copy of the graph with those two files at HEAD the check gives the line above.
