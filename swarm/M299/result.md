# M299 result: the rigid-ellipse stratum at third order, and singular places for two free functions

Lane M299, 20 December 2026 (11:00–12:24 on Fable, 12:40–15:00 on Opus). Proof and all statements:
[proof.md](proof.md). Working notes: [NOTES.md](NOTES.md). The previous version of this file is
[result_1.md](result_1.md). Its corrections are listed at the end.

## Results

1. **Theorem 1 (wanted item 1).** Evidence: a written proof with exact computational steps, internally checked and
   not refereed.
   - Statement: on the particular branch, let the first-order ellipse have constant shape
     ($K=A+e\cos\phi$, $K\sigma=-e\sin\phi$, $A>1$, $n\ne0$), and let Riccati, $Q_2=0$ and $C_{32}=0$ hold
     identically for some constants (complex ones allowed). Then $u=\phi'$ is constant. $Q_3$ is not needed.
   - Consequence: every P4 solution in the stratum is Killing ($u\equiv0$), the $G\equiv0$ conic `m23`
     ($u\equiv2n$), or an `x31` conic ($H=0$). **No rigid ellipse turns non-uniformly**, neither as a local arc nor
     as a periodic orbit.
   - Files: [proof.md](proof.md) §§1–5; `rows.py`, `pole.py`, `lowest.py` ([lowest.txt](lowest.txt)), `reduce.py`,
     `algebraic.py` ([algebraic.txt](algebraic.txt)), `q2form.py` ([q2form.txt](q2form.txt)).

   The proof has three steps (with $w:=u/2-n$):
   - **T3 (algebraicity).** $C_{32}$ reduced by the $Q_2$ flow is quadratic in $w'$. The resultant
     $\operatorname{Res}_{w'}(g_1,Xg_1)$ has degree 13 in $w$, with a top coefficient that is non-zero for all
     constants. So a non-constant $w$ lies on an algebraic curve, and it has a pole there.
   - **T1 (where the pole is; $Q_2$ alone).** The pole lies only over $e^{i\phi}\in\{0,\infty\}$:
     $w=\pm i/(l-l_0)+\cdots$, $K\sim4e^2/(l-l_0)^2$.
   - **T2 (the obstruction; an exact identity over $\mathbb Q(i)$).**
     $[\lambda^{-5}]C_{32}=\tfrac{e^2}{n}[\lambda^{-1}]Q_2+\tfrac{ie^2(6a_0+7n)}{n}[\lambda^{-2}]Q_2+12iA(A^2-1)$.
     The last term contains no constant and is not zero.

2. **Vacuum slice.** Corollary, with the same evidence. In vacuum, the P4 solutions with an ellipse of constant
   shape are the Killing data and M277's single conic orbit (Theorem C). No periodic vacuum orbit of another kind
   stays on a circle $\cosh d=A$ in M126's picture. For M300: shooting should find no orbit there except that conic.

3. **Two unknown functions: the local step extends.** This is a Painlevé-type list of the singular places of
   third-order solutions. Data: $K\sim\kappa_0\lambda^m$, and $x$ either regular or $x\sim\xi/\lambda$
   (formal/Puiseux expansions, $m$ real). [proof.md](proof.md) §6 has the full table. All of it was internally
   checked, and nothing was refereed.
   - **Proposition G** (exact identity (6.1); cross-checked as V4). At a double pole of $K$ with $x$ regular,
     $C_{32}$ leaves $-12y(1+y^2)$. So $y=0$: $K=-4/(l-l_0)^2+\cdots$ and $Y$ is regular.
     The branch $y=0$ is consistent through relative order 5 (new, §6.1, [genpole_y0c.txt](genpole_y0c.txt)):
     - $\mathrm{pp}$, $\kappa_3$ and $x_4$ are determined; $Q_3$ is dependent.
     - $x_0,\kappa_1,\kappa_2,x_3$ remain free; the $c$-constants have not entered yet.
   - **Proposition G′** (exact; **now cross-checked**, V5 [check_alpha_modp.txt](check_alpha_modp.txt)). At a simple
     pole of $x$ with $K$ regular, $y(1+y^2)=0$. In M126's hierarchy, $[l^{-5}]w_{11}=-72y(1+y^2)$.
   - **Proposition M** (new, exact for every real $m<1$; [genpole_mixed_m.txt](genpole_mixed_m.txt), checked
     against the integer runs [genpole_mixed.txt](genpole_mixed.txt), and as V6 in a second engine and in M126).
     - Case: $x\sim\xi/\lambda$ with $\xi(1+\xi)\ne0$ and $K\sim\kappa_0\lambda^m$, $m<1$.
     - Leading coefficients: $Q_2$ gives $\xi^2+(23-11m)\xi+4(m-2)(m-5)$, and $C_{32}$ gives a quartic in $\xi$.
     - Their resultant is $144(m-5)^2(m-2)^3(4m-9)(13m-31)^2$, which has no root $m<1$. **Such places do not
       exist.** This covers poles of $K$, $K$ regular, and zeros of order $<1$.
     - At $m=-2$ this confirms the hand balance $\xi^2+45\xi+112$ that result_1.md left unchecked.
   - **Zeros of $K$** (exact; [genpole_zero_m.txt](genpole_zero_m.txt), [m1_third.txt](m1_third.txt)).
     - Order $m>1$: impossible by $Q_2$ alone, since $[\lambda^{-4m}]Q_2=n^4/(6\kappa_0^4)$.
     - $0<m<1$ with $x=o(1/\lambda)$: impossible by $Q_2$.
     - $m=1$: everything is excluded except two chiral families F1 and F2. On them one of $p\pm iY$ is regular, and
       the lowest orders are dependent ([genpole_m1_F1.txt](genpole_m1_F1.txt),
       [genpole_m1_F2.txt](genpole_m1_F2.txt)). These are candidates for genuine places.
   - **$x$ regular at a pole of $K$.**
     - $-1<m<0$ is excluded, and so is $m<-2$ with $Y\not\sim\lambda^{m/2}$ (exact,
       [genpole_xreg_m.txt](genpole_xreg_m.txt)).
     - $m=-1$ is excluded: after $Q_2$ is solved, $[\lambda^{-4}]C_{32}=\pm\tfrac32i\kappa_0$ (exact,
       [genpole_B1.txt](genpole_B1.txt), [genpole_B1m.txt](genpole_B1m.txt)).
     - $m=-3,-4,-5,-6$ are excluded: $[\lambda^{3m/2-2}]C_{32}=-\tfrac34m(3m-2)y^3$, with $y\ne0$.
       - Evidence: CLAIM, exact at 12 random rational points ([genpole_C3h.txt](genpole_C3h.txt),
         [genpole_C4.txt](genpole_C4.txt), [genpole_C5h.txt](genpole_C5h.txt), [genpole_C6.txt](genpole_C6.txt)).
       - Written as $\tfrac{3m(3m-2)}{16}y\kappa_0$, the same formula gives G's $-12y(1+y^2)$ at $m=-2$.

   - **Control at X151's `arc`** (CLAIM, random points; [genpole_D2.txt](genpole_D2.txt),
     [genpole_D2y0.txt](genpole_D2y0.txt)). At its type of place ($m=-2$, residue $-1$), $Q_2$ forces $x_0=0$, and
     then $C_{32}$ leaves $-\tfrac{31}2y^3$ for a double pole $y\lambda^{-2}$ of $Y$. So $Y$ has at most a simple pole
     there. The remaining branch contains the arc ($Y$ regular): the method does not exclude a known solution.

   **Open places** (named):
   - $x$ with residue $-1$ at a pole of $K$, apart from the case just excluded. X151's `arc` has such a place at
     $m=-2$.
   - $x$ with residue $-1$ at a zero of order $\le\tfrac12$.
   - $x$ regular with $-2<m<-1$, and the other $m<-2$ (the formula predicts that they are excluded).
   - The families F1 and F2; the branch $y=0$ of G beyond order 5; poles of $x$ of order $>1$.

