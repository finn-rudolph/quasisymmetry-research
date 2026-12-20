# M311 · Referee review

Referee: Claude Opus 5.5, 20 Dec 2026, from 14:40 EST, cores 12–13. Lane state reviewed: 78bfc43 (the lane's final
commit). My scripts and logs are in [review/](review/) (not committed). I read BRIEF.md, BRIEF_NOTES.md, result.md,
NOTES.md and proof.md line by line, all lane scripts, X314 trace.md §§1–3 and the X314 review sections the lane
uses, M289's REVIEW ("Bearing of X314 and M311"), X170 indicial.md (5b9fce30) and the graph entries cited.

## In short

- **Theorems 1 and 3 are correct. ACCEPTED.** I read every step and re-derived Lemmas 0, A, B, C and the case
  analysis of §5 and §9 independently. The only gap is a missing sentence in the construction of the
  straight-field-line chart (§1), and it is fixable in one line (below).
  - Force-free fields that both have a collar of nested tori on the same side of $S$ are equal (analytic) or differ
    by a flat field (smooth) in two cases. The cases are $\iota(S)$ irrational, or $\iota(S)$ rational with
    $\iota'(S)\ne0$. The data are $S$, $|\mathbf B|_S$, the oriented transform at $S$ and the profile $\iota(\psi)$.
  - The same holds for MHS fields with the same $p(\psi)$, but only at irrational $\iota(S)$.
- **Theorem 2 (shearless rational) is correct as a set of necessary conditions. ACCEPTED.** Its linear exception
  $\rho:=(j-1)\Lambda_{j-1}\bar q/\iota_j=k(k+1)$ is confirmed independently. My own formulation, with the
  theorem's own definitions of $\bar q,\iota_j,\Lambda_{j-1}$, predicts the modes exactly in three cylinder
  backgrounds (two of them new), and finds none off the predicted values.
- **Proposition 5 (the helical family) is exact to finite order only. Graded so.**
  - It is exact through $\varepsilon^{12}$ ($k=3$) and $\varepsilon^7$ ($k=4$). I reproduced it byte for byte
    (P4, $\rho=6$ control, P8c N19, P12c N21).
  - My independent $\varepsilon^2$ computation agrees: the harmonic-2 system is consistent at $k=3,4$ and
    obstructed at $k=2$, in two backgrounds.
  - All orders is a CLAIM with a proof sketch. Convergence is open; the geometric growth is a heuristic.
  - It lives in a flat periodic cylinder with helical symmetry, not at a torus in $\mathbb R^3$. It is not yet a
    counterexample anywhere.
- **The M289 referee's conclusion holds only in part.** Uniqueness for given data holds in every force-free cell
  (sheared or irrational, any torus) and in the MHS cells at irrational $\iota(S)$. It does not yet hold in the MHS
  cells at rational $\iota(S)$, and those include every resonant QS torus with pressure varying near it. The
  second half, "the only candidate obstruction is integrability at the rationals", does not follow from
  uniqueness (see "What it answers").
- **(E$_k$) is the shearless force-free analogue of 5b9fce30's $\mathcal I=k(k+1)$.** Both are
  Frobenius exponents of the line-averaged normal problem at a rational torus. The drives differ: pressure at
  shear order $j=1$ in 5b9fce30, $\lambda^{(j-1)}$ at shear order $j\ge2$ in (E$_k$). The two live in
  complementary cells, and rational MHS, which M311 left open, is exactly the cell of 5b9fce30.

## Verdicts

