# M299 result: the rigid-ellipse stratum at third order

Lane M299, 20 December 2026. Proof: [proof.md](proof.md). Working notes: [NOTES.md](NOTES.md).

## Results

1. **Theorem 1 (wanted item 1; written proof with exact computational steps; internally checked, not refereed).**
   On the particular branch, if the first-order ellipse has constant shape
   ($K=A+e\cos\phi$, $K\sigma=-e\sin\phi$, $A>1$, $n\ne0$) and Riccati, $Q_2=0$, $C_{32}=0$ hold identically for
   some constants (complex ones allowed), then $u=\phi'$ is constant. $Q_3$ is not needed.
   So every P4 solution in the stratum is Killing ($u\equiv0$), the $G\equiv0$ conic `m23` ($u\equiv2n$), or an
   `x31` conic ($H=0$). **There is no rigid ellipse that turns non-uniformly**, as a local arc or periodic.
   Files: [proof.md](proof.md) §§1–4; `rows.py`, `pole.py`, `lowest.py` ([lowest.txt](lowest.txt)), `reduce.py`,
   `algebraic.py` ([algebraic.txt](algebraic.txt)), `q2form.py` ([q2form.txt](q2form.txt)).

   The proof has three steps ($w:=u/2-n$, so $G=w^2e^2$).
   - **T3, algebraicity (exact).** After reduction by the $Q_2$ flow, $C_{32}$ becomes a function $g_1$ on the
     phase space $(K,S,w,v=w')$ that is *quadratic* in $v$ (193 terms). $\operatorname{Res}_v(g_1,Xg_1)$ has degree
     13 in $w$ with top coefficient $\pm\hat f_2(120e^2n(A^4-1)S/K^3)^2\ne0$, for all constants. So a solution with
     $w$ not constant lies on an algebraic curve, and $w$ has a pole on it. (With $Q_3$:
     $\deg_w\operatorname{Res}_v(g_1,g_2)=16$.)
   - **T1, where a pole can be ($Q_2$ only; by hand, the three leading balances and the resonance polynomial
     checked in sympy).** Only over $e^{i\phi}\in\{0,\infty\}$, as a Laurent series
     $w=\pm i/(l-l_0)+a_0+a_1(l-l_0)+\cdots$, $K\sim4e^2/(l-l_0)^2$; resonances $-1,1,2$.
   - **T2, the obstruction (exact identity over $\mathbb Q(i)$).** At such a pole
     $$[\lambda^{-5}]C_{32}=\frac{e^2}{n}[\lambda^{-1}]Q_2+\frac{ie^2(6a_0+7n)}{n}[\lambda^{-2}]Q_2+12\,i\,A(A^2-1),$$
     and $[\lambda^{-6}]Q_3=\dots+72A(A^2-1)$. The last term contains no free constant and is not zero.

2. **Vacuum slice (corollary; same evidence).** In vacuum the P4 solutions with an ellipse of constant shape are
   Killing data and M277's single conic orbit (Theorem C, degree 20, axis not closed). No periodic vacuum orbit of
   another kind lies on a circle $\cosh d=A$ of M126's hyperbolic picture. For Q8
   ([`4b1dee36`](../../knowledge/graph/4b1dee36.md)) this removes the stratum; M300's shooting should find no
   orbit there except that conic.

3. **Proposition G (new; general particular-branch data, two free functions; exact identity, cross-checked in two
   other engines mod $p$; internally checked).** The obstruction does not need the stratum. Let $K$ have a double
   pole (the curvature a simple pole) at $\lambda=l-l_0=0$ with $x=-n\sigma$ regular, and let Riccati, $Q_2=0$,
   $C_{32}=0$ hold. Then $Y$ has at most a simple pole, with residue $y$; $K=-4(1+y^2)\lambda^{-2}+\cdots$; and
   $$[\lambda^{-5}]C_{32}=-\frac{1+y^2}{n}[\lambda^{-1}]Q_2+\frac{3\kappa_1+4x_0(1+y^2)}{4n}[\lambda^{-2}]Q_2-12\,y\,(1+y^2),$$
   so $y=0$: **at a simple pole of the curvature of a third-order solution, $K=-4/(l-l_0)^2+\cdots$ and $Y$ is
   regular.** The stratum is the case $y=iA$. Files: [proof.md](proof.md) §6; `genpole.py`, `genpole3.py`
   ([genpole3.txt](genpole3.txt)), `genpole_x1.py`.
   **Proposition G′ (exact in one engine, not cross-checked):** at a simple pole of $x$ with $K$ regular,
   $[\lambda^{-5}]C_{32}=\tfrac{5K_0}{4n}[\lambda^{-3}]Q_2-9\,y(1+y^2)$, so $y\in\{0,\pm i\}$
   (`genpole_alpha.py`, [genpole_alpha.txt](genpole_alpha.txt)).
   Together: at these two kinds of simple pole the residues of the complex strain $(p+iY,\,p-iY)$ are $(-1,-1)$,
   $(-2,0)$ or $(0,-2)$.

4. **Checks.**
   - V1 (`check_rows.py`, [check_rows.txt](check_rows.txt)): my stratum polynomials equal the raw X162 rows through
     `p4lib` at 6 random points mod 1000003. Exact mod $p$.
   - V2 (`check_pole_modp.py`, [check_pole_modp.txt](check_pole_modp.txt)): the two obstruction coefficients on the
     **raw** rows with an independently written Laurent engine mod 1000033 (4 random points): $Q_2=O(1)$,
     $[l^{-5}]C_{32}=12iA(A^2-1)$, $[l^{-6}]Q_3=72A(A^2-1)$. Same equations (X162), different code.
   - **V3, second engine from other equations** (`m126_pole.py`, [m126_pole.txt](m126_pole.txt)): M126's vacuum
     hierarchy `level4.py` (C3 and the level-4 residuals; independent of X162, X31, X87). On the stratum's Laurent
     series with $I_2=0$: after C3 is solved for one constant and for $a_2$, C3 vanishes through $l^{-3}$ and
     **$[l^{-5}]w_{11}=96\,i\,A(A^2-1)$** at three random points mod 1000033; the level-4 constants enter $w_{11}$
     only from $l^{-2}$. The same universal term, $8\times$ the one in $C_{32}$. Vacuum only.
   - V4 (`check_genpole_modp.py`, [check_genpole_modp.txt](check_genpole_modp.txt)): Proposition G at 4 random
     points mod 1000033, (A) on X162's raw rows with the independent Laurent engine, (B) in M126's vacuum hierarchy:
     $[l^{-5}]w_{11}=-96\,y(1+y^2)$.
   - Gröbner view (`polesub.py`, [polesub.txt](polesub.txt)): for the stratum, the Laurent coefficients with
     $a_0..a_8$ and all constants unknown generate the unit ideal mod 65521 (msolve 0.11.0, `-l 44`) for every
     subsystem containing $Q_2$ and the $c$-free coefficients of $C_{32}$ or of $Q_3$; also in vacuum. One prime,
     CLAIM-level; superseded by the exact identity.

   Nobody else has checked any of this. A referee should re-derive (1.1) of proof.md, the three leading balances of
   §3, Lemma 2.2 and the boxed identities (4.1), (6.1).

## What this says about the structure of the problem

- (*) of M277 holds on the first stratum beyond the conics, and locally. A counterexample to (*) needs an ellipse
  that changes shape, or constant curvature. (Proved on the stratum; nothing is said beyond it.)
- **The reason is local at a singular place.** On the stratum the strain has size $|w|e$ and the ellipse turns at
  rate $2(w+n)$; a non-constant $w$ must blow up somewhere on its algebraic curve; $Q_2$ allows that only as a
  simple pole of the curvature; and there the third-order rows carry a term without any free constant. At a pole
  the jets are confined to a small family and the thirteen constants drop out of the leading orders. (The statement
  is proved; this reading is heuristic.)
- **Third order quantises the residues of the strain** (Propositions G, G′; exact). This is a statement about all
  particular-branch solutions, with two free functions. It is the first constraint on non-conic solutions that is
  not tied to a stratum or to a neighbourhood of a known family.
- **The homogeneous leading system hides the obstruction.** Under $w\mapsto\lambda w$, $w'\mapsto\lambda^2w'$ the top
  parts of $C_{32}$ and $Q_3$ are differential consequences of the top part of $Q_2$ (`reduce.py`). The obstruction
  sits two orders below. A count of leading terms would have predicted a family of solutions. (Exact.)
- **Does the method extend to two unknown functions?** (the brief's question)
  - The local step extends unchanged: Proposition G is that step without the stratum.
  - The global step does not extend as it stands. On the stratum "non-constant $\Rightarrow$ algebraic $\Rightarrow$
    has a pole of this kind" used the three-dimensional phase space and T1. For two functions one needs (i) that a
    periodic solution is algebraic, or at least has singularities in the complex $l$-plane (the conics have none at
    finite $l$), and (ii) the list of all kinds of places. Neither is known.
  - So the method gives a test, not yet a proof of (*): it is a Painlevé-type analysis of the third-order system.
    X151's `arc` (algebraic, $Y$ constant) is the natural control: its poles must be on the list.

## What failed, with its scope

- **Brute-force Gröbner on the general pole: no answer.** `genpole.py 4 gb 65521 y` and `... 5 ...` (is $y=0$ forced?
  12 to 15 $c$-free coefficients, 15 to 19 unknowns, positive dimension) ended with msolve 0.11.0 crashing
  (SIGSEGV at 2.3 GB) both times. This is an unfinished computation, not a result; the question was then settled by
  the order-by-order identity (6.1).
- `polesub.py`'s control "Q2 only" (expected: not the unit ideal) gave no answer either (SIGSEGV after 286 s in
  one run, the 300 s limit in another).
- Routes dropped, not statements: the direct elimination on the phase space with all constants symbolic (only the
  top coefficients of the resultants were needed); the weighting $(1,2)$ for $\operatorname{Res}_v(g_1,Xg_1)$ (the
  top parts share $v^2$; the weighting $(1,\tfrac32)$ works).
- msolve's master build is not readable from this session's sandbox (`~/opt`); the runs used `/usr/bin/msolve`
  0.11.0, named explicitly.

## Unfinished runs, pending cluster requests

None running. No cluster request was made.

## Ideas not pursued, and what I would do next

1. **A Painlevé classification of third order on the particular branch (one lane, workstation, one to two days).**
   For general data $(K,x)$ list every kind of place: exponents $K\sim\lambda^m$, $x\sim\xi/\lambda$ or regular;
   the leading balance of $Q_2$; resonances; the first compatibility conditions of $Q_2,C_{32},Q_3$ as in
   `genpole.py`. Done here: $m=-2$ with $x$ regular (G) and $m=0$ with $x\sim-1/\lambda$ (G′). Open: both singular
   (a first look by hand gives a possible balance with $Y\sim\lambda^{-4}$ and residue of $x$ a root of
   $\xi^2+45\xi+112$; not checked by machine); zeros of $K$; non-integer exponents. On the surviving branch $y=0$
   of G the tower is set up through relative order 5 (`genpole_y0.py`, [genpole_y0.txt](genpole_y0.txt)): six
   $c$-free equations on the six pole data $(x_0,\kappa_1,\kappa_2,x_3,\kappa_3,x_4)$ for given
   $(n,I_2,b_{20},b_{11},b_{02},\mathrm{pp})$, so the pole data are isolated for given constants and every further
   order is one condition on the constants. Expected outcome: a short list of admissible places with rigid data.
   Controls: `arc` (must appear), `helical` (type G′ with $y=0$), conics (no finite poles).
2. **From places to (*).** If every periodic non-conic solution is algebraic (the P4 variety being a union of
   isolated orbits for fixed constants, as `x31` and `arc` are), the list of places plus residue and degree counts
   on the curve is a finite problem. The algebraicity of periodic solutions with two free functions is the missing
   lemma; it needs the involutive form of the three rows.
3. **Referee Theorem 1 and Proposition G** (two to three hours): proof.md §§2–4, 6 with an own engine for (4.1),
   (6.1); cross-check G′.
4. **Graph.** If accepted: a fact "rigid-ellipse stratum complete at third order; $Q_2$ and $C_{32}$ suffice" under
   [`e34df4c1`](../../knowledge/graph/e34df4c1.md), and a fact for Proposition G. In M277's table the row
   "particular, moving, not a conic" gets the sub-row "ellipse of constant shape: complete".
5. **Pairs.** With a transported pair the rows change (plateau exporter). The same pole test applies with the pair
   amplitudes as further constants. Not done.
