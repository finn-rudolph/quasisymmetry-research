# M188 result — one transverse QS torus in a nonsymmetric vacuum filling

**[3c2a0e8c] is not decided.** Neither case of the brief is settled completely. What follows are exclusions with
written proofs, answers to the brief's side questions, one exact exclusion in a model, one numerical non-continuation
result in the many-period regime (result 10), and a statement of what blocks.

All proofs are in [proof.md](proof.md). Evidence level of everything here: **internally checked, not refereed**;
numerical statements are float64 and say so. "Transverse" means $M\ne0$, "nonresonant" means $M\iota-N\ne0$.

## Results

### 1. Finite return does not force a mirror or a single harmonic-morphism chart

The paraboloidal members of the exact family of `refs/vacuum_nested_surfaces.tex` have constant transform
$\cos(\pi\delta/K')/[\cosh u_0\cosh v_0\cosh(\pi K/K')]$ for one period and zero transform for $N_f>1$
([a712a9f3], proved, accepted). So closed-form vacuum fields in $\mathbb R^3$ with $P^q=\mathrm{id}$ exist.

- At rational nonzero transform $j/q$ they have $P\ne\mathrm{id}$, hence no reversing mirror of $(V,\mathbf B)$:
  a mirror forces $P=\mathrm{id}$ (Lemma 2). This step is proved; it uses [a712a9f3] for the transform.
- Identity return without a mirror (numerical, `nomirror.py`, `nomirror.txt`). The members with $N_f=2$ have
  $P=\mathrm{id}$ ([a712a9f3]; own check: four off-axis lines close to $1.2\times10^{-11}$ after one turn, the
  axis line to $4\times10^{-9}$). A reversing mirror needs a
  level disk of $\Phi$ lying in a plane normal to $\mathbf B$ (Lemma 2). For $K'/K=2.5$, $u_0=1$ and
  $\delta/K'=0.13,\,0.25,\,0.37,\,0.5$ ($v_0=0$ and $0.15$), $0.75$ ($v_0=0$) no level through the five lines is
  planar: the smallest defect (sine of the angle between normals, relative offset from the plane) is
  $7\times10^{-3}$ to $2\times10^{-2}$. At $\delta=0$ and $\delta=K'$, where there is a mirror, it is $10^{-9}$, and
  $6\times10^{-9}$ in the one-period control $\delta=K'/2$. So identity return does not force a mirror either.
- Their potential is a sum of two holomorphic profiles in the two charts $u+i\zeta$, $v+i\zeta$ of the confocal web.
  The single-chart annular López class has one-turn closure [c88d7cfc], so the members with $P\ne\mathrm{id}$ are
  not in it.
- So the answer to the brief's question "does finite return in vacuum force a reversing reflection or
  harmonic-morphism structure" is **no**. These fields carry no angular QS torus for any filling
  ([b640a3af], proved, accepted), so they are not examples for [3c2a0e8c].
- Own checks (`web.py`, `web_check.py`, `web_test1.py`; numerical): divergence and curl vanish to $10^{-9}$ (finite
  differences), the label is conserved to $10^{-11}$, and $|P^qa-a|\le1.1\times10^{-11}$ on full grids for
  seven members with rational transform (table in result 9), while $|Pa-a|$ is of order $0.1$. For the member with
  $v_0=0.05$, $\delta=0.4$ the value of $u_0$ with $\iota=1/3$ was found numerically and agrees with the formula.

### 2. Closure by a reversing Euclidean symmetry is exactly the mirror case, and the mirror case has no transverse torus (proved, internally checked)

- **Lemma 2.** An isometry $R$ with $R(V)=V$ and $R_*\mathbf B=-\mathbf B$ is a plane reflection or a half-turn about
  a line. A reflection contains two level disks of $\Phi$ in its plane and gives $P=\mathrm{id}$. A half-turn
  (stellarator symmetry) forces no closure: the paraboloidal members with $v_0=\delta=0$ have one, at any transform.
- **Corollary 2** ((B) of the brief, re-derived): with a reversing mirror no leaf of any filling is a nonresonant
  angular QS torus with $M\ne0$.
