# M311 result: force-free uniqueness from $|\mathbf B|$ on one torus and the transform profile

**Most important first.**

1. **Cases 1 and 2 are rigid** (Theorem 1, CLAIM). If $\iota(S)$ is irrational, or rational with $\iota'(S)\ne0$,
   two analytic force-free fields that share $S$, $|\mathbf B|_S$, $\iota(S)$ with its orientation, and the profile
   $\iota(\psi)$ are equal. For smooth fields the difference is flat on $S$.
2. **Case 3 is rigid off explicit exceptional sets** (Theorem 2, CLAIM). The exceptions are conditions on $\mathbf B$
   alone. One is an indicial resonance (E$_k$): $k(k+1)\iota_j=(j-1)\Lambda_{j-1}\bar q$, the analogue of
   5b9fce30's $\mathcal I=k(k+1)$, which needs $\bar q$ constant (so a symmetric torus, in practice). The other,
   (E$_j$), is a codimension-one condition that needs $\bar q$ nonconstant.
3. **The resonant exceptions are real, at least formally.** In a force-free cylinder at $\rho=12$ and $\rho=20$, the
   (E$_3$) and (E$_4$) linear modes extend order by order to a helically symmetric $\tilde{\mathbf B}\ne\mathbf B$
   that satisfies every hypothesis. This is exact through $\varepsilon^{10}$ for $k=3$ and $\varepsilon^4$ for $k=4$;
   all orders are heuristic. The coefficients grow geometrically, not factorially, which suggests convergence
   (numerical, weak); a proof of convergence is open. At $\rho=6$ ($k=j=2$) the linear mode exists but is obstructed
   at $\varepsilon^2$, as predicted.
4. **The brief's slab mode is not a counterexample.** It moves $S$: exactly, $\xi_x(0)\ne0$. In the language of
   Theorem 2 the slab has $\rho=2$, whose only "tilt exponent" is the excluded $j_0=0$.
5. **MHS, irrational $S$, given $p(\psi)$: rigid** (Theorem 3, CLAIM). The rational MHS cases are not done.

All proofs are in [proof.md](proof.md); the lane log is [NOTES.md](NOTES.md).

## Results and evidence

