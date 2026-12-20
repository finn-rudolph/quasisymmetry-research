# M294 brief notes

- **Closest earlier work.**
  - X166 §5 (`365e972e`, ACCEPTED): $w_0=0$ forces a circle for smooth fields with $E=o(r^3)$, via X156's two
    moments (`fa7660ff`) and their periodic rigidity (`68049543`).
  - M278 §3.2 (`circle0.py` → `circle0.txt`): over a circle at $w_0=0$ every jet is axisymmetric. Accepted in outline,
    one engine (verdict 11). M278 §6 and its review (verdict 14, open question 2) name the jet form of X166 §5 as
    missing.
  - No lane of R25 has done either task. M292 and M293 cite the same gap as outside their scope.
- **What is new.** Task 1 is new: it moves X166 §5 from fields to truncated jets, under the strict notion, which has
  not been defined at $n=0$. Task 2 is the second engine the M278 referee asked for.
- **First test.** I ran no computation; the 15-minute budget left no room for one. Instead I counted orders in X156
  (2)–(8) against P5:
  - (3) $4TE=V\lambda+\Delta\xi+O_2$ is used through transverse degree 1, and then differentiated once;
  - $V^2\lambda$ needs $\lambda$, hence the covector curl, through degree 2;
  - $\Delta\xi$ at degree 1 needs $\xi=T\log b$ through degree 3, which reads $b$ through degree 3 and $j_2$;
  - the frame identities (2) need the field direction through degree 2, and the divergence of the acceleration
    through degree 1.

  Each of these looks to need at most the embedding through degree 4, $\beta$ through 3 and force balance through
  Cartesian degree 2–3. P5 carries all of this. So the X156 route is plausible at P5, perhaps already at literal
  P5. This is a heuristic count, not a check.
- **Likely failure point.** The translation of X156's field-line Frenet calculus (exact identities modulo $O_j$ in a
  tube) into statements about a polynomial jet. In particular: (3) differentiated by $V,Z$ before restricting to the
  core, and the brackets $[T,V]$, $[W,T]$ modulo $O_2$. If one of these reads the degree-5 embedding or force balance
  at Cartesian degree 4, P5 does not carry it. The other route, freeing the axis in `circle0.py`'s rewrite, is
  mechanical but large: degree-4 terminal rows with free $k,\tau,\sigma$.
- **Recommendation.** Launch.
  - It removes one of the two hypotheses of M278 Theorem 1, which the user adopted with the strict definition. M292 and
    M293 take the others.
  - It does not reach the residue where a counterexample could still live: rational meeting angles on
    $\Gamma_0,\Gamma_1,\Gamma_3$, and (K). The brief says so.
  - It serves the round's aim only indirectly, as part of the jet classification the user asked for.
  - Changes against the problem as given:
    - the lane must define the strict notion at $n=0$, since (R4) and (R5₀) were stated for $n\ne0$;
    - it must report the minimal jet order used;
    - Task 2 must say whether it covers the induction, the constants, or both.
