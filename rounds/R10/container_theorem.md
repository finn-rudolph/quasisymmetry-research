Last updated 2026-11-24 17:53 by the second referee of the container theorem (Claude Opus 5.5)

# The container theorem: Theorem 1 off pi(E_T(R)) (Route A of `rounds/R10/STRATEGY_i.md` Sec. 2)

Asked for by the user on 11-23. Statement proposed by the strategy assessor (Route A); the statement below, its proof
by pointers and the grades are the referee's. Evidence words as in `rules/COMMON.md`; facts by id
(`swarm/sw facts show <id>`). Nothing new was computed except one small reading of M79's certified points (Sec. 3).

Read: `rules/COMMON.md`, `rules/REFEREE.md`; `rounds/R10/STRATEGY_i.md`; `swarm/M40/theorem.md` (all);
`swarm/M70/REVIEW.md` (verdicts 1-9, errors); `swarm/M27/theorem.md` Sec. 2-3 (Lemma F, Theorem A);
`swarm/M24/theorem.md` Sec. 5 (Theorem 1, Steps 0-4); `swarm/M65/scope.md` (all); the entries c288533e, 6394de0d,
71997388, f785685f, 73f54d5f, fc3ae9bc, 1ca0e753, f55883cb, dc3f3ff7, cefabb8d, dd5bb762, ae63ff29, 388e24d8,
13abce5a, 29d8475f, 902f1626, b86eef18, edc3b52d, 13aaadad, 45dd7b17, 773c608c, c9108d5f; `swarm/M79/final_realpts.txt`,
`swarm/M79/review/ref_cert_real.txt`; `swarm/M81/points_summary.txt` (unrefereed).

## 1. Statement

**Setting.** (chi, u) satisfies the hypotheses of Theorem 1 (M24 Sec. 5: vacuum, witness u, closed axis Gamma with a
definite transverse Hessian of psi, stellarator symmetry about a line l). x0 is a crossing of l with Gamma (one of the
two fixed points of sigma on Gamma, M24 Step 1). (h0, g0, s0) are the real parameters of the jets of (chi, u) at x0 in
normal form (M27 Sec. 3 = M40 Sec. 0 = M65 `scope.md` Sec. 1: X27's normal form, k0 = 1, W = 2 g0); g0 != 0.
For an invariant stage-9 jet y: v(y) = (q + 4hs, -q + (g - 4h) s), q = d_x^2 u_z(0), and Pi(y) = (dP, du11)(odd part
of T_y N_9) (M40 Sec. 0-2). E_T = {invariant y over (h, g, s): g s != 0, v(y) in Pi(y)} (dd5bb762); E_T(R) its real
jets; pi(y) = (h, g, s). D_ell = {g s != 0, g (g - 4h + 4s) > 0}, D_ell,0 = {g (g - 4h) > 0} (6394de0d).

**Theorem C.**
- (a) If s0 != 0, then (h0, g0, s0) lies in pi(E_T(R)) and in D_ell. No (AX) input is used.
- (b) If s0 = 0, then (h0, g0) lies in D_ell,0 and nr2 != 0 at x0; so the (ii-a) first target (f55883cb) fails at
  (h0, g0) at every stage L >= 10. Uses (ii-b) (cefabb8d) and the (ii-a) second target (dc3f3ff7), both proved.

**Corollary C (Theorem 1, container form).**
- Unconditionally: no field as in Theorem 1 has, at some crossing, s0 != 0 and data outside pi(E_T(R)).
- Given the (ii-a) first target at some finite stage at every real (h0, g0) in D_ell,0 (f55883cb at stage 10
  suffices; today CLAIM: every piece mod 65521, the plane chart AN there by M61, unrefereed; every piece but that
  chart at a second prime; f55883cb note, STRATEGY Sec. 6): no field as in Theorem 1 has,
  at some crossing, data outside pi(E_T(R)). So (AX)(i), the hypothesis of Theorem 1 that is open on all of D_ell,
  is replaced by "the crossing data avoid the real set pi(E_T(R)) inside D_ell".
- One crossing suffices: the field is excluded as soon as the data at one of the crossings avoid the set.

**Remarks.**
- C1 (with generic validity). Also (h0, g0, s0) in Z(R) when s0 != 0, Z the proper Zariski-closed set of fc3ae9bc
  (through f785685f and Theorem 1's footing: off Z, (AX)(i) holds at stage 10 and contradicts the solution's
  10-jet). So the data of a field with s0 != 0 lie in pi(E_T(R)) cap Z(R) cap D_ell, a semialgebraic set of dimension at
  most 2 (from Z). Level exact (computer-assisted, through fc3ae9bc), not proved by hand.
- C2 (a restricted form for s0 = 0). By M40 Cor. 2.1 (b) (ae63ff29), if s0 = 0 the truncation y of the solution's
  10-jet has q(y) = 0 or v(y) = q(y)(1, -1) in Pi(y). With the identification q = 2 nr2, q(y) = 0 leads to the
  contradiction of (b), so (h0, g0) lies in pi(E_A(R)), E_A = {invariant y over (h, g, 0), g != 0, q(y) != 0,
  (1, -1) in Pi(y)}. This makes the corollary unconditional in the restricted form "off pi(E_T(R)) cup (pi(E_A(R)) x
  {0})". It rests on q = 2 nr2, which is an identification checked by comparisons of engines (388e24d8: exact mod p on
  one slice in two engines, one slice over Q; 14 slices against CORE10), not proved. E_A is expected finite (two
  conditions on a 2-fold, STRATEGY Sec. 7) and was never computed; M40's census of F_53^2 found no F_53-point
  (`swarm/M40/result.md` l. 134; CLAIM, one prime).