| # | Statement (hypotheses, scope) | Grade | Evidence | What is missing |
|---|---|---|---|---|
| T1 | (H1)–(H6) of proof.md §0: two nowhere-zero force-free fields on a neighbourhood of a smooth embedded torus $S$, each with a one-sided collar of regular tori on the same side, $\lambda=\Lambda(x)$, $\tilde\lambda=\tilde\Lambda(\tilde x)$ (automatic if analytic), equal $\lvert\mathbf B\rvert$ on $S$, same oriented asymptotic cycle / closed-orbit class, same $G$ with $\chi=G(\psi)$, $\tilde\chi=G(\tilde\psi)$ (fluxes from $S$). If $\iota(S)$ is irrational, or rational with $\iota'(S)\ne0$: (a) analytic: $\mathbf B=\tilde{\mathbf B}$ on the connected common domain; (b) smooth: $\mathbf B-\tilde{\mathbf B}$ flat on $S$ | **ACCEPTED** | proof.md §§0–5, 8, read line by line, every step re-derived (below). Independent check of (A2), (A4) and (4.1) in two cylinders ([review/indep_profile.py](review/indep_profile.py)). cyl_shear.py rerun | the chart sentence in §1 (Errors, item 1) |
| T2 | Same hypotheses, $\iota(S)=n/m$, $\iota-\iota(S)$ of exact order $j\ge2$. If $\mathbf D=\mathbf B-\tilde{\mathbf B}$ has finite order $k$ on $S$: $k\ge j$, $\Lambda_1=\dots=\Lambda_{j-2}=0\ne\Lambda_{j-1}$, and (E$_j$) ($k=j$) or (E$_k$) ($k\ge j+1$) holds. Off these conditions on $\mathbf B$ alone, T1 (a), (b) hold | **ACCEPTED** (as necessary conditions; no existence claim) | proof.md §6, re-derived. Linear exception confirmed independently ([review/indep_cyl.py](review/indep_cyl.py) → [review/indep_cyl_linear.txt](review/indep_cyl_linear.txt)) | — |
| T3 | MHS, $p=P(\psi)$, $\tilde p=P(\tilde\psi)$ for one smooth $P$, (H2), (H4)–(H6), $\iota(S)$ irrational: (a), (b) as in T1. No condition on $P'$ | **ACCEPTED** | proof.md §9 (first part), re-derived | as T1 |
| C4 | Orientation-preserving isometry $g$, $g(S)=S$, trivial on $H_1(S)$, $\lvert\mathbf B\rvert\circ g=\lvert\mathbf B\rvert$ on $S$, $\mathbf B$ as in T1 or T2 off the exceptions: $g_*\mathbf B=\mathbf B$ near $S$ (analytic), flat difference (smooth) | **ACCEPTED** | $g_*\mathbf B$ satisfies (H1)–(H6) with $\mathbf B$; I checked each, including (H6) (an orientation-preserving isometry preserves fluxes through annuli, and $g$ fixes $a,b$) | — |
| S | The brief's shearless slab mode has $\xi_x(0)=-612615150\,z_7/1460513\ne0$, so it moves $S$ | **ACCEPTED** (exact) | slab_xi.py rerun, identical | — |
| L, L′, L″, I | Cylinder, linearised with the same $\lambda$ profile: modes with $b=O(x^k)$, $b_r\sim x^{k+1}$ exactly at $\rho=k(k+1)$ ($k=2,3,4$), none at generic $\lambda_1$; single exponent $3$ at $\rho=12$ for $\ell=1..6$; no admissible mode with shear; indicial equation $n(n+1)=\lambda_1B_{z0}(1+\kappa^2)/f_2$ | **ACCEPTED** (exact, power series in $x$ to order 10–11) | cyl_kernel.py ($\ell=1,2$), indicial_ell.py, cyl_shear.py, level_check.py rerun, identical. Independently: my indep_cyl.py (own formulation, $\xi$ a separate unknown), $N=12$ and $16$, in the lane's background and at $\iota_0=1/3$, $2/3$ | — |
| O6 | At $\rho=6$ ($k=j=2$) in the cylinder the linear mode does not persist | **ACCEPTED**, and stronger than stated: with $\bar q$ constant, T2 excludes every non-flat pair at $\rho=6$, perturbative or not ((E$_2$) needs $\bar q$ nonconstant, and $k(k+1)=6$ forces $k=2$) | (6.1) re-derived: $-(1-W)^2(W+2)=0$; helical_order_rho6 rerun; my [review/indep_eps2.py](review/indep_eps2.py) finds the harmonic-2 system at $\varepsilon^2$ inconsistent from $x^3$ on, in two backgrounds | — |
| P5 | Periodic force-free cylinder at $\rho=12$ ($k=3$), $\rho=20$ ($k=4$): a helically symmetric formal series $\tilde{\mathbf B}(\varepsilon)$, $\mathbf b_1$ the (E$_k$) mode, satisfying (H1)–(H6) as formal identities | **exact to finite order**: $\varepsilon^{12}$ ($k=3$, harmonics to $\pm12$, $x$-orders through $x^{18}$ at $N=23$), $\varepsilon^7$ ($k=4$). **All orders: CLAIM** (proof sketch, row F). **Convergence: open** | helical_order.py P4, P8c N19, P12c N21 and helical_formal.py rerun, byte-identical. Independently: indep_eps2.py, harmonic 2 at $\varepsilon^2$ consistent through $x^{14}$ at $k=3,4$ (forcing from $x^5$, $x^7$), in the lane's background and at $\iota_0=1/3$ | the level structure for all $\ell,n$ (checked $\ell\le4$, $n\le10$); the $\ell=0$ order bounds at every even order; convergence in $\varepsilon$ (Fuchsian). Even then: a periodic cylinder, not $\mathbb R^3$ |
| P5s | Canonical gauge: $\mathbf b_p=O(x^{p+2})$ ($k=3$), $O(x^{2p+2})$ ($k=4$); coefficients independent of $N$ | **exact** at the computed orders; the general "series in $\varepsilon x^{k-2}$": heuristic | P8c N19 and P12c N21 reruns identical to the lane's files (and the lane's N19/N21, N21/N23 comparisons) | — |
| P5g | Geometric growth (about 90 per order) of the canonical coefficients to $\varepsilon^{12}$ | **numerical / heuristic** | lane's tables, reproduced. The even-$p$ two-step increments of $\log_{10}c_p(0)$ are 3.50, 3.69, 3.77, 3.82, 3.85: their differences shrink (0.19, 0.08, 0.05, 0.03), as for geometric times a power, not as for factorial growth | joint bounds in $p$ and the $x$-offset; 12 orders is short |
| F | Formal solvability at every order for $\ell\ne0$ (level-triangular, compatibility automatic, no forcing at the resonant level) | **CLAIM** (sketch) | proof.md §7.1, level_check.py rerun | as P5 |
| §9 end | Rational MHS, case 2, leading order: one free line function after (B3), (C1) and Newcomb | **CLAIM** (computation, not a theorem; the lane says so) | read; not checked further | the next order |