- Field-preserving finite symmetries force no closure either.

### 3. A continuous similarity symmetry excludes every nonresonant QS torus (proved, internally checked)

- **Lemma 3.** If a one-parameter family of similarities with nontrivial dilation maps lines to lines, no compact
  invariant torus bounding a vacuum solid torus is nonresonant angular QS, for any $(M,N)$. The proof compares
  $\max F$ on the torus and on its dilated copy and uses the maximum principle for $F=|\mathbf B|^2$.
- This covers the conical harmonic-morphism class $\Phi=\operatorname{Re}h(\zeta(x/|x|))$: closed lines, a
  holomorphic free function, in general no Euclidean symmetry.
- **Continuous symmetry in general.** Euclidean symmetry is excluded by hypothesis and is used nowhere. Similarity
  symmetry is allowed by the brief and is excluded by Lemma 3. Translation-invariant planar fields are treated in a
  remark of proof.md §3 ($\oint\log F\,d\Phi$ is strictly monotone in the flux).

### 4. Infinite return has no local obstruction of any finite order (proved, internally checked)

- **Lemma 6.** At a rational leaf with shear the first normal jet of $P^q$ is the shear integral
  $\sigma(\alpha')=\oint2\tau_g|\mathbf B|/|\nabla u|^2\,dl$, and the Boozer line label is
  $d\alpha\propto|\sigma|^{-1/2}d\alpha'$. The transverse condition is one equation on the surface data.
- $P^q$ has a formal first integral to every order in the distance from the leaf. So, given analytic surface data
  satisfying that one equation, a filling near the leaf exists formally to all orders. The same holds at a
  Diophantine leaf.
- Hence the vacuum form of X144's condition [07660800] is empty at every order, not only at first order. A local
  obstruction at a sheared rational leaf, which the brief asked for, does not exist at finite order. What can fail
  is beyond all orders, and global.
- The formula for $\sigma$ was not checked numerically. It has the form of the classical statement that the local
  shear of a field line is made of a parallel-current term and the normal torsion of the line on its surface (see
  for example the decomposition in arXiv:1208.4313), integrated along a closed line with the weight
  $|\mathbf B|/|\nabla u|^2$. I did not compare coefficient and sign with the literature.

### 5. Flat weak-field model: closure to second order excludes a single-harmonic transverse profile (proved, internally checked, algebra exact by sympy; model only)

- **Proposition 8.** If $(\Delta-k^2)\varphi=0$ for a complex $\varphi$ in the plane and the Jacobian
  $J[\varphi]=|\partial\varphi|^2-|\bar\partial\varphi|^2$ is harmonic, then $J=0$ at every zero of $\varphi$. Proof:
  $\Delta J=0$ generates $|\partial^n\varphi|^2-|\bar\partial^n\varphi|^2=(-1)^{n+1}nJ$ for all $n$; these are Gram
  entries of vectors in $\mathbb C^2$, and two $3\times3$ Gram minors at a zero of $\varphi$ give $J(2J^2+3|\partial
  J|^2)=0$.
- **Proposition 9.** For $\Phi=z+\eta\Phi_1+\eta^2\Phi_2$, periodic in $z$: the return is $\mathrm{id}+O(\eta^3)$ iff
  $\psi_2=\sum_n(2/nk_1)J[\varphi_n]$ is harmonic ($\varphi_n$ the Fourier coefficients of $\Phi_1$). If the
  first-order strength on $\Gamma\times S^1$ is $A\cos(M\alpha-N'k_1z)$ with $M,N'\ne0$, only one harmonic
  $\varphi$ is present, it has a zero inside $\Gamma$ (winding $M$), and $J[\varphi]$ has one strict sign on $\Gamma$
  (Hopf). Harmonicity gives $J\ne0$ inside, against Proposition 8. No symmetry of $\Gamma$ or $\alpha$ is assumed.
- Exact check of the algebra (`gram_check.py`, `gram_check.txt`, sympy, exit 0): the Taylor coefficients of
  $\Delta J$ of order $\le4$ at a zero of $\varphi$, computed from the Leibniz rule, equal the stated combinations
  of Gram entries; both Gram determinants vanish identically; with the entries inserted,
  $\det_2+24\det_1=-60\,J\,(2J^2+3|\partial J|^2)$. So Proposition 8 uses only $\Delta J=O(|x|^5)$ at the zero.
- Numerical test of the algebra (`flat2.py`, `flat2.txt`; float64 least squares on the Taylor coefficients at a
  zero, built from the Leibniz rule, not from the Gram identities). With the equations of order $\le3$ every one of
  12 random starts converges ($\le3\times10^{-14}$), and the solutions have $Q_{4,4}=-24J$ to six digits, the value
  the two minors predict (the order-4 equation asks $-4J$). With order 4 included and $J(0)\ne0$
  ($|\bar\partial\varphi/\partial\varphi|=0,\ 0.5,\ 2$ at the zero) none of 24 starts converges: residuals stay at
  $3\times10^{-3}$ to $2\times10^{-2}$ and the coefficients run off. With $J(0)=0$ all 24 starts converge
  ($\le2\times10^{-12}$).
- Numerical check of the return formula (`flat_check.py`, `flat_check.txt`, float64): for a helical and a generic
  $\varphi$ the relative error of the second-order prediction is $6.6\times10^{-2}$ to $8.2\times10^{-3}$ and
  $4.8\times10^{-2}$ to $7.6\times10^{-3}$ at $\eta=0.02$ to $0.0025$, halving with $\eta$. For
  $\varphi=Ae^{kx}+iye^{-kx}$, which is not totally real and has constant $J$, $|P-\mathrm{id}|/\eta^4$ tends to
  about 32 at the first test point (third order vanishes for one harmonic by the shift $z\to z+L/2$). For a
  mirror example $|P-\mathrm{id}|\le10^{-15}$.
- **Scope.** This is the periodic cylinder with a fixed number of periods. It is not a limit of the problem in
  $\mathbb R^3$: there the base field $c\nabla\phi$ has strength $1/R^2$, not constant on a closed section. In the
  many-period limit the full-turn return is the flow of $\tilde\psi=\psi_2+\text{harmonic}$, and finite return asks
  that $\tilde\psi$ be isochronous, not that $\psi_2$ be harmonic (the other conditions of that regime are in
  result 10). Profiles with several harmonics are open even in the model.

- **Two harmonics: exploration, inconclusive** (`twoharm.py`, `twoharm.txt`; float64 least squares, crude). The
  pointwise statement of Proposition 8 is false for two harmonics: $\varphi_{N'}=\sinh kx$,
  $\varphi_{2N'}=Ae^{2kx}+iye^{-2kx}$ give $J[\varphi_{N'}]+\tfrac12J[\varphi_{2N'}]=k\operatorname{Re}A$, a nonzero
  constant on the zero line of $\varphi_{N'}$ (`twoharm_exact.py`, sympy, exact). So an exclusion must use the
  boundary conditions on $\Gamma$. The exploration looks for $\Gamma$ (mean radius between $0.8/k$ and $1.1/k$),
  a phase $\beta$ and two Helmholtz solutions with $\varphi_{N'}=e^{i\beta}$, $\varphi_{2N'}=c_2e^{2i\beta}$ on
  $\Gamma$ and the closure equation inside. Root mean square residual at the end, two starts each, truncation
  $D=6,\ 9,\ 12$:

  | $c_2$ | $D=6$ | $D=9$ | $D=12$ |
  |---|---|---|---|
  | 0 (control, one harmonic) | 2.5e-2, 2.3e-2 | 1.8e-2, 2.1e-2 | 1.7e-2, 1.7e-2 |
  | 0.3 | 3.4e-2, 3.7e-2 | 3.3e-2, 3.3e-2 | 3.1e-2, 3.1e-2 |
  | 1.0 | 0.129, 0.129 | 0.124, 0.124 | 0.123, 0.134 |

  No run came near a solution, and the runs with two harmonics end above the control, which has no solution by
  Proposition 9. This is not evidence of nonexistence: 17 of the 18 runs stopped at the limit of 300 evaluations,
  the runs with $c_2=1$ did not even meet the boundary condition (error $0.7$, phase not monotone), and the
  residual depends on the allowed size of $\Gamma$ (with mean radius allowed down to $0.4/k$ the control ends at
  $3.6\times10^{-3}$). The count says solutions are not expected: $\Gamma$ and $\beta$ are two functions of one
  variable, the closure equation is one function of two variables.

### 6. Second-order closure at $c\nabla\phi$ (proved, internally checked; formula checked numerically)

- **Proposition 5.** For $\Phi=\phi+\eta\Phi_1+\eta^2\Phi_2$, $\Phi_1=\sum(a_m\cos m\phi+b_m\sin m\phi)$:
  $P=\mathrm{id}+2\pi\eta^2[R(\partial_z\psi_2,-\partial_R\psi_2)+R^2\nabla\langle\Phi_2\rangle]+O(\eta^3)$,
  $\psi_2=\tfrac12R^3\sum_m\{b_m,a_m\}/m$. Closure to second order holds iff $\Delta^*\psi_2=0$.
- The mirror class has $\psi_2=0$. So have fields with no mirror, for example
  $\Phi_1=c_1\sin\phi+c_2\cos2\phi$.
- Numerical check (`closure2.py`, `closure2.txt`): for a generic $\Phi_1$ the relative error of the prediction is
  $0.15,\ 0.071,\ 0.034$ at $\eta=0.02,\ 0.01,\ 0.005$. For the no-mirror example $|P-\mathrm{id}|/\eta^3$ is
  $569,\ 156,\ 105,\ 88$ at $\eta=0.04,\ 0.02,\ 0.01,\ 0.005$. For a mirror example $|P-\mathrm{id}|=3\times10^{-15}$.
- So the second-order analysis the brief proposed does not rule out finite return without a mirror. It does not
  produce it either: at order three the condition is linear in the nonaxisymmetric part of $\Phi_2$, and for a
  $\Phi_1$ with finitely many modes it is one equation in two variables for finitely many functions of one variable.
- Flat analogue: closure to second order holds iff the family of displacement loops is isotropic for the loop-space
  symplectic form (proof.md §5). The mirror class is the totally real case.

### 7. Shape restricts helicity (proved, internally checked)

- **Lemma 7.** On a nonresonant QS torus of a field that is vacuum inside it, the curve $\{F=\max\}$ lies where the
  surface is strictly concave along $\mathbf B$ (Hopf's lemma). Every closed curve of locally convex points has
  class proportional to $(M,N)$. A torus with a locally convex poloidal ring has $M=0$.
- No filling and no assumption on the return are needed.

### 8. Stability of the mirror exclusion (short argument, internally checked)

If the field is within $\eta$ in $C^1$ of a mirror-class field on $V$, a transverse torus with
$|M\iota-N|\ge\omega_0$ has $\operatorname{osc}f\le C(\omega_0)\,\eta$: the identity $F(a,t)=F(a,-t)$ holds up to
$O(\eta)$ on $|t|\le\pi/\omega_0$, and the argument of Corollary 2 gives $|f(x)-f(y)|\le C\eta$.

### 9. Numerical confirmation of [b640a3af] on the web family (numerical, float64; nothing new)

[b640a3af] (X146, proved, accepted) already excludes every angular QS torus, for any filling, in the undeformed
charts of this family. I found this fact only after the runs. The runs below test the same statement by a
different method on a few members and agree with it. They add no new exclusion.

**T1, finite-return members** (`web_test1.py`, output `web_test1b.txt`; an earlier output with a worse
normalization is `web_test1.txt`). Test: Lemma 4. On the section of a nonresonant QS torus, for any filling,
$T=\oint d\Phi/F$, $\oint F$, $\oint\log F$, $\oint F^2$, $\max F$ and $\min F$ along the line are all constant.
$T$ is strictly monotone on every ray of the grid, so a section is a level curve of $T$. Column 4: the smallest,
over 12 sampled levels of $T$, of the largest variation of the other functionals on the curve (integrals relative
to their mean, extrema relative to the amplitude of $F$). Column 5: that variation divided by the mean radius,
smallest and largest over the levels.

| $K'/K$ | $\iota$ | grid, $\rho_{\max}$ | $\max\lvert P^qa-a\rvert$ | smallest variation | variation$/\rho$ |
|---|---|---|---|---|---|
| 2.5 | 1/3 | $36\times48$, 1.3 | 1.4e-12 | 2.8e-2 | 0.044 – 0.097 |
| 2.5 | 2/5 | $36\times48$, 1.3 | 3.5e-12 | 4.2e-2 | 0.105 – 0.212 |
| 2.5 | 1/2 | $30\times48$, 0.75 | 1.1e-12 | 5.5e-2 | 0.34 – 17 |
| 4 | 1/2 | $36\times48$, 1.3 | 3.7e-12 | 3.1e-2 | 0.104 – 0.122 |
| 4 | 2/3 | $30\times48$, 0.9 | 3.6e-12 | 2.4e-2 | 0.092 – 0.125 |
| 1.5 | 1/5 | $30\times48$, 0.55 | 9.4e-13 | 9.9e-3 | 0.084 – 0.119 |
| 2.5 | 1/3, $v_0=0.05$, $\delta=0.4$ | $30\times48$, 1.0 | 1.1e-11 | 2.4e-2 | 0.086 – 0.131 |

The variation is carried by $\max F$. On the inner levels the integral functionals vary much less (down to
$10^{-9}$ for $K'/K=1.5$), so they alone would not separate the levels from candidates at this accuracy. Scope:
sections inside the tested disk; 12 levels per member, the space between them is not sampled; float64.

**T2, infinite-return members** (`web_test2.py`, `web_test2.txt`). One line per label torus, 150 turns, 24 tori.
On a nonresonant QS torus all local maxima of $F$ along a line are equal. Column 3: smallest spread of the local
maxima over the 24 tori, in units of the range of $F$ on the line.

| member | transform | smallest spread of maxima | label drift |
|---|---|---|---|
| paraboloidal, $\iota=1/\sqrt5$ (paper) | constant | 0.55 | $\le1.1$e-11 |
| paraboloidal, $K'/K=4$, $u_0=0.8$ | constant, 0.5644 | 0.038 | — |
| ellipsoidal reference member | 0.042 to 0.030 (old estimator) | 0.28 | $\le1.6$e-11 |
| ellipsoidal, $\iota_0=\sqrt2/7$ | 0.2020 to 0.1231 | 0.078 | $\le4.6$e-11 |

The rotation numbers printed in `web_test2.txt` for the first two members are aliased (per-turn unwrapping; the
script was fixed before the fourth member ran, the first three were not re-run). The transforms quoted for the
paraboloidal members are from the formula. The spread columns do not depend on the rotation number.

### 10. Many-period regime: the straight helical torus does not continue to a bent one at leading order (numerical, float64, linearized; reduction internally checked)

Found in the last two hours; checked less than the rest. proof.md §9.

- **Reduced problem.** $\eta^{-2}$ periods, curvature of order $\eta^2$, field periodic with the period, first-order
  profile with one harmonic. To leading order a transverse QS torus with infinite return is a plane domain
  $\Omega$ with boundary $\Gamma$, a complex $\varphi$ and a real harmonic $h$ with: (1) $(\Delta-k^2)\varphi=0$,
  $\varphi=Ce^{i\beta}$ on $\Gamma$; (2) $\tilde\psi=(2/k)J[\varphi]+h$ constant on $\Gamma$; (3)
  $\beta_\tau\partial_\nu\tilde\psi$ constant on $\Gamma$; (4) $|\nabla\varphi|^2+x/\tilde R$ constant on $\Gamma$
  ($x$ along the major radius, $\tilde R=\eta^2R_0$). Condition 4 is the period average of the strength at second
  order, the leading order of (A) of the brief. It holds for finite return too.
- **Checks of the reduction.** The period-average formula behind condition 4,
  $\bar A=1+\eta^2(3\langle\Phi_{1z}^2\rangle-\langle|\nabla_a\Phi_1|^2\rangle-2x/\tilde R)$, agrees with integrated
  lines (`avg_check.py`, `avg_check.txt`: relative error $7.6\times10^{-2}$ to $2\times10^{-4}$, halving with
  $\eta$, two fields, with and without curvature). The return formula behind 2 and 3 is checked in
  `flat_check.txt`. The step from the period map to condition 3 is not checked numerically.
- **Linearization at the helical solution** $\varphi=I_M(kr)e^{iM\theta}$ on a circle, $\tilde R=\infty$
  (`manyper.py`, `manyper.txt`; collocation, Jacobian by central differences, ingredients tested by finite
  differences to $10^{-10}$). Mode 1: the kernel is the two translations. Modes 2 to 4: no kernel for $kr_0\ge0.1$
  ($M=1$), $0.2$ ($M=2$), $0.35$ ($M=3$); below that the rank is not resolved. So the helical solution is isolated up to its parameters and symmetries, to this
  accuracy.
- **Curvature.** The term $x/\tilde R$ forces mode 1 of condition 4. It is not in the range of the linearization.
  The part outside the range, relative to the forcing: $0.0042,\ 0.097,\ 0.29,\ 0.48,\ 0.48$ at
  $kr_0=0.1,\ 0.5,\ 1,\ 2,\ 6$ ($M=1$); $0.0039$ to $0.48$ ($M=2$, $kr_0=0.2$ to $6$); $0.0058$ to $0.45$ ($M=3$,
  $kr_0=0.35$ to $6$). No zero on a grid of 12 radii. Independent of the truncation ($P=4,6,9$: $0.2935$), of the
  number of collocation points and of the finite-difference step (six equal digits, `manyper_rob.txt`). It
  scales like $(kr_0)^2$ at small radius, in line with the solvability of the near-axis theory at first order.
- **Cokernel** (`manyper_cok.py`, `manyper_cok.txt`). The left null vector of the mode-1 block is real, its entry
  on condition 4 is nonzero in all 12 cases printed ($M=1,2,3$; $kr_0=0.5,1,2,4$), and its entries on conditions 2
  and 3 satisfy $c_3=-(r_0^2/M)c_2$ to six digits (the dipole of $h$ drops out). So the obstruction has a clean
  analytic structure; a closed form was not derived.
- **Nonlinear least squares** (three cases): at $\tilde R^{-1}=0$ from a random start near the helical solution it
  converges ($\le10^{-13}$). At $\tilde R^{-1}=0.02$ and $0.05$ it does not: residuals $3.2\times10^{-3}$,
  $5.9\times10^{-3}$, $3.4\times10^{-4}$.
- **Reading.** Because the kernel is exactly the translation symmetry of the flat problem, a family of solutions
  tending to a helical one as $\tilde R^{-1}\to0$ needs the forcing orthogonal to the cokernel (Lyapunov–Schmidt;
  this step is not written out with function spaces). It is not orthogonal. So in this regime, bending the
  straight helical torus by a curvature of order $\eta^2$ destroys single-torus QS at second order and the shape
  cannot repair it.
- **Scope.** Numerical and linearized. Assumed: discrete symmetry of the periods, one harmonic in the first-order
  profile, curvature of order $\eta^2$, infinite return, closeness to the helical family. Not covered: solutions of
  the flat problem far from the helical one, several harmonics, slow modulation around the torus, stronger
  curvature per period (the regime of the known quasi-helical configurations), finite return. This is not an
  exclusion for [3c2a0e8c]; it removes the nearest candidate regime.

## Structure of the problem (heuristic unless marked)

- **Count.** A torus $S$ determines its vacuum field inside (Neumann problem). The shape is one function of two
  variables. Transverse QS on $S$ is one equation in two variables, modulo the profile. So single-torus QS with a
  regular field inside is a determined problem, and solutions are expected. Finite return, or integrability of the
  field in the solid torus, is a further condition of the size of a function of two variables.
- **Closure classes known.** The mirror class has the full freedom (a Dirichlet problem between two planes) and is
  excluded by parity. The harmonic-morphism classes have a holomorphic function: the conical one is excluded by
  Lemma 3, the annular López one by [c88d7cfc]. The web family is excluded by [b640a3af]. Near $c\nabla\phi$ the
  period is a submersion.
- **What would change this.** A closed-line vacuum class with two-variable freedom and no mirror. Proposition 5
  shows the second-order cone at $c\nabla\phi$ is that large. Whether any of it survives to all orders is open; the
  linearized closure operator is smoothing, so a truncated rank test cannot decide it.
- **Infinite return.** By result 4 the local theory never obstructs. The question is whether the Neumann field of a
  torus that is QS on its boundary can be integrable in the whole solid. Only finitely many parameters of exactly
  integrable nonsymmetric vacuum fields are known, and they are excluded.
- **Expansion count, fixed number of periods** (the model of result 5). Each order brings one free harmonic
  function (two-variable boundary data) and two conditions of that size: QS on the torus and identity return. Only
  one-variable freedoms ($\Gamma$, $\alpha$, the profile) are left to absorb the second. Proposition 9 is the first
  instance where this count becomes a proof.
- **Expansion count, many periods** (proof.md §9; result 10). The return per period is close to the identity. To
  leading order the field is integrable for every $\Phi_1$. An analytic symplectic map close to the identity is
  the flow of an autonomous Hamiltonian up to an exponentially small remainder (Neishtadt 1984; Benettin and
  Giorgilli 1994, doi 10.1007/BF02188219; abstract checked only). So in this regime the nested tori exist to all
  orders for every analytic field, and exactness of the filling is beyond all orders. The QS conditions on the
  torus are two real equations on $\Gamma$ for two real functions ($\Gamma$ and the phase $\beta$): determined. An
  earlier version of this entry (synced 22:48) had one equation and said that nonsymmetric solutions near the
  helical one are expected. That was wrong: the second-order period average (condition 4) was missing.
- **Comparison with X144 (force-free).** There $\nabla\times\mathbf B=\lambda\mathbf B$ with $\lambda$ a free
  function on the space of lines. This is the two-variable freedom that makes closure automatic without a mirror.
  Vacuum has $\lambda=0$. The block is specific to vacuum.

## What blocks

1. *Producing finite return without a reflection* does not block: exact examples exist (result 1). They come in
   finite-parameter or holomorphic families only.
2. *The profile conditions* block in every closure class available: parity in the mirror class, scaling in the
   conical class, [c88d7cfc] in the López class, [b640a3af] in the web family, Proposition 9 in the flat model with
   one harmonic.
3. *Global integrability* is the open step in the infinite-return case at a fixed number of periods. No local
   argument at a leaf can decide it (result 4). The exact statement needed is that the Neumann field of a torus
   with QS boundary strength is, or is not, integrable in the whole solid. In the many-period regime integrability
   holds to all orders in the amplitude, and what obstructs there, near the helical solution, is again the profile
   conditions (result 10, numerical and linearized).

## What failed, with scope

- **A general exclusion for finite return.** I looked for a functional $A_g$ with no interior critical point, or a
  contradiction between Hopf's lemma on $\{F=\max\}$ and the constancy of all $A_g$ on $\Gamma$. None found. The
  special classes have one ($\oint\log F\,d\Phi$ in the conical and planar classes), the general case does not:
  $\Delta\log|\nabla\Phi|$ has no sign in three dimensions. A general argument may still exist.
- **Planning.** T1 and T2 were run before I found [b640a3af], which already proves what they test. They are kept
  as confirmations (result 9).
- **Proposition 9 for several harmonics.** The hierarchy mixes the harmonics and the Gram rank grows. Not decided.
- **A T1 run stopped by its own domain check** (`web_test1.txt`, $K'/K=1.5$, $\iota=1/5$, $\rho_{\max}=1.3$: 221 grid
  points outside $u>|v|$, exit status 3). Re-run with $\rho_{\max}=0.55$ in `web_test1b.txt`.
- **The many-period count of the 22:48 sync was wrong** (one condition missing). Corrected in proof.md §9 and
  result 10. The corrected statement goes the other way.
- **`twoharm.py`, two wrong designs and runs I could not stop.** Version 1 imposed $|\varphi_{N'}|=1$ at separate
  points, which totally real solutions satisfy. Version 2 imposed closure on a fixed disk and $\Gamma$ escaped to
  large radius. I tried to stop both batches with `pkill` and wrote in my notes that they were stopped. They
  were not: each shell call has its own process namespace, so the command saw nothing (once it killed its own
  shell). The version-1 batch ran all 18 runs (`twoharm_v1.txt`, not used). The version-2 batch kept running next
  to the final batch, up to 8 processes on the 4 cores for about 20 minutes, each run with the script version on
  disk when it started. Its early lines were lost when I emptied the output file; its six last lines are in
  `twoharm.txt`: lines 3, 4, 11, 12 are from an intermediate version (mean radius down to $0.4/k$) and are not in
  the table; lines 19, 20 are from the final version and are repeated identically by the final batch (lines 29,
  30).
- **`swarm/sw` changed on disk at 23:14 during my last batch** (not by me). Two wrapper calls printed a shell
  syntax error (`line 428`) after their Python process had written its result line (`twoharm.txt`, lines 24–28).
  The result lines are complete. The exit status of those two wrapper calls was not recorded. The messages
  contained the absolute path of the wrapper, which went into the sync of 23:19; I shortened it to `swarm/sw` in
  the file afterwards (the earlier commit still has it).
- **Two Bash calls were denied by the harness** (a wait loop; an in-place edit chained with a status query). Not
  retried. No effect on results.
- **`web_check.py`** printed its checks and then ended with an IndexError at a grid point outside the regular
  domain. Not fixed. The printed values are quoted in result 1.

## Unfinished runs and cluster requests

No run is unfinished: every background batch has exited (the last one at 23:21). Runs that ended early or with an
error message are listed under "What failed". No cluster request was made.

## Ideas not pursued, and what I would try next

- **Several harmonics in the flat model.** Decide whether $\sum_nJ[\varphi_{nN'}]/n$ can be harmonic with
  $\varphi_{nN'}|_\Gamma=c_ne^{-inM\alpha}$. The sum is positive in $\bar\Omega$ and each $\varphi_{nN'}$ has zeros
  there. A formal computation at a zero of $\varphi_{N'}$, as in `flat2.py`, cannot decide it: the pointwise
  statement of Proposition 8 is false for two harmonics (proof.md §8, remark 4: $\varphi_{N'}=\sinh kx$,
  $\varphi_{2N'}=Ae^{2kx}+iye^{-2kx}$). The argument has to use the boundary conditions of all harmonics on
  $\Gamma$. A boundary-integral formulation with $\Gamma$ and $\beta$ as the only unknowns would be the clean
  numerical test; `twoharm.py` is a first, crude version (result 5).
- **The many-period limit** (proof.md §9, result 10). (i) Derive the cokernel vector of the mode-1 block in closed
  form (numbers in `manyper_cok.txt`); it should come from a translation identity, and then the non-solvability
  becomes a proof. The stress-tensor identity of the Helmholtz equation with conditions 1 and 4 gives
  $\oint_\Gamma\beta_\tau\,(j_\nu\tau-j_\tau\nu)\,ds=\tfrac12\tilde R^{-1}|\Omega|\,e_x$, $j=\operatorname{Im}(\bar\varphi\nabla\varphi)$;
  I could not close it with conditions 2 and 3 (not checked beyond the derivation). (ii) Decide
  whether the flat problem 1–4 has solutions other than the helical ones; conditions 1 and 4 are boundary
  conditions of Serrin type ($|\varphi|$ and $|\nabla\varphi|$ constant on $\Gamma$). (iii) Add slow modulation
  around the torus and see whether torsion of the axis enters the mode-1 solvability condition. (iv) For a
  low-order rational surface inside the torus, compute the leading exponentially small island width.
- **The class of all holomorphic profile pairs on a confocal web.** Every pair gives a vacuum field; [b640a3af]
  treats the undeformed pair. Classify finite return in the deformed class. Members with a mirror have profiles
  real on a common section.
- **Third-order closure at $c\nabla\phi$** for $\Phi_1$ with infinitely many modes, and rigidity of the mirror class
  in an analytic norm.
- **Lemma 7 with the Gauss map** for quasi-helical shapes: the concave band must wind as $(M,N)$.
- **Numerical check of the shear integral of Lemma 6** on a rational leaf of the sheared ellipsoidal member.