- C3 (what it does not say). It decides no point of D_ell and proves no part of (AX)(i); the set it names is a
  container of the failure set, which may be empty. It is a statement about fields (both jet formalisms are applied
  to the one analytic solution), not an equivalence between M40's jets and M25's line-system jets.

## 2. Proof by pointers

1. **The jets of the solution.** M24 Steps 0-1 (`swarm/M24/theorem.md` l. 291-305): W != 0 on Gamma (Lemma N (a)),
   u real-analytic and anti-invariant near Gamma (Lemma N (b)); x0 lies on l; at every point of the segment I of l
   through x0, the L-jet of (chi, u) in normal form is a real invariant stage-L jet, every L; k, g != 0 at x0. M27
   Theorem A (proof, l. 170-181) and M65 Prop. S (b) apply (AX) to exactly this 10-jet. Graded: c288533e (ACCEPTED as
   an implication, footing M71 REVIEW verdict 12), 6394de0d (ACCEPTED).
2. **Re-centring.** Let J be the 10-jet at x0 and y its stage-9 truncation: J is in N_10 (it is the jet of an exact
   solution, so it satisfies the equations of guide Definition 4.1 to every order), y is in N_9 and invariant over
   (h0, g0, s0), and y is real. M40 Theorem 2 (ae63ff29, ACCEPTED) gives v(y) in Pi(y); it needs no invariance of J
   and no hypothesis on h, s (M70 REVIEW verdict 4). y and v(y) are real and Pi(y) is the image of the kernel of a
   real matrix, so v(y) lies in the real Pi(y).
3. **(a).** s0 != 0 and g0 != 0, so y is in E_T(R) and (h0, g0, s0) = pi(y) is in pi(E_T(R)). The transverse
   Hessian of psi at x0 is c diag(-v0/2, -g0/2), c != 0 (6394de0d, M65 (F1)); it is definite, so g0 v0 > 0: D_ell.
4. **(b).** s0 = 0: g0 (g0 - 4h0) > 0 as in 3. Suppose nr2 = 0 at x0. The jets of the line functions at x0 satisfy
   the conditions of every nominal stage (c288533e, note 1; M25 Lemma 1, Prop. 2), so dc3f3ff7 (all complex (h0, g0),
   stage 10) gives ni2 = 0, hence n2 = 0 (U(x0) = 0), and cefabb8d gives s1 = 0, n3 = 0 (s' = U' = 0; M27 Sec. 3,
   Remark 3). Lemma F (M27 Sec. 2) gives s = U = 0 near x0, then u is Killing (M22 Cor. 3) and Lemma K contradicts the
   definite Hessian (M24 Step 4). So nr2 != 0 at x0, and for every L the solution's L-jet is a real jet with s0 = 0
   and nr2 != 0: the first target fails at (h0, g0) at stage L.
5. **Corollary.** (a) and (b) restated. With the first target at (h0, g0), case (b) is impossible, so s0 != 0 and (a)
   applies.

