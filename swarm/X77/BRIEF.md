# X77: flatness in the bundle form: which curvature equations force the fibre loop constant; what the quotient gives for (N) and (AX_p)

Brief by the brief writer (3 Dec). Problem from the user and the orchestrator: X76's referee's open question 1, X76's
bundle form (6)-(7), compared first with X65's open question 4. The user widened it: the flatness question is the main
angle, but you may pursue anything the bundle form gives for (N) or (AX_p), using the graph, without re-proving what is
known.

## The problem

**The bundle form** (X76 `lane/result.md` Section 4, (4)-(7); ACCEPTED, X76 `REVIEW.md` verdicts 1-3, 7-9; not yet in
the graph). On a shell of regular pressure tori with |B| nonconstant on a dense set, the one system has a symmetry
generator K = tau(p) u with closed orbits of period 2 pi: a free circle action, and the quotient is an annulus. On a
tube about a nondegenerate elliptic axis with B != 0 and a smooth generator, the action is free (|M| = 1, no
exceptional fibre), the axis has nowhere-zero curvature, and the quotient is a disk. With a section and fibre angle t
(K = d_t), the equilibrium is base data (omega, Psi, a, v, P, F) on the quotient with i_b omega = -dPsi and
da = -(P' + F' v) omega, together with a metric g on the total space with

    vol_g = dt ^ omega,    g(B, .) = a + F dt,    B = b + v d_t.

Conversely, every positive metric satisfying these gives an exact solution of the one system for g. Beyond the
quotient, the whole problem is that g be flat, and globally that it embed. Only the conformal class of g on ker B^flat,
at fixed area, can depend on t. Over each base point this is a **fibre loop** z: S^1 -> H^2 (two functions).
K is Killing iff z does not depend on t, and then the equilibrium has a Euclidean symmetry (X76 verdict 10).

**The vacuum instance** is P' = F' = 0, F = 1 (u.B = 1, B = grad chi, t = chi). In the coordinates
(s, x, y) = (chi, |B|^2 - 1, G), the metric is X65's (9), `swarm/X65/lane/result.md` l. 157-172, with the loop
(A, C) = (|grad F|^2 - G^2/F, grad F.grad G - G H/F) at fixed determinant (on the core: the Gram entries of
grad F, grad G). X65 takes H = b(F - 1), W = w0; in general H = h(F, G)
and W = w(F, G). Flat and embedded means a QS germ of `statements/N_closed_axis.md`, and h_F < 0 means an elliptic
axis.

**Main question.** In three dimensions Riem(g) = 0 iff Ric(g) = 0: six equations for the two loop functions, plus the
base data. Which of these components, together with positive definiteness and the closed fibres, force d_t z = 0? Work
in both directions:
- a proof that a subsystem forces the loop constant, on a shell, on a tube about the axis, or on the solid torus;
- or curved positive-definite non-Killing models, with closed fibres, showing that a subsystem does not.

**Widened scope.** Anything else the bundle form gives for (N) [2f15dd88] or for (AX_p) [5120c321]. For (AX_p), a
route to the conclusion of Theorem A_p [190c9e49] (u_o = a(p) K, K Killing) that avoids the finite jets would be the
prize.

## What is known (pointers; do not re-derive)

- **One curvature equation is not enough** ([3ce08a68], X65 result.md l. 145-197, `swarm/X65/review/check_bochner_model.py`).
  For every elliptic level-2 datum on a closed embedded curve, there are positive-definite analytic tubes with the
  full strong-QS structure, h_F < 0 and Ric(B, B) = 0 (the scalar Bochner identity). The construction solves
  Ric(B,B) = 0 for A_x by Cauchy-Kovalevskaya on x = 0 with data periodic in s. With t-independent data the same
  construction gives a *Killing* u with h_F < 0. So definiteness without the rest of flatness does not decide the sign
  even for Killing u: the Killing proof needs u^flat/|u|^2 closed (X65 REVIEW verdict 6, the quotient form
  d(l^-1 *_Q d psi) = 0). Signature: [1120cdc4].
- **The loop over the axis.** Over the axis fibre, the loop is the level-2 curve of metrics in H^2 of X60/X63
  ([bfab2817]; `statements/N_closed_axis.md`, objects along the axis). Level 2 leaves it free. If it is constant
  over a closed axis, the axis is a circle and h_F > 0 (X65 REVIEW verdict 5, [20a837b9]). So for (N) it is enough to
  show that the loop over the axis is constant.
