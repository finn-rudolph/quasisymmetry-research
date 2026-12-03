# X77 brief notes (brief writer, 3 Dec)

**Closest earlier work.**
- X65: the insufficiency theorem. A curved positive-definite non-Killing tube with h_F < 0 and Ric(B,B) = 0 is built
  by Cauchy-Kovalevskaya on x = 0 ([3ce08a68]). Its open question 4 asks whether a second equation, Ric(B,u) or
  Ric(u,u), can still be solved. Files: `swarm/X65/lane/result.md` l. 145-197, `swarm/X65/review/check_bochner_model.py`.
- X76: the quotient and the bundle form (6)-(7), ACCEPTED. Its open question 1 asks which curvature components control
  the fibre loop. Files: `swarm/X76/lane/result.md` Section 4, `swarm/X76/REVIEW.md`.
- Background:
  - M126 (the failed list, the signature example [1120cdc4]);
  - X60/X63 (the loop over the axis is their level-2 curve of metrics, [bfab2817]);
  - X25/X26 (the linearization at symmetric seeds, the V(B) problem);
  - M4/P2/C6 (no low-order identity gives a sign, [dbf359bd]).

**What is new.** The question "which components" has not been asked before beyond Ric(B,B). The first test
answers it at the level of pairs:
- X65's open question 4 is degenerate as posed.
- The two scalar equations (Raychaudhuri, Gauss) are not enough.
- All the remaining content sits in the four components that differentiate along B (Codazzi, evolution).

The user widened the lane to anything the bundle form gives for (N) or (AX_p).

**First test** (`brief/symbol_test.py`, `brief/symbol_test.txt`; 1 min on cores 4-7; exact, internally checked,
unrefereed). It works on X65's model, which is the vacuum bundle form, at a general point with general loop (A, C)
and at the core with generic 2-jets.
- (1) The principal symbol of Ric on loop variations splits relative to B into four parts. The split is universal,
  so it holds with pressure too:
  - Raychaudhuri Ric(n,n): zero symbol, first order;
  - Codazzi Ric(n, B^perp): xi_n h(xi_perp, .)/2;
  - Gauss, the trace on B^perp: h(xi_perp, xi_perp);
  - evolution, the traceless part on B^perp: -xi_n^2 h/2.
- (2) On the core, Ric(B,u) = Ric(B,B)/F and Ric(u,u) = Ric(B,B)/F^2, because u = B/F there. Both of X65's candidate
  pairs are characteristic at the core for every surface through it. X65's route does not decide them; off the core
  they are a Fuchsian problem.
- (3) The pair {Ric(B,B), R} has Douglis-Nirenberg determinant
  -xi_y((A xi_x + C xi_y)^2 + w0^2 xi_y^2)/(2A^2). It is noncharacteristic on y = 0, so X65's construction should give
  non-Killing h_F < 0 tubes with Ric(B,B) = R = 0. This is a sketch: the construction and X65's matching of the core
  to a Euclidean curve are not written out.
- (4) Every pair with a Codazzi or evolution component is characteristic at the core.

**Likely failure point.**
- The positive direction. The Codazzi and evolution equations, expanded at the axis, are the level hierarchy.
- Vacuum germs on U are of finite type [b3921fdc], so the content is compatibility, and through level 4 there are
  non-Killing real elliptic solutions (P*).
- A global identity in the fibre has to beat the record: no identity of order <= 2 in u gives a sign at symmetric
  seeds [dbf359bd]; maximum principles for |S|^2 and the like were not found (M126).
- Most likely outcome: a component map, mostly negative (curved models for larger subsystems), plus structure.
- Second risk: drifting into axis-jet expansions, which duplicates X75 and M136 on (R5). The brief forbids it.

**Recommendation.** Launch with this brief. The user has agreed to the lane, the question is now sharp, and the
first test removed the cheap part (pairs).
- **Expected value: moderate.** A minimal forcing subsystem, or a proof that none exists short of full flatness,
  would tell the project whether the geometric route has any shortcut past (R5). A positive mechanism would be a major
  result but is unlikely in 4 h.
- **Changes against the problem as given:**
  - X65's open question 4 (Ric(B,u), Ric(u,u)) is replaced by the subsystems that contain Codazzi or evolution
    components, since both candidates reduce to Ric(B,B) on the axis;
  - the pair {Raychaudhuri, Gauss} is recorded as done (to be written out);
  - the scope is widened per the user (pressure analogue, (N) via the loop over the axis, anything for (AX_p));
  - axis jets, the linearization at symmetric seeds, and the arguments of [3ce08a68] are explicitly excluded.

**For the referee.** Item (3) is the brief writer's, internally checked only. A referee should rederive the symbol
split by hand: it is three lines from sigma_ij = (xi_i (h xi)_j + xi_j (h xi)_i - |xi|^2 h_ij)/2 with h(B, .) = 0 and
tr h = 0.