Checks made against the entries and files:
- Normal forms: M40's invariant second jet (T, u12, u21) = (-h, h - g/2, 2s - h + g/2) is M27's (a, h, k, r, t) =
  (0, h, 1, h - g/2, 2s - h + g/2) (M65 `scope.md` (F1) uses both); so the (h, g, s) of E_T, of D_ell and of Theorem
  1's crossing data are the same parameters. The reflection b -> -b maps (h, g, s) to -(h, g, s) (M65 Remark 3);
  Theorem C holds for whichever normal form is reached, since each is a real invariant jet over its own parameters.
- The two jet formalisms: Theorem C (a) uses only the (chi, u) jet (M40's N_L); (b) uses only the line-system jets
  (M25/M31: nr2, ni2, n3, s1). The solution has both; no dictionary between them is used except in C2 (q = 2 nr2).
- Real versus complex: (AX)(i) is about real jets and the truncation of a real jet is real, so the real set
  pi(E_T(R)) suffices; dd5bb762 states the container with E_T over C, the real refinement is immediate.
- Finite stages: only the stage-10 jet is used in (a); in (b) any stage, as in c288533e note 1.
- Nothing from 13abce5a (in outline), from M40's engine (388e24d8, open) or from any CLAIM is used in Theorem C and
  the corollary. The engine enters only the description of the set (Sec. 3) and C2.

## 3. The set pi(E_T(R))

**What "explicit" means.** Two levels.
- Intrinsic: N_9 (invariant, normal form) is cut out by explicit polynomials over Q (the Taylor coefficients of
  Delta chi, div u, [u, B], u.B - 1 to the orders of guide Definition 4.1) and Pi(y) is read off their Jacobian at y.
  So E_T is a constructible set defined over Q, E_T(R) is semialgebraic, and pi(E_T(R)) is semialgebraic and
  Q-definable (Tarski-Seidenberg). This is the set Theorem C names; it involves no engine.
- Computational: in M40's engine (M56's Q-model), on h g s != 0, E_T = {EC9 = 0 and N(y) [w; v(y)] = 0 for some w}
  with the exact cores EC9 (5 unknowns) and N (6 rows) (176699ef, e5f61417; ACCEPTED, exact on the Q-model), i.e.
  M70's 11 x 11 kernel form or M65's 56 x 56 system in (y, w, g, s) over h. That this model describes N_9 is
  cross-checked at samples only (388e24d8, status open: JetSys at 20 jets mod p, CORE10 at 14 slices, M65's real jet
  to 645 digits). Every certified point below is a point of the model's E_T.
- Not explicit as a zero set in (h, g, s): no polynomial vanishing on pi(E_T) is known. Computing one is the
  elimination that is walled (K63; M70 REVIEW verdict 7; ET_LINES and ET_PLANES gave no answer): a component through
  each of the two known F_p-points has degree >= 126 mod 43, 53 (29d8475f; a CLAIM over C), E_T has > 10^4 points
  over h = 1 (902f1626). What is explicit is membership: at a rational (h, g, s) it is a finite computation (the
  536-sheeted real fibre and the rank test for v in Pi at each real jet; M40's slice test, seconds mod p; exactly by
  certified boxes as M65 and M79 did).

**Closedness.** Not known, and not needed. Two reasons it may fail: (1) "v in Pi" is the rank condition
rank [N_w | N_v v] = rank N_w, closed only where rank N_w is locally constant; (2) the projection is not proper:
stage-9 sheets escape to infinity over an escape locus (M68 REVIEW verdicts 2-5, CLAIM; 322e3b60 for h0 = s0), so a
limit of points of pi(E_T(R)) inside D_ell need not be in pi(E_T(R)). Corollary C holds a fortiori off any superset,
for instance the closure of pi(E_T(R)) in D_ell (closed, semialgebraic, of the same dimension).

**Dimension.**
- At least 1 (exact, on the Q-model): each of the 1127 certified real points (b86eef18) is a regular zero of the
  square 56 x 56 system with h as parameter, so by the implicit function theorem pi(E_T(R)) contains a real-analytic
  arc through it, transversal to h = 1 (as 902f1626 states for its points). Their (g, s) are pairwise distinct
  (float values of `swarm/M79/final_realpts.txt` at least 3.6e-4 apart in max-norm, certified zeros within 1e-6;
  read here, not a new certificate): pi(E_T(R)) cap {h = 1} has at least 1127 points, 434 of them in D_ell (233 with
  g, s < 0; 137 with g < 0 < s; 54 with g, s > 0; 10 with s < 0 < g).