4. **Checks** (all internally checked; nobody else has run them).
   - V1 ([check_rows.txt](check_rows.txt)): the stratum polynomials equal the raw X162 rows through `p4lib`.
   - V2 ([check_pole_modp.txt](check_pole_modp.txt)): (4.1) on the **raw** rows, with an independent Laurent engine
     mod 1000033.
   - V3 ([m126_pole.txt](m126_pole.txt)): the same obstruction in M126's vacuum hierarchy (equations independent of
     X162): $[l^{-5}]w_{11}=96iA(A^2-1)$.
   - V4 ([check_genpole_modp.txt](check_genpole_modp.txt)): Proposition G on the raw rows and in M126.
   - V5 ([check_alpha_modp.txt](check_alpha_modp.txt)): Proposition G′ on the raw rows and in M126.
   - V6 ([check_mixed_modp.txt](check_mixed_modp.txt), [check_mixed_modp_200017.txt](check_mixed_modp_200017.txt)):
     Proposition M at $m=0,-2,-4$.
     - On the raw rows, with the independent mod-$p$ engine: the formulas hold.
     - In M126 ($m=0,-2$): C3's leading coefficient vanishes exactly at the tested root of $q_m$, and there $w_{11}$
       is non-zero at $C_{32}$'s order. So the place is excluded in M126's equations too.
   - The other §6.2–6.3 computations (zeros of $K$; $x$ regular at poles of $K$; $m=1$; $y=0$ tower) use X162's raw
     rows with the series class of `genpole_ser.py`. They have **not** been checked in a second engine.
   - A referee should re-derive (1.1), the three leading balances of §3, Lemma 2.2, and the identities (4.1) and
     (6.1).