| # | Statement | Level | Where |
|---|---|---|---|
| T1 | Cases 1, 2: analytic ⇒ $\mathbf B=\tilde{\mathbf B}$; smooth ⇒ $\mathbf B-\tilde{\mathbf B}$ flat on $S$ | CLAIM (complete internal proof, not refereed) | proof.md §0, §§1–5, §8 |
| T2 | Case 3: $k\ge j$, $\Lambda_1=\dots=\Lambda_{j-2}=0\ne\Lambda_{j-1}$, and (E$_j$) or (E$_k$); else as T1 | CLAIM | proof.md §6 |
| T3 | MHS with the same $P(\psi)$, irrational $S$: as T1 (no condition on $P'$) | CLAIM | proof.md §9 |
| C4 | Symmetry: orientation-preserving isometries acting trivially on $H_1(S)$ and preserving $\lvert\mathbf B\rvert_S$ preserve $\mathbf B$ (off the exceptions) | CLAIM (from T1/T2) | proof.md §0 |
| S | Slab mode of the brief has $\xi_x(0)=-612615150\,z_7/1460513\ne0$: it moves $S$ | exact | [slab_xi.py](slab_xi.py), [slab_xi.txt](slab_xi.txt) |
| L | Cylinder, linearised with the same $\lambda$ profile: modes with $\xi_r\sim x^{j_0}$ exactly at $\rho=(j_0+1)(j_0+2)$ = 6, 12, 20 (the T2 prediction); none at generic $\lambda_1$; harmonics 1, 2 | exact (series to $x^{10}$) | [cyl_kernel.py](cyl_kernel.py), [cyl_kernel.txt](cyl_kernel.txt), [cyl_kernel_ell2.txt](cyl_kernel_ell2.txt) |
| L' | At $\rho=12$ the only indicial exponent in $1\le n\le6$ is $n=3$, for each harmonic $\ell=1..6$ | exact | [indicial_ell.py](indicial_ell.py), [indicial_ell.txt](indicial_ell.txt) |
| L'' | Sheared cylinder (case 2, $\lambda_0=7/10$), linearised: no mode at all with $b=O(x^n)$, $n=1..4$, for $\lambda_1\in\{-1/3,-48/125,1/7,2\}$, harmonics 1, 2 (T1 predicts no admissible one) | exact (series to $x^{10}$) | [cyl_shear.py](cyl_shear.py), [cyl_shear.txt](cyl_shear.txt) |
| P5 | (E$_3$), (E$_4$) persist formally in a helical family; all checks below | exact to $\varepsilon^{10}$ ($k=3$, harmonics to $\pm10$), $\varepsilon^4$ ($k=4$), Taylor orders $x^0..x^6$ trusted (residual zero through $x^{12}$ resp. $x^{10}$); heuristic for all orders | proof.md §7.1; [helical_order.py](helical_order.py), [helical_order_P10.txt](helical_order_P10.txt), [helical_order_P6.txt](helical_order_P6.txt), [helical_order_P4.txt](helical_order_P4.txt), [helical_order_rho20.txt](helical_order_rho20.txt); first implementation [helical_formal.py](helical_formal.py), [helical_formal.txt](helical_formal.txt) |
| P5g | Coefficient growth to $\varepsilon^{10}$ is geometric: two-step ratios of $\lvert[x^3]\delta\Lambda_p\rvert$ are $1.18,1.78,1.65,1.53\cdot10^{12}$, with no factorial trend | numerical (floats of exact values); heuristic as evidence of convergence | [helical_order_P10.txt](helical_order_P10.txt) |
| I | Cylinder indicial equation $n(n+1)=\lambda_1B_{z0}(1+\kappa^2)/f_2$, independent of the harmonic; equals 12, 20, 6 at the three $\lambda_1$ | CLAIM (leading-order derivation), matches L, L' exactly | proof.md §7.1 |
| P5c | Negative control: at $\rho=6$ the same code finds the $\varepsilon^2$, $\ell=2$ system inconsistent | exact | [helical_order_rho6.txt](helical_order_rho6.txt) |
| O6 | At $\rho=6$ the nonlinear leading-order equation is $-(1-W)^2(W+2)=0$, so $W\equiv1$: the linear mode is obstructed | CLAIM (derivation) | proof.md §6 (iii), §7 |

Checks in P5, at every order $p$: every forced linear system is consistent at every harmonic. The $\ell=0$ radial
constraint vanishes. The profile condition $\tilde\psi(\tilde S_c)=\psi(c)$ is solvable at even $p$ and holds by
parity at odd $p$. The full residual of $\operatorname{curl}\tilde{\mathbf B}=\tilde\lambda\tilde{\mathbf B}$,
$\operatorname{div}\tilde{\mathbf B}=0$ is zero through the trusted orders. Every label change satisfies
$x_p=O(x^{k-1})$, so $S$ is a regular level of $\tilde{\mathbf B}$'s collar with tilt $j_0=k-1$.

Two independent implementations agree where they overlap: helical_formal with hand-derived inversion and profile
formulas, and helical_order with generic Taylor inversion and the full flux functional. Truncation: products and
derivatives are truncated at $x^{N-1}$. Only $x^0..x^6$ are trusted, and the first nonzero residual sits at the
truncation edge ($x^{N-4}$).

## Structure (graded)

- **One scalar per order** (CLAIM, Lemma A). Force-free with $\lambda$ a flux function: the first differing jet is
  $\mathbf C=(\mu/k)\,\mathbf B\times\nabla x/|\nabla x|^2$ with $\mathbf B\cdot\nabla\mu=0$. This is sharper than
  X314 §2 at constant pressure.
- **Shear bounds the tilt** (CLAIM, Lemma B). The tori of $\tilde{\mathbf B}$ tilt relative to those of
  $\mathbf B$ by $O(x^{j_0})$ with $j_0=\max(1,k+1-j)$. Without shear ($j\ge2$) the tilt can feed $\lambda$ at the
  order where $\mu$ lives; that is all of case 3.
- **The profile is a volume identity** (CLAIM, Lemma C). (H6), written with volume formulas for the fluxes, gives
  $\langle J_0C^\alpha\rangle=0$ (linear cases) or a nonlinear mean identity ($j_0=1$). With Lemma A this kills
  $\mu$ unless $\mu$ can vary along $S$, which needs case 3.
- **Exceptions are indicial** (CLAIM + exact). With $\rho=(j-1)\Lambda_{j-1}\bar q/\iota_j$, the linear exception is
  $\rho=k(k+1)$, the indicial equation of a regular singular problem at $S$ ([5b9fce30](../../knowledge/graph/5b9fce30.md) has
  the same structure in MHS). The cylinder realises it exactly.
- **Nonlinear fate of the linear modes** (exact to finite order + heuristic):
  - at $k=j$ the quadratic term hits the resonance (forcing at $x^{k-1}$), so the mode is obstructed;
  - at $k\ge j+1$ the forcing starts at $x^{2k-3}>x^{k-1}$, so it never resonates. The profile fixes the mean of
    $\tilde\Lambda$ order by order, and the $\ell=0$ radial constraint is an identity.
- **Why CK does not settle it** (heuristic). $\tilde\lambda$ is a smooth function of $\tilde x$ but not of the
  helical flux $\tilde\chi_h\sim x^3$. The helical Grad–Shafranov Cauchy problem at $S$ is therefore Fuchsian, not
  Cauchy–Kovalevskaya, and the free resonant coefficient is exactly the Fuchsian free datum.

## What failed, and its scope

- **Smooth uniqueness beyond flatness: not proved** (proof.md §8). It reduces to M289's Carleman problem plus two
  nonlocal terms: $y$ through the magnetic differential equation, and $\Lambda-\tilde\Lambda$ through torus averages.
  I did not try to close it. No counterexample either.
- **Rational MHS (cases 2, 3 with $P'\ne0$): not treated.** Here $\eta(\mathbf B)=P'(0)\psi_1(Y_k-\langle Y_k\rangle)$
  is a nonconstant line function, so the first jet is no longer fixed by one scalar (proof.md §9 end). This is where
  5b9fce30's exception lives.
- **P5 is formal.** Not shown:
  - all orders: the indicial equation is derived for every $\ell$ (row I) and the even-order profile equation is
    triangular (proof.md §7.1). What is missing is a proof that the forced recursion at a harmonic $\ell\ne0$ is
    solvable at every non-resonant order, not only at its leading term;
  - convergence in $x$ at each order: regular-singular, expected;
  - convergence in $\varepsilon$: open, a Fuchsian Cauchy problem. The growth is geometric to $\varepsilon^{10}$
    (row P5g).

  It lives in a periodic cylinder (a flat quotient of $\mathbb R^3$), not in an embedded torus in $\mathbb R^3$. The
  cylinder has $\bar q$ constant by symmetry. For a $\mathbf B$ with no symmetry, (E$_k$) needs $\bar q$ constant on
  the circle of lines (analytic case), infinitely many conditions. So T2 gives uniqueness for generic nonsymmetric
  $\mathbf B$ except on (E$_j$).
- **(E$_j$) with $\bar q$ nonconstant: not tested.** I have no example of a force-free $\mathbf B$ satisfying (E$_j$),
  and no persistence test there: it is nonperturbative in $W$.
- Bugs met on the way, all fixed before any result was recorded: a float from `1/a[0]` in a series inverse (exact
  arithmetic lost; the first run found no mode); and an unsubstituted $\chi_2$ in the $\varepsilon^3$ forcing (a
  false inconsistency at $\varepsilon^3$, $\ell=1$). The final scripts assert exactness and the absence of free
  symbols in the forcing.

## Unfinished runs, cluster requests

None. Every run has finished (exit 0); the outputs are the .txt files above. No cluster requests.

## Ideas not pursued

- **Convergence of the helical family.** Rewrite the helical GS equation in the unknown $\tilde x$ (with
  $\tilde\chi_h=\chi_h(\tilde x)$). It is a second-order equation degenerate on $S$. Test whether it is Fuchsian in
  the Baouendi–Goulaouic / Gérard–Tahara sense, with the indicial exponent $k$ as the free datum. If yes, P5 becomes
  an analytic counterexample at (E$_k$), $k\ge3$.
- **Fully nonsymmetric version.** Look for a $\mathbf B$ near a cylinder with $\bar q$ constant but no continuous
  symmetry (for example a discrete helical symmetry), and test persistence there.
- **(E$_j$) search.** For $j=2$, find force-free data with $\Lambda_1\bar q/\iota_2$ crossing 6 and
  $\langle1/w\rangle=1$, for example near a perturbed cylinder with nonconstant $\bar q$.
- **Rational MHS.** Combine Lemma B with the MHS first jet: the closed form $\eta$ with
  $\eta(\mathbf B)$ a line function, and $d\eta=P'(0)Y_k'\sigma$. Count the free line functions at leading order
  against (B3) and (C1), then go to the next order as in 5b9fce30.
- **Beyond flatness.** M289 flat.md Step 4 plus the nonlocal terms of proof.md §8.