- At most 1: CLAIM (plane censuses, M70 prior; M70/ET_LINES gave no answer). A component of dimension 2 is not
  excluded.
- At most 2 for pi(E_T(R)) itself: not proved. It would follow from one point of the stage-9 cover with rank M = 28
  (then Pi = 0 there, and the non-rigid set, which contains E_T, is a proper closed subset of the cover's dominant
  part; components of the model that do not dominate the parameter space project into a proper closed set anyway)
  together with the irreducibility of the dominant part (13abce5a, accepted in outline, computed on CORE10's cover;
  for M40's model it needs the identification of the two covers, 388e24d8, CLAIM). A mod-p point with rank M = 28 is
  not enough by itself (a bad prime can carry extra components); it has to be a regular point of its fibre so that it
  lifts by Hensel to a Z_p-point of the cover, where the minor stays non-zero. This is STRATEGY Route A's "cheapest
  first test", sharpened; not run here.
- For the corollary the bound at most 2 holds anyway for the effective set pi(E_T(R)) cap Z(R) cap D_ell (Remark C1).

**Known points and what stage 10 says there.** 1127 certified real points over h = 1, 434 in D_ell (b86eef18,
exact); > 10^4 complex points over h = 1 (902f1626, exact); >= 183889 points of one component over h = 1 (edc3b52d,
numerical); M65's arc for h in [0.405, 1.807], all in D_ell (13aaadad note, numerical). Stage 10 excludes M65's jet
(13aaadad, exact) and, per M81, all 434 certified real points in D_ell (`swarm/M81/points_summary.txt`; CLAIM,
unrefereed). Excluding jets shrinks the failure set, not pi(E_T(R)): Corollary C is stated with the container, and a
sharper statement would use the jets of E_T(R) that extend to real invariant stage-10 jets, which is (i) itself.

## 4. New content or restatement?

- Not new mathematics. The container is M40 Sec. 5 ("reduction of the support"), M40 REVIEW Errors 3, M70 REVIEW
  verdict 4 (dd5bb762); M70's referee already lists it as "not new". The step from jets to fields is Theorem 1's own
  proof (M24 Steps 0-1, M27 Theorem A, M65 Prop. S).
- New as a statement about Theorem 1: (AX)(i) is no longer a hypothesis of Theorem 1 for fields with s0 != 0 whose
  data at one crossing avoid pi(E_T(R)); this class is excluded with no open finite input. Before, the graph gave
  Theorem 1 off Z only (fc3ae9bc via f785685f), with Z not explicit. Now the exceptional set has an explicit,
  Q-definable superset with a membership test and certified points, and the effective set lies in
  pi(E_T(R)) cap Z(R) cap D_ell. Part (b) makes explicit that the s0 = 0 case needs only the first target.
- Worth a fact: yes, a short implication in group Theorem 1, because it changes how Theorem 1 is stated and gives
  M81 and any real atlas of E_T(R) (Route B) their place: a complete real atlas of E_T(R) over D_ell with stage 10 at
  every jet would give (i) on D_ell. Its index line shows that the only open hypothesis is the (ii-a) first target.
- Proposed wording for the guide (`reports/guide.tex`, only when the user asks) and for Theorem 1's entry: "Theorem 1
  needs (AX)(i) only at crossing data in the real set pi(E_T(R)) (and in Z): a field whose data at one crossing have
  s0 != 0 and lie outside it is excluded with no open input; with s0 = 0 the (ii-a) first target is the only open
  input."

## Verdicts

1. **Theorem C (a), (b) and Corollary C** (Sec. 1, proof Sec. 2). **ACCEPTED (proved; a composition of ACCEPTED
   statements, checked step by step against their files)**, as an implication from the (ii-a) first target for the
   case s0 = 0; part (a) and the unconditional half of the corollary use no (AX) input. Footing: c288533e, 6394de0d,
   dd5bb762 (with ae63ff29); (b) uses dc3f3ff7 and cefabb8d as hypotheses. Grade of the footing: that of Theorem 1.
2. **Remark C1** (the exceptional set also lies in Z(R)). **ACCEPTED (exact, computer-assisted, through fc3ae9bc and
   f785685f)**.
3. **Remark C2** (s0 = 0 off pi(E_A(R)) without the first target). **Accepted in outline**: the argument is right;
   it rests on the identification q = 2 nr2, which is checked by engine comparisons only (388e24d8). Missing for
   ACCEPTED: q = 2 nr2 derived by hand from the two definitions (M40 Sec. 0, M27 Sec. 1).
4. **Sec. 3**: pi(E_T(R)) semialgebraic and Q-definable: ACCEPTED (proved, Tarski-Seidenberg on an explicit
   constructible set). Dimension >= 1 with >= 1127 points on h = 1: exact on the Q-model (b86eef18 with the implicit
   function theorem; distinct (g, s) read here). Dimension <= 1: CLAIM. Dimension <= 2 for pi(E_T(R)) itself: open
   (the lifted rigid point above). Closedness: open, not needed.
5. **STRATEGY Route A, overstatements.** "pi(E_T(R)) is the projection of an explicit system": right in the sense of
   Sec. 3; "a proper closed set with explicit equations" (pi(H) from one mod-p rigid point) is overstated: the
   equations of pi(H) are not computed, and a mod-p point needs a Hensel lift at a regular point of its fibre (and
   13abce5a, in outline) to bound the dimension over C. "Nothing new has to be proved for the statement": right.

## Graph changes

- New fact 30948700 "Theorem 1, container form: (AX)(i) replaced by pi(E_T(R))" (implication, group Theorem 1;
  assumes f55883cb, dc3f3ff7, cefabb8d; evidence proved | ACCEPTED, verdict 1; depends_on c288533e, 6394de0d,
  dd5bb762). Layout: after 6394de0d in group Theorem 1.
- c288533e "Theorem 1": a note pointing to the container form.
- `swarm/sw facts check`: 187 facts, 0 errors, 1 known warning (0e3b3ff8 assumes the refuted accd84a5).

## Open ends

- The Hensel-lifted rigid point (Sec. 3): minutes with M40's slice test at one rational point mod a large prime,
  plus the Jacobian of EC9 at that jet; gives dim pi(E_T) <= 2 exactly, with 13abce5a.
- q = 2 nr2 by hand: would raise C2 to ACCEPTED and give the unconditional restricted form of Theorem 1.
- E_A: never computed; its real points in D_ell,0 are the s0 = 0 analogue of M81's work.

## Second reading (2026-11-24 17:53, a second referee; Claude Opus 5.5)

Asked for by the user after round 10's record review (`rounds/R10/RESULTS_REVIEW.md`, "The doubts, decided" and Open
ends 1-3). I wrote neither the statement nor the proof above. Read: Sec. 1-4 and verdicts 1-5 of this file;
`swarm/M24/theorem.md` Sec. 5 (hypotheses, Steps 0-4); `swarm/M27/theorem.md` Sec. 0-3 ((1.1), Lemma F, (AX), Theorem
A with its proof l. 170-181, Remark 3); `swarm/M40/theorem.md` Sec. 0-2, `swarm/M40/PRIOR_ART.md` (check 3),
`swarm/M40/REVIEW.md` v2, v4; `swarm/M70/REVIEW.md` v3-4; `swarm/M65/scope.md` Sec. 1-2; `swarm/M71/REVIEW.md` v9,
v11, v12, v14, v15; `swarm/M64/REVIEW.md` v8, Errors 6, `review/ref_u2jet_sym.py`, `review/referee_log.txt`;
`swarm/X40/REVIEW.md` v1, v13, `closure_audit.md`, `closure_review.md`; `swarm/M25/theorem.md` Sec. 2 (Prop. 2);
`swarm/M31/qexp.py` (docstring); `swarm/M81/REVIEW.md` v1; the entries 30948700, c288533e, 6394de0d, dd5bb762,
ae63ff29, dc3f3ff7, cefabb8d, f55883cb, fc3ae9bc, f785685f, 388e24d8, c6e4bc52, 892a2711, 0daabb1d, e3024e53,
d3987f71, e6dbe69f, 13aaadad, b439afee, 9ce2c912. Rerun: `swarm/M64/review/ref_u2jet_sym.py` with s0 = 0 and with s0
symbolic (`swarm/sw run M70`, under a second each), outputs identical to `ref_u2jet_sym_s0_0.txt` and
`ref_u2jet_sym_s0_sym.txt`. Nothing else was computed.