## What this says about the structure of the problem

- (*) of M277 holds on the first stratum beyond the conics, and it holds locally. A counterexample to (*) needs an
  ellipse that changes shape. (Proved on the stratum only.)
- **Third order is a strong local filter.** Most kinds of singular place are excluded by $Q_2$ and $C_{32}$
  through a coefficient that contains no free constant. Examples: $12iA(A^2-1)$, $-12y(1+y^2)$,
  $\pm\tfrac32i\kappa_0$ and $-\tfrac34m(3m-2)y^3$. The survivors keep one complex strain $p\pm iY$ regular (G′
  with $y=\pm i$, F1, F2), or have $Y$ regular (G with $y=0$, G′ with $y=0$, the `arc`). This is exact for the
  listed cases; the reading is heuristic.
- **The homogeneous leading system hides the obstruction.** It sits two orders below the top weight
  (`reduce.py`), and at poles of $K$ it sits at $\lambda^{3m/2-2}$. A count of leading terms would predict
  families of solutions.
- **Does the method extend to two unknown functions?**
  - The local step does: it is the list in result 3, and at most of the remaining open places one or two further
    orders would decide.
  - The global step does not. "Non-constant, hence algebraic, hence a pole" used the three-dimensional phase space
    of the stratum. For two functions one needs (i) that a non-conic solution has a singular place at finite
    complex $l$ (the conics have none), and (ii) the open places of the table. Neither is done.

## What failed, with its scope

- **Brute-force Gröbner on the general pole: no answer.** msolve 0.11.0 crashed (SIGSEGV at 2.3 GB) twice. This is
  an unfinished computation, not a result; the identity (6.1) answered the question instead.
- `polesub.py`'s control "Q2 only" gave no answer either (SIGSEGV after 286 s in one run, the 300 s limit in
  another).
- `genpole_m1.py F2` (first version) and `genpole_BC.py C4 1 6` (sympy elimination) were stopped by the 900 s cap.
  sympy factoring over $\mathbb Q(i)$ was the bottleneck. They were replaced by limited factoring and by exact
  elimination at random points.
- msolve's master build is not readable from this session's sandbox (`~/opt`). The runs used `/usr/bin/msolve`
  0.11.0, named explicitly.

## Unfinished runs, pending cluster requests

None running. No cluster request was made.

## Ideas not pursued, and what I would do next

1. **Make §6.3 a symbolic identity for all real $m<-2$.** Carry the symbolic-$m$ weights of `genpole_mixed_m.py`
   two orders further. This would turn the CLAIM into a theorem: $x$ regular at a pole of $K$ of order $\ge2$
   forces $m=-2$ and $y=0$.
2. **Close the open places.** Each needs a few orders with `genpole_BC.py`-type elimination:
   - residue $-1$ at poles of $K$, with the `arc` as control;
   - F1 and F2 at $m=1$;
   - $y=0$ of G beyond order 5, where the $c$-constants enter;
   - poles of $x$ of order $>1$.
3. **From places to (*).** One needs a lemma that a periodic non-conic solution has a singular place at finite
   complex $l$, for instance via algebraicity of the solutions for fixed constants. With the completed list this
   becomes a finite problem.
4. **Referee** Theorem 1, Propositions G and M, and the $m=-1$ identity, in an engine of the referee's own.
5. **Graph.** If accepted:
   - a fact "rigid-ellipse stratum complete at third order; $Q_2$ and $C_{32}$ suffice" under
     [`e34df4c1`](../../knowledge/graph/e34df4c1.md);
   - a fact "singular places of third-order solutions" with the table of proof.md §6.2.

## Corrections to result_1.md

- The sentence "six $c$-free equations on the six pole data … every further order is one condition" (y = 0 tower)
  was a count, not a computation. It is wrong: orders 2–5 bring no condition (§6.1).
- The "both singular" balance $\xi^2+45\xi+112$ was unchecked. It is now confirmed by machine, and such places
  are excluded (Proposition M).
- In G′, "Riccati forces the residue $-1$" was wrong. Riccati allows any residue, and residues other than $-1$ are
  excluded by Proposition M at $m=0$.
- G′ was "not cross-checked"; it now is (V5).