- **Jets at the axis are the level hierarchy.** The Taylor expansion of Ric = 0 about the core is the near-axis
  hierarchy. Through level 4 it has non-Killing real elliptic solutions (P* [42a45e8c]); (R5) [4033d044] is open, and
  X75 and M136 are working on it this round. **Do not do jet expansions at the axis.**
- **Linearization at symmetric seeds** is the V(B) problem, solved: [795c032a], [fc7022a9], [2abeef12]. In the
  flux-torus topology near the toroidal vacuum: [3a5d9eb7].
- **Ruled out as complete proofs:**
  - the scalar Bochner identity, quotient maximum principles and orbit averaging ([3ce08a68]);
  - maximum principles for psi, |u|^2, p, |S|^2: none found (`swarm/X65/attach/M126_Thm2_and_failed_attempts.md`);
  - flux-torus integral identities and identities of order <= 2 in u: no sign at symmetric seeds ([63cf5cc4];
    [dbf359bd], CLAIM).
- **Local non-Killing germs.** Euclidean QS germs with non-Killing u exist on the rank-one stratum [93d5fe31], which
  is excluded near a regular closed axis [f362d280]. Without force balance there are more [20072a76]. Vacuum germs on
  U are of finite type [b3921fdc]. So a proof must use rank two, the closed fibres, or the global structure, not only
  local flatness.
- **Pressure.**
  - `statements/AXp.md` Section 2 (the system (S), u.B = 1) and Theorem A_p [190c9e49].
  - X76's identity (5) (REVIEW verdict 7): L_K B^flat = 0, D = (1/tau) d(tau C)/dp, J = -P'(Psi) K - F'(Psi) B. It
    passes between the normalizations of u.
  - With pressure the Killing case exists (tokamaks), so the target is "the loop is constant", not a sign.