### SR1. Theorem C and Corollary C: ACCEPTED

Each step of Sec. 2 against its source.
1. **The jets of the solution** (M24 l. 291-305). Step 0: W != 0 on Gamma (Lemma N (a)), u = grad F x grad G / W
   analytic and anti-invariant on N0 (Lemma N (b)). Step 1: x0 is on l, B(x0) and u(x0) are perpendicular to l, the
   odd potential has chi(x0) = 0, "at every p in I its L-jet in normal form is a real invariant stage-L jet", W = 2 k g
   != 0. As cited; so are M27 Theorem A's proof and M65 Prop. S (b), which apply (AX) to this 10-jet.
2. **The normal forms.** M40 Sec. 0: Hess chi(0) = [[-P, -T, 1], [-T, P, 0], [1, 0, 0]], grad u(0) = [[u11, u12, 1],
   [u21, -u11, 0], [-1, 0, 0]] with (grad u)_ij = d_j u_i (the entry d_x u_z = -1 is forced by d_x (u.B) = 0 at
   chi_xz = 1). M27 Sec. 1: Hess chi = [[0, h, k], [h, 0, 0], [k, 0, 0]], Du = [[0, r, ah + k], [t, 0, 0],
   [-ah - k, 0, 0]], the same convention. At a = 0, k = 1, P = u11 = 0, T = -h: u12 = r = h - g/2, u21 = t =
   2s - h + g/2, s2 = (r + t)/2 = s, W = -4 (T + u12) = 2g = 2kg; the Frenet frame is (e_z, e_x, e_y) in both (M27:
   e_perp = e_par x e_x = e_y); sigma is the half-turn about e_x acting by chi -> -chi o sigma, u -> -sigma_* u in
   both. So the (h, g, s) of E_T, of D_ell and of the crossing data are the same numbers. The two reachable normal
   forms differ by b -> -b, (h, g, s) -> -(h, g, s) (M24 Sec. 4 Remark 5, M65 Remark 3); the argument holds for each.