### What I checked in Theorems 1–3

- **§1, chart and fluxes.** $\omega_c=i_{\mathbf B}\sigma|_{S_c}$ is closed: $\mathcal L_{\mathbf B}(dx\wedge\sigma)=0$ and
  $i_{\mathbf B}d\sigma|_{S_c}=0$. The Hodge step, $JB^\varphi=\psi'$, $\chi'=\iota\psi'$, the volume formulas for
  $\psi_{\mathbf Y},\chi_{\mathbf Y}$ and their independence of the angles are right. The line averages (1.2) are
  right, and so is $\alpha\in\mathbb R/(2\pi/m)$. The chart gap is in Errors, item 1.
- **Lemma 0.** Rational case: X314 trace.md §1, two Cauchy–Schwarz inequalities on homologous orbits. Irrational
  case: the X314 referee's circulation lemma. I re-derived it: with $[i_{\mathbf B}f\,dA]=c[i_{\tilde{\mathbf B}}\tilde f\,dA]$,
  $c>0$, one has $c\int|\mathbf B|^2\tilde f\le\int|\mathbf B|^2f$ and $c^{-1}\int|\mathbf B|^2f\le\int|\mathbf B|^2\tilde f$,
  so both are equalities and $\mathbf B=\tilde{\mathbf B}$. Here $f\,dA=\sigma|_S$.
- **Lemma A.** $JD^x=O(x^{k+1})$ from the divergence. In (A2), dotting with $\tilde{\mathbf B}$ and crossing with
  $\nabla x$ give $\mathbf C=(\mu/k)\mathbf B\times\nabla x/|\nabla x|^2$. In (A3), $\nabla x\cdot\operatorname{curl}\mathbf D=O(x^{k+1})$,
  hence $d(\mathbf C^\flat|_S)=0$, $\mathbf C^\flat|_S=-(\mu/k)\omega$ and $\mathbf B\mu=0$. In (A4),
  $(\mathbf B\times\nabla x)\cdot\nabla\alpha=|\mathbf B|^2/\psi_1$, from $e_\varphi=J\nabla x\times\nabla\theta$ and
  $e_\theta=J\nabla\varphi\times\nabla x$. A by-product: $\mathbf B\cdot\mathbf C=0$ on $S$.
- **Lemma B.** The induction of (B1) and (B2), the stopping index $j_0=\max(1,k+1-j)$ and the three cases of (B3)
  are right. In (B3), the term $\psi_1\iota_j\partial_\theta y_{k+1-j}$ is present iff $k\ge j$. The right side at
  $x^{k+1}$ is $\hat dZ+J_0C^\alpha Z'$ if $j_0=1$ and $\hat d$ otherwise.
- **Lemma C.** In (4.1) the error terms are right: $F(s-\delta)-F(s)=O(c^{j+k+1})$, and in (C1) the bound is
  $O(c^{j-1+2j_0})$ with $j-1+2j_0\ge k+j_0\ge k+2$ (case 1: $O(c^{2k+2})$). The $c^{j+1}$ coefficients of (C2),
  (C3) are right.
- **§5.** Cases 1 and 2, $k\ge2$: $\mu$ is a constant and (C1) kills it. Case 2, $k=1$: $(\psi_1\iota_1-U)Z^{-2}$
  is constant; (C3) fixes the constant; $W^2=1-\mu\bar q/\iota_1$ with $\langle W^{-1}\rangle=1$. The map
  $m\mapsto\langle(1-m\bar q/\iota_1)^{-1/2}\rangle$ is strictly monotone, so $\mu=0$. Right.
- **§6.** Each subcase re-derived: (i) $(UZ^{-(k+1)})'=0$ and (C2); (ii) the three ranges of $r$, the elimination
  $\mu P=$ const and the zero-set argument; (iii) $\kappa\ne0$, (6.1), the three ranges of $r$, and
  $\mu=\Lambda_{j-1}(1-W^{j-1})$. Also the invariance of $\rho$ under $x\mapsto f(x)$: $q\mapsto q/a$,
  $\iota_j\mapsto\iota_j/a^j$, $\Lambda_{j-1}\mapsto\Lambda_{j-1}/a^{j-1}$.
- **§9 (T3).** $\mathbf J$ is tangent to both families. $p-\tilde p=O(x^{k+1})$ follows from (B1) and the flux
  formula. $Q-\tilde Q=O(x^{k+1})$ gives $\mathbf B\cdot\mathbf C=0$. $\tilde J^x=O(x^{k+1})$ gives $d\eta=0$. On a
  dense-line torus $\eta=a\omega$ with $a$ constant, $J_0C^\alpha=-a\psi_1J_0|d\alpha|^2_S$ has one sign, and (C1)
  gives $a=0$. Right.
- **§8 (smooth).** Every step is a finite-order Taylor comparison, and the relabellings are polynomial. So (b) holds
  for smooth fields with smooth $\Lambda,\tilde\Lambda$, and (H3) must be assumed in case 1 when $\iota-\iota(S)$
  is flat. The theorem assumes it.

