# M299 result: the rigid-ellipse stratum at third order

Lane M299, 20 December 2026. Proof: [proof.md](proof.md). Working notes: [NOTES.md](NOTES.md).

## Results

1. **Theorem 1 (wanted item 1; written proof with exact computational steps, internally checked, not refereed).**
   On the particular branch, if the first-order ellipse has constant shape
   ($K=A+e\cos\phi$, $K\sigma=-e\sin\phi$, $A>1$, $n\ne0$) and Riccati, $Q_2=0$, $C_{32}=0$ hold identically for
   some constants (complex ones allowed), then $u=\phi'$ is constant. $Q_3$ is not needed.
   So every P4 solution in the stratum is Killing ($u\equiv0$), the $G\equiv0$ conic `m23` ($u\equiv2n$), or an
   `x31` conic ($H=0$). **There is no rigid ellipse that turns non-uniformly**, as a local arc or periodic.
   Files: [proof.md](proof.md); `rows.py`, `pole.py`, `lowest.py` ([lowest.txt](lowest.txt)), `reduce.py`,
   `algebraic.py` ([algebraic.txt](algebraic.txt)), `q2form.py` ([q2form.txt](q2form.txt)).

   The proof has three steps.
   - **T3, algebraicity (exact).** After reduction by the $Q_2$ flow, $C_{32}$ becomes a function $g_1$ on the
     phase space $(K,S,w,v=w')$ that is *quadratic* in $v$ (193 terms). $\operatorname{Res}_v(g_1,Xg_1)$ has degree
     13 in $w$ with top coefficient $\pm\hat f_2(120e^2n(A^4-1)S/K^3)^2\ne0$, for all constants. So a solution with
     $w$ not constant lies on an algebraic curve, and $w$ has a pole on it. (With $Q_3$:
     $\deg_w\operatorname{Res}_v(g_1,g_2)=16$.)
   - **T1, where a pole can be ($Q_2$ only, by hand; the three leading balances and the resonance polynomial
     checked in sympy).** Only over $e^{i\phi}\in\{0,\infty\}$, as a Laurent series
     $w=\pm i/(l-l_0)+a_0+a_1(l-l_0)+\cdots$, $K\sim4e^2/(l-l_0)^2$; resonances $-1,1,2$.
   - **T2, the obstruction (exact identity over $\mathbb Q(i)$).** At such a pole
     $$[\lambda^{-5}]C_{32}=\frac{e^2}{n}[\lambda^{-1}]Q_2+\frac{ie^2(6a_0+7n)}{n}[\lambda^{-2}]Q_2+12\,i\,A(A^2-1),$$
     and $[\lambda^{-6}]Q_3=\dots+72A(A^2-1)$. The last term contains no free constant and is not zero.

2. **Vacuum slice (corollary; same evidence).** In vacuum the P4 solutions with an ellipse of constant shape are
   Killing data and M277's single conic orbit (Theorem C, degree 20, axis not closed). No periodic vacuum orbit of
   another kind lies on a circle $\cosh d=A$ of M126's hyperbolic picture. This bears on Q8
   ([`4b1dee36`](../../knowledge/graph/4b1dee36.md)) only by removing this stratum; M300's shooting should find no
   orbit there except that conic.

3. **Checks.**
   - V1 (`check_rows.py`, [check_rows.txt](check_rows.txt)): my stratum polynomials equal the raw X162 rows through
     `p4lib` at 6 random points mod 1000003. Exact mod $p$.
   - V2 (`check_pole_modp.py`, [check_pole_modp.txt](check_pole_modp.txt)): the two boxed coefficients on the **raw**
     rows with an independently written Laurent engine mod 1000033 (4 random points): $Q_2=O(1)$,
     $[l^{-5}]C_{32}=12iA(A^2-1)$, $[l^{-6}]Q_3=72A(A^2-1)$. Exact mod $p$. Same equations (X162), different code.
   - **V3, second engine from other equations** (`m126_pole.py`, [m126_pole.txt](m126_pole.txt)): M126's vacuum
     hierarchy `level4.py` (level-3 condition C3, level-4 residuals; independent of X162, X31, X87). On the same
     Laurent series with $I_2=0$: after C3 is solved for one constant and for $a_2$, C3 vanishes through $l^{-3}$
     and **$[l^{-5}]w_{11}=96\,i\,A(A^2-1)$** at three random points mod 1000033, while the level-4 constants enter
     $w_{11}$ only from $l^{-2}$. The same universal term, $8\times$ the one in $C_{32}$. Exact mod $p$, vacuum only.
   - Gröbner view (`polesub.py`, [polesub.txt](polesub.txt)): the Laurent coefficients with $a_0..a_8$ and all
     constants unknown generate the unit ideal mod 65521 (msolve 0.11.0, `-l 44`) for every subsystem containing
     $Q_2$ and the $c$-free coefficients of $C_{32}$ or of $Q_3$; also in vacuum. CLAIM-level, one prime; superseded
     by the exact identity.

   Not checked by anyone else. A referee should re-derive (1.1) of proof.md, the three leading balances of §3 and
   the boxed identity.

## What this says about the structure of the problem

- (*) of M277 holds on the first stratum beyond the conics, and it holds locally there. A counterexample to (*) needs
  an ellipse that changes shape, or constant curvature. (Proved on the stratum; nothing is said beyond it.)
- **The reason is local at a singular place, not an elimination.** On the stratum the strain has size $|w|e$ and the
  ellipse turns at rate $2(w+n)$; a non-constant $w$ must blow up somewhere on its algebraic curve; $Q_2$ allows that
  only as a simple pole of the curvature $k\sim2e/(l-l_0)$; and there the third-order rows carry a term without any
  free constant. At a pole the jets are confined to a two-parameter family $(a_0,a_1)$ and the thirteen constants
  drop out of the leading orders. This is why a problem that looked like a thirteen-parameter invariant-curve
  elimination has a one-line obstruction. (Heuristic as an explanation; the statement itself is proved.)
- **The homogeneous leading system hides it.** Under $w\mapsto\lambda w$, $w'\mapsto\lambda^2w'$ the top parts of
  $C_{32}$ and $Q_3$ are differential consequences of the top part of $Q_2$ (`reduce.py`: they reduce to zero). The
  obstruction sits two orders below. A count of leading terms would have predicted a family of solutions. (Exact.)
- **Does it extend to two unknown functions?** The algebraicity step does not extend as it stands: it used that one
  unknown function leaves a three-dimensional phase space. The pole step does extend as a test, and it suggests a
  statement (heuristic, from the leading balance of the raw $Q_2$, done by hand in NOTES.md §"General pole"): at a
  simple pole of the curvature with $x$ regular, $p\sim-1/\lambda$, $Y\sim y/\lambda$, the leading order of $Q_2$
  forces $K\sim-4(1+y^2)/\lambda^2$, and the stratum's obstruction is $12iA(A^2-1)=3\,y\,\kappa_{-2}$ with $y=iA$.
  So the natural conjecture is that **P4 forces $y=0$ at such a pole: $Y$ is regular where the curvature has a
  simple pole**. X151's `arc` has $Y$ constant, which fits. See "Next" for the experiment; its outcome, if it was
  run before the deadline, is in NOTES.md.

## What failed, with its scope

- Nothing was shown to fail. Two things were tried and dropped as routes, not as statements:
  - The direct elimination on the phase space with all constants symbolic was not attempted: degree 13 and 16
    resultants in $w$ with thirteen parameters. Only their top coefficients were needed.
  - The weighting $(w,v)\mapsto(\lambda w,\lambda^2v)$ gives resultant zero for $(g_1,Xg_1)$ (common factor $v^2$
    in the top parts). The weighting $(1,\tfrac32)$ works (Lemma 2.2).
- `polesub.py`'s case "Q2 only" (expected: not the unit ideal, positive dimension) ended with msolve 0.11.0
  crashing (SIGSEGV after 286 s). It is a control that gave no answer, not a result.
- msolve's master build is not readable from this session's sandbox (`~/opt`); the runs used `/usr/bin/msolve`
  0.11.0 explicitly.

## Unfinished runs, pending cluster requests

None. No cluster request was made.

## Ideas not pursued, and what I would do next

1. **Pole classification of the full particular branch (one lane, workstation, a day).** Take the raw rows and a
   general Laurent ansatz at each type of place: (β) simple pole of $k$ with $x$ regular (the type met here),
   (α) simple pole of $x$ with $K$ regular (the type of `helical`, $x=\sqrt C\tan\sqrt C\,l$), zeros of $K$, and
   the essential ends of the conics. For each type compute the resonances and the first compatibility conditions of
   $Q_2,C_{32},Q_3$ as in `pole.py`. Expected: a short list of admissible places with rigid residues (for (β):
   $y=0$, $K\sim-4/\lambda^2$). Then every algebraic solution is constrained by residue and degree counts on its
   curve. This is the route by which the method could reach (*) itself. The missing piece for a proof is
   algebraicity of periodic solutions off the stratum (two unknown functions), which needs the involutive form of
   the three rows; the P4 variety being a union of isolated orbits per constant set (as `x31` and `arc` are) would
   give it.
2. **Referee Theorem 1** (two hours): proof.md §§2–4 with an own engine for (4.1).
3. **Graph.** If accepted: a new fact "rigid-ellipse stratum complete at third order (two rows suffice)" under
   [`e34df4c1`](../../knowledge/graph/e34df4c1.md); the row "particular, moving, not a conic" of M277's table gets
   the sub-row "ellipse of constant shape: complete".
4. **The pairs.** With a transported pair the rows change (plateau exporter). The same pole test applies with the
   pair amplitudes as further constants; not done.