3. **Re-centring.** A condition of guide Definition 4.1 of degree d sees only Taylor coefficients that the stage-10
   jet contains, so J is in N_10 and its truncation y in N_9, invariant over (h0, g0, s0) and real. M40 Theorem 2
   (M40 REVIEW v2, ACCEPTED; "J not necessarily invariant"; no hypothesis on h, M70 v4) gives v(y) in Pi(y). Pi(y) is
   defined by the Zariski tangent space of N_9, not by an engine; v(y) and the Jacobian are real, so v(y) lies in the
   real Pi(y). Right.
4. **(a).** s0 g0 != 0 puts y in E_T(R) as dd5bb762 defines E_T. D_ell: Hess_perp psi = c diag(-v/2, -g/2), c != 0
   (6394de0d; M65 (F1); rotations, reflections, dilations and scalings keep definiteness, M65 Prop. S (b)); definite,
   so g v > 0. Right.
5. **(b).** s0 = 0 gives g0 (g0 - 4h0) > 0 as in 4. "The jets of the line functions at x0 satisfy the conditions of
   every nominal stage" uses only necessity: T = D = 0 hold identically on the solution (M25 Lemma 1), so every
   Taylor coefficient of T, D and every generator built from them vanishes, and qexp's rows by Fact E's necessity
   (M71 v14). Prop. 2's "iff" and its part (ii) (in outline, e3024e53) are not needed; the pointer "M25 Lemma 1, Prop.
   2", as in c288533e's note, means this direction. With nr2 = 0, dc3f3ff7 (all complex (h0, g0), g0 != 0, stage 10,
   k0 = 1 after a dilation, under which the conditions are weighted homogeneous) gives ni2 = 0, so n2 = 0 and U(x0) =
   m''(x0) = 2 n2 = 0 (M27 (1.1), Remark 3); cefabb8d gives s1 = n3 = 0, i.e. s'(x0) = U'(x0) = 0. Lemma F (a(x0) =
   0, k(x0) g(x0) != 0, (L13) on I) gives s = U = 0 near x0; S_u = O(rho^2) on I (M22 Prop. 2, read in full in M71
   v12), M22 Cor. 3 makes u Killing, and Lemma K contradicts the definite Hessian (M24 Step 4). This is the s0 = 0
   branch of Theorem A's proof with the first target taken out. The solution's L-jet has s0 = 0 and nr2 != 0 for
   every L, so the first target fails at (h0, g0) at every stage. Right.