### Independent checks (mine)

- [review/indep_profile.py](review/indep_profile.py) → [review/indep_profile.txt](review/indep_profile.txt), exact.
  It takes two force-free cylinders with the same $\mathbf B$ on $r=1$ and $\tilde\Lambda=\Lambda-\mu x^{k-1}$, so the
  tori coincide. (4.1) then predicts $\tilde\chi-G(\tilde\psi)=-c^{k+1}\psi_1\mu\bar q/(k(k+1))+O(c^{k+2})$. It
  agrees in all 12 cases ($k=1,2,3$, two $\mu$, one sheared and one shearless background). This checks Lemma A's
  $\mathbf C$, (A4) and the right side of (4.1) in a curved geometry. At $k=1$ it is M289 K2's positive slope of
  $\iota'$ in $\lambda$: $\partial\iota'(S)/\partial\lambda=\bar q/\psi_1>0$ in these units.
- [review/indep_cyl.py](review/indep_cyl.py) → [review/indep_cyl_linear.txt](review/indep_cyl_linear.txt), exact.
  - *Formulation.* My own linearisation: $\operatorname{curl}\mathbf b=\lambda\mathbf b+\lambda'\xi\mathbf B$,
    $\operatorname{div}\mathbf b=0$, $\mathbf B\cdot\nabla\xi+b_r=0$, with $\xi$ a separate series and
    $\mathbf b=O(x)$, $\xi=O(x)$.
  - *Prediction.* $\rho$ is computed from proof.md's definitions ($q=J_0|\mathbf B|^2/\psi_1^2$, $\iota_2$ from
    the background series). In the lane's background it reproduces $\lambda_1=-12/25,-48/125,-16/45$. At
    $\iota_0=1/3$ the predicted values are $-9/50,-18/125,-2/15$, at $\iota_0=2/3$ they are
    $-144/169,-576/845,-320/507$.
  - *Result.* At each of them there is exactly one mode on harmonics 1 and 2, with orders
    $(b_r,b_\theta,b_z,\xi)=(k+1,k,k,k-1)$. There is none at $\rho=12+$ a small offset, and none at a generic
    $\lambda_1$. Stable from $N=12$ to $N=16$.
- [review/indep_eps2.py](review/indep_eps2.py) → [review/indep_eps2.txt](review/indep_eps2.txt) ($N=14$) and
  [review/indep_eps2_N22.txt](review/indep_eps2_N22.txt) ($N=22$).
  - *Equations.* The full second-order expansion at harmonic 2:
    $\operatorname{curl}\mathbf b_2-\lambda\mathbf b_2-\lambda'\xi_2\mathbf B=\lambda'\xi_1\mathbf b_1$ and
    $\mathbf B\cdot\nabla\xi_2+b_{2r}=-\mathbf b_1\cdot\nabla\xi_1$.
  - *Truncation.* $\mathbf b_1$ is used only where the $N$ and $N+4$ runs agree.
  - *Result.* Consistent at $k=3,4$ in both backgrounds, with forcing from $x^{2k-1}$ in this normalisation and
    equations imposed through $x^{14}$. Inconsistent at $k=2$, from the equations through $x^3$ on.
  - *Scope.* This is the decisive step of the lane's mechanism, checked once. The harmonic-0 part and the profile
    at $\varepsilon^2$ I checked by hand only. Both harmonic-0 constraints vanish identically, because
    $b_r\bar\xi=-iF|\xi|^2$ is imaginary for the harmonic-1 mode. One is the radial curl component
    $\lambda'(\xi_1b_{1r})^{(0)}$. The other is the label equation $(\mathbf b_1\cdot\nabla\xi_1)^{(0)}=\tfrac1r(rb_r\bar\xi)'+$c.c.,
    where I used $\operatorname{div}\mathbf b_1=0$. The profile equation is triangular in $\delta\Lambda_2$.

## Errors and overstatements

1. **proof.md l. 71–79 (chart).** "Take any smooth angles $(\theta_0,\varphi_0)$", with $\varphi=\varphi_0$, does not
   give a chart in general. The Jacobian of $(\theta,\varphi)$ is proportional to $\mathbf B\cdot\nabla\varphi_0$,
   which can vanish: for a linear flow and $\varphi_0=\varphi'+2\sin\varphi'$ it does.
   - *Correct statement.* First choose $\varphi_0$ with $\mathbf B\cdot\nabla\varphi_0>0$ on $S$. That is possible
     because $[d\varphi_0]$ is positive on the asymptotic cycle (respectively on the line class): its $b$-component
     is nonzero because $p_a\ne0$, after orienting $\varphi_0$. This is Schwartzman's criterion. Then the
     construction gives a chart on a possibly thinner collar. "$B^\varphi\ne0$ since $B^\varphi=0$ would force
     $\mathbf B=0$" is then a consequence.
   - *Effect.* Nothing changes, since every later step is local at $S$.