- **Brief writer's first test** (`brief/symbol_test.py`, output `brief/symbol_test.txt`, 1 min; exact, internally
  checked, unrefereed). Write h = delta g for a loop variation, so h(B, .) = 0 and tr h = 0. Write n = B/|B| and split
  a conormal as xi = xi_n n + xi_perp.
  1. *The principal symbol of Ric splits relative to B*, at every point, for every loop. The split uses only
     h(B, .) = 0 and tr h = 0, so it holds verbatim in the pressure bundle form:
     - Ric(n, n): symbol 0. It is first order (the Raychaudhuri / Bochner equation).
     - Ric(n, e), e in B^perp: symbol (1/2) xi_n h(xi_perp, e) (Codazzi, two components).
     - The trace of Ric on B^perp: symbol h(xi_perp, xi_perp), the symbol of R (Gauss, one component).
     - The traceless part on B^perp: symbol -(1/2) xi_n^2 h (two components). At top order this is an ODE for the
       loop along the field lines.

     In vacuum, X65's metric is in ADM form over the equipotentials chi = const (lapse |B|^-1, shift -X/F), and these
     are the Gauss, Codazzi, Raychaudhuri and evolution equations of the equipotential surfaces in R^3. Their mean
     curvature div(B/|B|) is fixed by the QS data.
  2. *X65's open question 4, as posed, is degenerate.* On the core, u = B/F, so there Ric(B, u) = Ric(B, B)/F and
     Ric(u, u) = Ric(B, B)/F^2. The Douglis-Nirenberg determinant of {Ric(B,B), Ric(B,u)} and of {Ric(B,B), Ric(u,u)}
     vanishes at the core for every surface through it. Off the core, the second-order symbol of
     Ric(u,u) - Ric(B,B)/F^2 on such surfaces is O(r^2): a Fuchsian problem, which X65's route does not decide.
  3. *Raychaudhuri plus Gauss is not enough either (the construction is not yet written out).* At the core:
     - Ric(B, B) has d/dA_x = d/dC_y = 1/2 and no A_y or C_x;
     - dR/dA_yy = (C^2 + w0^2)/A^2;
     - the Douglis-Nirenberg determinant of {Ric(B,B), R} at the conormal (0, xi_x, xi_y) is
       -xi_y ((A xi_x + C xi_y)^2 + w0^2 xi_y^2) / (2 A^2).

     So the pair is noncharacteristic on y = G = 0 (characteristic on X65's x = 0). Cauchy-Kovalevskaya with data
     A, A_y, C on y = 0, periodic in s and with A(s, 0, 0) nonconstant, should give positive-definite analytic
     non-Killing tubes with h_F < 0 and Ric(B,B) = R = 0, as in [3ce08a68]. The same holds for Ric(B,B) paired with
     any transverse coordinate component Ric_xx, Ric_xy or Ric_yy.

     By item 1, every pair with a Codazzi or evolution component is characteristic at the core, on every surface
     through it.

  **Consequence.** A proof that flatness forces the loop constant must use the four components that differentiate
  along B (Codazzi and evolution). They are characteristic on every surface containing B. So the closure of the core
  and of the fibres must enter as a condition on the return map around the torus, not through a Cauchy problem
  along it.

## What is wanted

**Primary: the main question.**
- *The component map, beyond pairs.* Take the subsystems that contain Codazzi or evolution components, with or
  without Raychaudhuri and Gauss. The contracted Bianchi identities give three differential relations among the six
  components; account for them. For each subsystem, either:
  - construct curved positive-definite non-Killing models with closed fibres (for (N), at a closed core with
    h_F < 0), or
  - prove that the subsystem with definiteness forces d_t z = 0.

  Find a minimal forcing subsystem, if one exists. Write out item 3 of the first test as a theorem (it extends
  [3ce08a68]).
- *A positive mechanism that is not perturbative in the fibre.* Find an identity or inequality that uses:
  - the closed fibres;
  - definiteness (the loop lives in H^2, of curvature -1);
  - the content of the Codazzi and evolution equations.

  Any such argument must fail on X65's curved models and on the models of item 3. Test it there.

**Widened.**
- *(N):* show that the loop over the axis fibre is constant; by X65 REVIEW verdict 5 that is enough.
- *Pressure:* build the analogue of X65's model in the pressure bundle form (P' != 0, statements/AXp.md
  normalization or X76's), draw the component map there, and aim at "the loop is constant" on the full-profile branch.
- Anything else the quotient gives for (N) or (AX_p). Check the graph first (`swarm/sw facts render --index`,
  `swarm/sw facts show <id>`).

**What we learn if it works.** Suppose a subsystem together with definiteness forces the loop constant on regular
shells, or on a tube about the axis. Then:
- u is Killing there;
- (N) follows, with the maximum principle in the Killing case (X65 REVIEW verdict 6);
- so does the pressure problem on regular shells of the full-profile branch.

A counterexample could then live only where the bundle form does not apply:
- tori with constant |B| (isodynamic) accumulating, where the raw quotient is not T1;
- closed-line plateaus of the two-term branch (X76 (8));
- degenerate axes (Q9 [06d4c149]; Theorem B [0aaac2d6]);
- (W)-only fields.

`result.md` must state where a counterexample can still live after your result, as an explicit set.

**What we learn if it fails.** Suppose every proper subsystem admits non-Killing curved models. Then a proof must use
the whole overdetermined flatness system, which at the axis is the level hierarchy. The geometric route then has no
shortcut past (R5), and the project should put its weight on (R5) and on its global side. Report it plainly: which
mechanism failed, and on which model.

## Angle

Start from X76's open question 1 and from the first test. Think in the bundle:
- the loop z(t) in H^2 over each base point;
- the field lines, which project to the circles Psi = const and wind in the fibre with return angle Delta;
- the closed fibres;
- the evolution equations, which run along B and not along the fibre.

Prefer structure (an identity, a convexity, a reason) to case lists. Use computation for exact checks and for
deciding between routes. Do not re-derive:
- the quotient itself (X76 verdicts 1-3);
- the linearization at symmetric seeds;
- axis jets;
- the arguments ruled out above.

## Setup

- Agent: Astra (gpt-6.2-astra), maximum effort, in the repository (`swarm/ORCH/codex_lane.sh`). Rules: `rules/LANE.md`,
  `rules/COMMON.md`.
- Cores 4-7 (`swarm/sw run X77 ...`), memory 3 GB (`SW_MEM_GB=3`). Beside you: X75's referee (cores 0-3) and M136
  (cores 8-11).
- Time limit: 4 hours from the start, 3 Dec 09:55.
- The cluster is available through `swarm/sw ask` (`rules/LANE.md`).

## Reading

- X76 `lane/result.md`, Sections 1, 2, 4 and 5 (l. 13-64, 96-181). X76 `REVIEW.md`, verdicts 1-4 and 7-10 (what is
  accepted) and open question 1.
- X65 `lane/result.md` l. 124-197 (the area excess, the model (9), the insufficiency theorem). X65 `REVIEW.md`,
  verdicts 5-7 and open question 4. `swarm/X65/review/check_bochner_model.py`.
- `statements/N_closed_axis.md`. Facts [3ce08a68], [2f15dd88] (its Missing line and Notes), [1120cdc4].
- For pressure: `statements/AXp.md` Section 2 and [190c9e49].
- This lane's `brief/symbol_test.py` and `brief/symbol_test.txt`.