6. **Corollary.** With the first target at real (h0, g0) in D_ell,0, at any finite stage, (b) is impossible, so s0 !=
   0 and (a) applies; the argument is local at one crossing. Right.
7. **The graph entry.** 30948700's statement is Theorem C and Corollary C; its `assumes` (f55883cb, dc3f3ff7,
   cefabb8d) and `depends_on` (c288533e, 6394de0d, dd5bb762) are the inputs used, each ACCEPTED (M71 v12; M65 v1 with
   M71 v12; M70 v4 with M40 v2). Remarks C1 and C3 are right as stated (C1: fc3ae9bc applied to the solution's line
   data at x0, which satisfy the conditions of nominal stage 10).

No error. Three precisions, none changes the grade: Step 4's pointer to Prop. 2 is its necessity direction (item 5);
Step 4's "u is Killing (M22 Cor. 3)" passes through M22 Prop. 2, as in Theorem A; and (b) reads h0, g0, s0 off the
line functions at x0, which equal the normal-form numbers by M25 Lemma 3 with (E0) and the single strain component on
l (0daabb1d; M71 v11, v12 (i)), so the "no dictionary" of Sec. 2 means none beyond this accepted one of the 2-jet.

**Verdict. Theorem C (a), (b) and Corollary C: ACCEPTED (proved; a composition of ACCEPTED statements, each pointer
read against its file), as an implication from the (ii-a) first target for the case s0 = 0; (a) and the
unconditional half of the corollary use no (AX) input.** This grade is independent: I wrote neither the statement nor
the proof. Graph: 30948700's entry, grade none -> ACCEPTED.

### SR2. Remark C2 and the identification q = 2 nr2

- C2 needs q = 2 nr2 only at s0 = 0, for the jet of one field. That case has a graded verdict: M64 REVIEW verdict 8
  ("ACCEPTED (exact)", relative to the frame map of M64 verdict 2) takes the 2-jet dictionary [x^2]u_y = -ni2, q =
  2 nr2 (M40 frame) at s0 = 0 as input and checks it: "exact with h0, g0 symbolic (`review/ref_u2jet_sym.py`, qexp's
  fields, u = N/W) and at rational points in e50". Verdict 3 above and the record review (Open ends 2) cite only the
  engine comparisons of 388e24d8.
- For a field: qexp's fields are M25's harmonic expansion with the witness u = N/W (Lemma 1; M71 v11, v14); qexp's m
  is M27's (qexp docstring: c_1 = (1 - i a)/m, m(X) = 1 + p X + (nr2 + i ni2) X^2 + ..., k(0) = 1, a(0) = 0); the
  c-jets qexp solves for satisfy its pivot rows on every solution (Fact E's necessity). So the dictionary, an
  identity in qexp's free unknowns and (h0, g0) with only g0 inverted, holds at the field's line data at x0.
- **Verdict. Remark C2: ACCEPTED (exact, computer-assisted, relative to qexp), through the dictionary at s0 = 0 (M64
  verdict 8).** The argument is as verdict 3 says. With (a): Theorem 1 holds, with no open finite input, for every
  field whose data at one crossing lie outside pi(E_T(R)) cup (pi(E_A(R)) x {0}). E_A was never computed (R11 IDEAS
  I70). This form is not in 30948700's statement (Open ends).
- The dictionary for all s0, which 13aaadad, b439afee and 9ce2c912 need (E_T jets have s != 0) and this theorem does
  not: M64's referee also ran `ref_u2jet_sym.py` with s0 symbolic (`review/referee_log.txt` l. 37-39,
  `ref_u2jet_sym_s0_sym.txt`): [x^2]u_z = nr2 and [x^2]u_y = -ni2 exactly; only [xy]u_x carries a term -2 s0 (Errors
  6). No verdict grades it: it is that referee's own finding. I reran both runs (identical) and read the script (qexp
  at stage 6 with (h0, g0, s0) symbolic, u = N/W to degree 2 through the truncated inverse of W, the frame map
  (x, y, z)_40 = (x, -z, y)_31). I file it at the grade the verdicts give, none, as my brief asks; I do not grade it.