2. **result.md "What failed", "Rational MHS (cases 2, 3 with $P'\ne0$)".** It should read "rational MHS with
   nonconstant pressure near $S$, including $P'(S)=0$". T1 assumes force-free and T3 assumes irrational, so a
   rational torus with $P'(0)=0\ne P''(0)$ is covered by neither.
3. **result.md item 3, proof.md §7.1 ("satisfies every hypothesis").**
   - *Formal only.* It holds only as formal series in $\varepsilon$ through the computed orders: the collar (H2)
     of $\tilde{\mathbf B}$ is the level set family of a formal label.
   - *Not in $\mathbb R^3$.* The setting is a flat periodic cylinder. T1–T3 hold there too: their proofs use only
     an oriented Riemannian 3-manifold. But the family says nothing about tori in $\mathbb R^3$ (see "What it
     answers").
4. **result.md row O6 ("CLAIM (derivation)").** This understates it. With $\bar q$ constant, T2 itself excludes
   any non-flat pair at $\rho=6$ in the cylinder, not only a perturbative one.
5. **proof.md §6, (E$_j$) reading, "For $j=2$ the branch is unique".** In smooth regularity $W$ may also equal $1$
   on arcs, since the equation holds trivially there, and switch branches where $\Lambda_1\bar q/\iota_2=6$. The
   condition stated ($\Lambda_1\bar q/\iota_2$ on both sides of 6, plus a mean condition) is still necessary.
6. **result.md P5g.** "Factorial would add about $+0.64$ over $p=4..10$, observed $+0.05$". The $+0.05$ is for
   $d_{2q}$. For $c_p(0)$ the change is $+0.16$, though with shrinking steps (Verdicts, P5g). It is still
   heuristic.

No accepted fact of the graph is contradicted.

## Relation to the graph

M311 is not in the graph yet, and neither are X314 and M289 (no entry cites them). It touches these:

- **X314 open question 1** (uniqueness without closed lines given the profile; X314 REVIEW, "Open questions" 1) is
  **answered**. The answer is yes for force-free fields when $\iota(S)$ is irrational or $\iota'(S)\ne0$, and when
  $\iota(S)$ is rational and shearless off (E$_j$), (E$_k$). It is yes for MHS when $\iota(S)$ is irrational. It is
  open for MHS at rational $\iota(S)$. The X314 referee's one-constant-per-order prediction is Lemma A: on an
  irrational torus $\mathbf C^\flat|_S=-(\mu/k)\omega$, $\omega\propto d\theta-\iota\,d\varphi$.
- **2baabc0b** (open) is refined, not settled. In every force-free cell, and in the MHS cells at irrational
  $\iota(S)$, a sheared torus is now an existence question for given data.
- **5b9fce30** (proved) is consistent and analogous ("What it answers", last item). At $dp=0$ it has no
  exception, and neither does T1 case 2.
- **8115bb9a, adc439ff** (proved). On tori of revolution C4 recovers rotation for force-free fields with
  rotation-invariant strength when the torus is irrational or sheared. It needs no QS assumption and no angular
  interval. At tori of revolution with QA this was known (5b9fce30 at $dp=0$, 8115bb9a for resonance).
- **M289 Theorem V, K2.** They are consistent. For constant $\lambda$ the proof of T1 uses the profile only through
  $\iota(S)$ and $\iota'(S)$. With Theorem V this gives the remark below.

Proposed graph text:

1. **(new, proved, ACCEPTED) "One torus, its strength and the transform profile fix a sheared or irrational
   force-free collar."**
   - *Statement.* Let two nowhere-zero force-free fields $\operatorname{curl}\mathbf B=\lambda\mathbf B$ near a
     smooth embedded torus $S$ (any oriented Riemannian 3-manifold) each have a one-sided collar of regular
     magnetic tori on the same side of $S$, with $\lambda$ a function of the label. Assume equal $|\mathbf B|$ on
     $S$ as functions of the point, the same oriented asymptotic cycle (irrational) or oriented closed-orbit class
     (rational), and the same profile $\chi=G(\psi)$ of poloidal against toroidal flux measured from $S$.
   - *Conclusion.* If $\iota(S)$ is irrational, or rational with $\iota'(S)\ne0$, the fields agree on the
     connected common domain (analytic), or differ by a field flat on $S$ (smooth). In the smooth irrational case
     with $\iota-\iota(S)$ flat, $\lambda$ must be assumed a function of the label.
   - *Corollary.* An orientation-preserving isometry preserving $S$, acting trivially on $H_1(S)$ and preserving
     $|\mathbf B|_S$ preserves the field (analytic), or does so to infinite order (smooth).
   - *Evidence.* swarm/M311/proof.md §§0–5, 8; M311 REVIEW, T1, C4. Uses the X314 trace lemma (§1) and the X314
     referee's circulation lemma.
2. **(new, proved, ACCEPTED) "The same at an irrational MHS torus with the pressure profile."** As 1, with
   $\mathbf J\times\mathbf B=\nabla p$, $p=P(\psi)$, $\tilde p=P(\tilde\psi)$ for one $P$, and $\iota(S)$
   irrational. No condition on $P'$. Evidence: proof.md §9; REVIEW T3.
3. **(new, proved, ACCEPTED) "Shearless rational torus: uniqueness off two indicial conditions."**
   - *Hypotheses.* As 1, with $\iota(S)=n/m$ and $\iota-\iota(S)=\iota_jx^j+\dots$, $j\ge2$.
   - *Conclusion.* A non-flat difference of order $k$ needs $k\ge j$, $\lambda^{(i)}(S)=0$ for $1\le i\le j-2$ and
     $\Lambda_{j-1}\ne0$. It also needs one of:
     - (E$_j$): $k=j$, and a nonconstant $W>0$ on the circle of lines with $\langle1/W\rangle=1$ and
       $j\iota_j(1-W^{j+1})=\Lambda_{j-1}\bar q(1-W^{j-1})$;
     - (E$_k$): $k\ge j+1$, and $k(k+1)\iota_j=(j-1)\Lambda_{j-1}\bar q$ on an arc (the whole circle if analytic).
   - *Definition.* $\bar q(\alpha)=(2\pi m\psi_1)^{-1}\oint|\mathbf B|^2|\nabla x|^{-2}dt$ along the line
     $\alpha$.
   - *Consequences.* (E$_j$) needs $\bar q$ nonconstant, and (E$_k$) needs $\bar q$ constant on the arc.
     Linearised, both read $\rho=k(k+1)$.
   - *Evidence.* proof.md §6; REVIEW T2 (with the independent cylinder checks).
4. **(new, side result, exact to finite order) "Formal helical pairs at (E$_3$), (E$_4$) in a periodic cylinder."**
   - *Statement.* In a periodic force-free cylinder, shearless and resonant, at $\rho=12$ and $\rho=20$, the (E$_k$)
     mode extends to a helically symmetric formal series $\tilde{\mathbf B}(\varepsilon)\ne\mathbf B$. It has the
     same trace, transform and profile, exactly through $\varepsilon^{12}$ ($k=3$) and $\varepsilon^7$ ($k=4$).
   - *Status.* All orders: CLAIM (sketch). Convergence: open; the growth to $\varepsilon^{12}$ is geometric
     (numerical). At $\rho=6$ there is no pair (by 3).
   - *Evidence.* proof.md §7.1; REVIEW P5.

Remark (mine, for the graph merge to attach to 1). **Beltrami collars, smooth.** If both $\lambda$ and
$\tilde\lambda$ are constant, the data $(S,|\mathbf B|_S$, oriented transform, $\iota'(S))$ determine the field near
$S$, in smooth regularity as well, for $\iota(S)$ irrational or $\iota'(S)\ne0$.
- *Why.* If $\lambda\ne\tilde\lambda$, the difference has order $k=1$ with $\mu=\lambda-\tilde\lambda$. Lemma C at
  $k=1$ compares only the $c^2$ coefficient of the profile, which gives $\mu=0$, a contradiction. So
  $\lambda=\tilde\lambda$. Then Theorem V's elliptic argument (zero Cauchy data of $\mathbf D$ for
  $\Delta\mathbf D=-\lambda^2\mathbf D$) gives $\mathbf D=0$.
- *What it adds.* It makes M289 K2's "$\iota'$ fixes $\lambda$" rigorous on any torus, with no Diophantine
  hypothesis.
- *Grade.* The referee's CLAIM, with the proof above (two lines, from ACCEPTED parts). It needs a second reader.

## Open questions

1. **Convergence of the helical family.** Is the formal (E$_3$) family of P5 convergent?
   - *Setting.* The helical Grad–Shafranov Cauchy problem at $S$ is Fuchsian: $\tilde\lambda$ is analytic in
     $\tilde x$ but not in $\chi_h\sim x^3$.
   - *Tools.* Baouendi–Goulaouic or Gérard–Tahara for nonlinear Fuchsian equations, with the indicial exponent $k$
     as the free datum.
   - *What it would give.* Two distinct analytic force-free fields in a periodic cylinder with the same $S$,
     $|\mathbf B|_S$, $\iota(S)$ and $\iota(\psi)$. That would show that T2 is sharp.
2. **(E$_k$) at a torus in $\mathbb R^3$.** Take an axisymmetric force-free field with a shearless rational torus of
   revolution ($\bar q$ is then constant) and $\rho=k(k+1)$, $k\ge3$. Does a non-axisymmetric formal pair exist?
   - At the Taylor level at $S$ the divisors $n'-m'\iota_0$ are bounded below, so the formal step may go through.
   - A convergent series would give $\tilde{\mathbf B}$ an analytic first integral without symmetry, so nested
     tori across all nearby rationals. That is the integrability problem itself, and divergence is the generic
     expectation.
3. **Rational MHS.** At rational $\iota(S)$ with nonconstant pressure, do $(S,|\mathbf B|_S,\iota(\psi),p(\psi))$
   fix the field?
   - *Consistency test.* On a torus of revolution with rotational strength, the pair $(\mathbf B,R_*\mathbf B)$
     shows that any such theorem must allow 5b9fce30's $\mathcal I=k(k+1)$ as an exception.
   - *Where to start.* proof.md §9 leaves one free line function at leading order.
4. **(E$_j$).** Is there a force-free field with a shearless rational torus, $\bar q$ nonconstant, satisfying
   (E$_j$), and does its leading jet persist? The equation is nonperturbative in $W$.
5. **Formal existence for given data.** At an irrational torus with an analytic trace, prescribe $\lambda(\psi)$ and
   $\iota(\psi)$ (or $p(\psi)$ and $\iota(\psi)$). Is there a formal collar? Uniqueness leaves only this existence
   half, and for nonconstant $\lambda$ or pressure no local existence theorem is known. M289 K1 (CK) covers only
   constant $\lambda$.
6. **Smooth beyond flatness, nonconstant $\lambda$.** This is M289 open question 3, now with T1 (b) as its
   starting point. proof.md §8 names the two nonlocal terms.

## What it answers

- **The brief's questions.**
  - Cases 1 and 2: rigid, and fully answered in the analytic class (T1). Smooth: flatness only.
  - Case 3: rigid off (E$_j$) and (E$_k$) (T2). In a symmetric model, (E$_k$) carries a formal non-uniqueness for
    $k\ge3$, and $k=j$ is obstructed. The brief's slab mode is not a pair, because it moves $S$.
  - MHS: irrational only. The brief's "If it works" paragraph is right for force-free fields.
- **Premise.** The brief asked what the project needs. Its split of the rational case by shear order is exactly
  where the answer changes. Its expectation from the slab, that case 3 is not rigid, was wrong in the form stated:
  the slab's mode moves $S$, and the true case-3 freedom sits at the indicial values (E$_k$), not at generic
  shearless tori.
- **The M289 referee's conclusion** (M289 REVIEW, "Bearing of X314 and M311"). The claim: "together with X314's
  circulation lemma, T1 and T3 make every open Gen cell an existence question for given data, and the only
  candidate obstruction is integrability at the rationals near $\iota(s_0)$". Verdict: **it holds in part.**
  - **Uniqueness, force-free.** It holds in every analytic force-free cell with nonzero shear or irrational
    $\iota(S)$, on any torus, resonant or transverse, for any $\lambda(\psi)$. The circulation lemma is already
    inside T1 (Lemma 0), and QS on $S$ is a condition on $(S,|\mathbf B|_S,\iota(S))$ (M289 L1).
  - **Uniqueness, MHS.** It holds only at irrational $\iota(S)$ (T3). At rational $\iota(S)$ with nonconstant
    pressure nothing is proved. This includes every resonant QS torus with pressure varying near it, since
    resonant tori are rational, and every rational transverse torus with pressure. On tori of revolution this
    cell has a genuine candidate exception (5b9fce30), so a uniqueness theorem there must have exceptions. Read
    "every open Gen cell" as "every force-free Gen cell, and every MHS Gen cell at irrational $\iota(S)$".
  - **What the data are.** "Given data" includes two free functions, $\iota(\psi)$ and $p(\psi)$, beside the trace.
    The trace itself must solve the QS surface equations, which is open off tori of revolution (M289 open
    question 1). So this is no reduction to finitely many unknowns.
  - **"The only candidate obstruction".** This does not follow. Uniqueness says nothing about existence. Only for
    constant $\lambda$ is there a local existence theorem (K1, Cauchy–Kovalevskaya), so that existence reduces to
    nested tori across the rationals (M289's "integrable extension" question). For nonconstant $\lambda$ and for
    MHS there are other candidate obstructions:
    - the formal solvability at $S$ for given profiles: magnetic differential equations at each order, with small
      divisors at irrational $S$ (open question 5);
    - the convergence of the formal series;
    - only then, integrability at the rationals.
  - **Smooth cells.** Only flatness is proved, so the smooth (S) cells are not reduced to existence questions.
- **(E$_k$) and 5b9fce30's $\mathcal I=k(k+1)$.**
  - *Same mechanism.* At a rational torus the leading jet of the difference reduces to functions of the line. The
    line-averaged transport of the label, (B3) here and (6) there, coupled to one more equation, (A2) with the
    $\lambda$ expansion here and (8) there, is an Euler system with indicial polynomial $k(k+1)$. In both, $k$ is
    the order of the field difference, and the tori tilt at order $k+1-j$: $u=O(s^k)$ in 5b9fce30, with $j=1$.
  - *Different drives.* In 5b9fce30 the drive is $P=p'$ at a sheared torus. $\mathcal I$ is the Suydam/Mercier-type
    index; on a cylinder it reduces to X144's ratio. Here the drive is $(j-1)\lambda^{(j-1)}$ at a torus of shear
    order $j\ge2$. For force-free fields with shear the drive coefficient vanishes, so there is no exception. That
    matches 5b9fce30 at $dp=0$ and T1 case 2.
  - *Symmetric averages.* Both need line averages that do not vary from line to line: 5b9fce30 assumes a torus of
    revolution ($A,D_*,C,E$ are global means), and (E$_k$) needs $\bar q$ constant. Without symmetry, (E$_k$) is
    infinitely many conditions.
  - *Complementary cells.* (E$_k$) is force-free and shearless; $\mathcal I$ is MHS and sheared. The rational MHS
    case M311 did not do is the cell of 5b9fce30.
  - *Nonlinear fate.* For (E$_k$) it is known in one model: obstructed at $k=j$, formal at $k\ge j+1$. For
    $\mathcal I$ nothing nonlinear is known.

## Tools and techniques

- **The three lemmas are natural and reusable.** They are the first-differing-jet method of X314 §2, sharpened
  where X314 stopped. Lemma A uses the curl equation at order $x^{k-1}$, which leaves one scalar per order. Lemma B
  is line-averaged transport of the label difference, and bounds the tilt by the shear order. Lemma C writes the
  fluxes as volume integrals, so that the profile becomes a mean identity. None is a detour. Together they are a
  general "one torus + profiles" uniqueness machine. The natural next uses are rational MHS (next order) and
  two-torus problems with given profiles.
- **Indicial reading of exceptions.** At a rational torus, the line-averaged normal problem is Fuchsian, and its
  exceptions are integer Frobenius exponents. That organises 5b9fce30, (E$_k$), and probably the rational MHS
  exceptions to come.
- **The helical formal construction** (helical_order.py). It uses generic Taylor inversion of the helical flux, the
  full flux functional and a canonical gauge. It is reusable for the MHS analogue (Next steps, item 3).
- **Gauge lesson.** In a resonant formal construction, setting the free symbols to zero adds the homogeneous mode
  with a truncation-dependent coefficient, so growth numbers are void unless the gauge is fixed. The lane found and
  fixed this. It applies to every series construction with a free indicial datum.
- **My checker** (review/indep_cyl.py, indep_eps2.py). The label change $\xi$ is kept as its own unknown, with no
  division by $\mathbf k\cdot\mathbf B$, and the truncation is controlled by comparing $N$ with $N+4$. It is a quick
  second engine for any cylinder (E$_k$) or Suydam-type test.

## Important

- **M289 REVIEW, "Bearing of X314 and M311" (l. 242–249), should be corrected before the M289 merge.**
  - Restrict "every open Gen cell" to force-free cells and to MHS cells at irrational $\iota(S)$.
  - Drop "the only candidate obstruction is integrability at the rationals", or restrict it to constant
    $\lambda$ (Theorem V with K1).
- **proof.md §1** needs the chart sentence (Errors, item 1) before T1–T3 are quoted as ACCEPTED in the graph. It is
  a one-line fix and changes no conclusion.
- No accepted fact is contradicted.

## Next steps

1. **Rational MHS, sheared (lane, 4 h, Opus).** Push proof.md §9 to order $x^{k+1}$, then specialise to a torus of
   revolution and check that the exceptional set reduces to 5b9fce30's $\mathcal I=k(k+1)$. This closes the gap in
   the M289 conclusion for resonant and rational QS tori with pressure.
2. **MHS analogue of P5 (short computational lane).** Take a periodic cylinder with pressure and a sheared rational
   surface where the Suydam-type index equals $k(k+1)$, and reuse helical_order.py with $p(\psi)$ fixed. Does the
   indicial mode persist formally?
   - If the tilt gains powers per order as in P5, forcing misses the resonance for $k\ge2$.
   - It would be the first nonlinear test of 5b9fce30's exception, in a symmetric model.
3. **Convergence of P5 (analysis lane, lower priority).** A majorant argument for the Briot–Bouquet recursion of
   proof.md §7.1. It would make T2 sharp, but only in a periodic cylinder, so it is of limited weight for the
   problem statement.
4. **Smooth two-field continuation (M289's next step 1).** Now start it from T1 (b). The constant-$\lambda$ case
   is done by the remark above. The real case is nonconstant $\lambda$, with the nonlocal terms of proof.md §8.

## Reproduction log

All runs: `SW_CORES=12-13 swarm/sw run M311 swarm/M311/review/<copy> [args]`, on copies of the lane's scripts
(sha256 of helical_order.py identical to the lane's, 57651b22…). Outputs in review/, compared to the lane's files
with the `[sw]` and exit lines stripped.

| Run | Time | Result |
|---|---|---|
| slab_xi.py | 2 s | identical |
| cyl_kernel.py; cyl_kernel.py 2 | 17 s; 20 s | identical |
| indicial_ell.py | 45 s | identical |
| cyl_shear.py | 36 s | identical |
| level_check.py | 3 s | identical |
| helical_formal.py | 11 s | identical |
| helical_order.py 4 15 | 14 s | identical |
| helical_order.py 3 15 -12/25 2 ($\rho=6$ control) | 7 s | identical (inconsistent at $\varepsilon^2$, $\ell=2$) |
| helical_order.py 8 19 -48/125 3 growth canon | 87 s | identical |
| helical_order.py 12 21 -48/125 3 growth canon | 446 s | identical (all checks pass to $\varepsilon^{12}$) |
| indep_profile.py (mine) | ~3 min | 12/12 agree with (4.1) |
| indep_cyl.py 1 2 12; 1 3 12; 2 3 12; 1 2 16 (mine) | 12–20 s each | modes exactly at the predicted $\rho=6,12,20$ |
| indep_eps2.py, $(p,q,k)\in\{(1,2),(1,3)\}\times\{2,3,4\}$, $N=14$ and $22$ (mine) | 11–13 s each | consistent at $k=3,4$; obstructed at $k=2$ |