- Graph: new fact e78f3c05 (the dictionary for all complex (h0, g0, s0), g0 != 0, stage >= 6): exact | none (the
  s0-symbolic run; the note says why), exact | ACCEPTED covering s0 = 0 (M64 v8), CLAIM | ACCEPTED (M40 v4, moved
  from 388e24d8). Status proved (README: grade none with the reason in the note), so it caps 13aaadad, b439afee,
  9ce2c912 and c6e4bc52, which now depend on it, at exact: no level changes. Its scope is the two coordinates; that
  the CORE10 point with given (nr2, ni2) is unique stays with its users (M81 REVIEW v1-2). What a hand proof (R11 I71
  (a)) would need: e78f3c05's `missing`.

### SR3. The footing of e6dbe69f (record review, Open ends 3)

- X40 v1 grades "ACCEPTED (proved; relative to M25's line system and M64's syzygy)" and re-derives the result from
  the stage-9 conditions as raw Taylor coefficients of T and D (total degree <= 5, odd transverse degree; 28 + 28
  rows), the identity A'.grad(T/W^2) = B.grad(D/W^2) (d3987f71, ACCEPTED), and the implicit function theorem. It says:
  "The harmonic elimination (M25 Prop. 2 (i): ...) is not even needed for the count." The lane's
  `closure_audit.md` Sec. 2 does use Prop. 2 (i), which is ACCEPTED for all n (M71 v9; e3024e53's covers-entry).
- From M25 the proof uses Lemma 1 (E <=> Delta chi = T = D = 0 on W != 0), Sec. 2.1-2.2 (the harmonic expansion and
  the 25 + 18 coordinates of stage <= 9) and (E0) (for a1), all in 0daabb1d (ACCEPTED, M71 v11). A coefficient of
  degree d of T or D sees only jets of stage <= d + 4 because both are of order 4 in chi (M71 v9, Lemma S): no stage
  statement of Prop. 2 (ii) is needed. Not used: Prop. 2 (ii) and its "iff", the Count (X40 gets one D row per level
  from the syzygy, not from M25's Count), Props. 4-5, `linesys.py`'s machinery. M25's engine enters only as a
  cross-check (the 43 coordinates; rank 37 of the 56 raw rows at the rational sheet, `full_jet_arc.py`).
- **Decision: the footing is ACCEPTED, and e6dbe69f's grade ACCEPTED stands**, whether or not the footing rule applies
  to tools. Graph: e6dbe69f depends on d3987f71 and 0daabb1d; e3024e53 moved from `depends_on` to `checked_by`; a
  note names the footing.
- README (a proposal, not edited): in "Evidence, levels, grades, status", after the footing rule: "The rule applies to
  tools through the part a result uses: where a tool's evidence is split by `covers`, the grade of the part used
  limits the result's grade and the note names that part; tools still cap no level."

### Graph changes of the second reading

- 30948700 "Theorem 1, container form: (AX)(i) replaced by pi(E_T(R))": evidence grade none -> ACCEPTED (SR1); note
  rewritten; the C2 note points to e78f3c05 (SR2).
- New e78f3c05 "Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates)" (lemma, Q2 invariant
  jets; after 892a2711 in `layout.toml`): proved, entries as in SR2.
- 388e24d8 "M40's engine": the M40 v4 entry moved to e78f3c05; note.
- 13aaadad, b439afee (both entries), 9ce2c912, c6e4bc52 (all three entries): `depends_on` e78f3c05; notes point to
  it. Levels and grades unchanged.
- e6dbe69f "Bounded stage-9 continuation at smooth crossing fibres (X40)": footing (SR3).
- `swarm/sw facts check`: 0 errors, 1 known warning (0e3b3ff8).

### Open ends

- The unconditional restricted form (SR2): "no field as in Theorem 1 has, at some crossing, data outside
  pi(E_T(R)) cup (pi(E_A(R)) x {0})" would be a new fact of group Theorem 1 with no open hypothesis; then E_A (I70)
  is the s0 = 0 counterpart of M81's work, and the first target is needed only on pi(E_A(R)).
- e78f3c05 for s0 != 0: one referee reading of `ref_u2jet_sym.py` (60 lines, under a second) would give it a grade;
  R11 I71 (a) is then a hand route, no longer needed for C2. I71's premise ("now engine comparisons only") is out of
  date.
