# M188 result — one transverse QS torus in a nonsymmetric vacuum filling

**[3c2a0e8c] is not decided.** Neither case of the brief is settled completely. What follows are exclusions with
written proofs, one numerical exclusion on the only exact integrable family known, and a statement of what blocks.

All proofs are in [proof.md](proof.md). Evidence level of everything here: **internally checked, not refereed**;
numerical statements are float64 and say so.

## Results

### 1. Finite return does not force a mirror or a single harmonic-morphism chart (exact examples, numerical check)

The paraboloidal members of the exact family of `refs/vacuum_nested_surfaces.tex` have a constant transform
$\iota=\operatorname{sech}(\pi K/K')/\cosh u_0$ (for $v_0=\delta=0$, $N=1$). At rational $\iota=j/q$ they are
closed-form vacuum fields in $\mathbb R^3$ with $P^q=\mathrm{id}$ and $P\ne\mathrm{id}$.

- They have no reversing mirror: a mirror forces $P=\mathrm{id}$ (Lemma 2). Their potential is a sum of two
  harmonic-morphism charts $u+i\zeta$, $v+i\zeta$, not one.
- Check (`web.py`, `web_check.py`, numerical): divergence and curl vanish to $10^{-9}$ (finite differences), the
  label is conserved to $10^{-11}$, and $|P^qa-a|\le4\times10^{-12}$ on full grids for
  $\iota=1/3,\ 2/5,\ 1/2$ ($K'/K=2.5$) and $1/2,\ 2/3$ ($K'/K=4$), while $|Pa-a|$ is of order $0.1$.
- So the answer to the brief's question "does finite return in vacuum force a reversing reflection or
  harmonic-morphism structure" is **no**.

### 2. Closure by a reversing Euclidean symmetry is exactly the mirror case, and the mirror case has no transverse torus (proved, internally checked)

- **Lemma 2.** An isometry $R$ with $R(V)=V$ and $R_*\mathbf B=-\mathbf B$ is a plane reflection or a half-turn about
  a line. A reflection contains two level disks in its plane and gives $P=\mathrm{id}$. A half-turn (stellarator
  symmetry) forces no closure: the irrational paraboloidal members have one.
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

### 4. The exact web family has no nonresonant QS torus in the tested members (numerical, float64)

TABLES

### 5. Infinite return has no local obstruction of any finite order (proved, internally checked)

- **Lemma 6.** At a rational leaf with shear the first normal jet of $P^q$ is the shear integral
  $\sigma(\alpha')=\oint2\tau_g|\mathbf B|/|\nabla u|^2\,dl$, and the Boozer line label is
  $d\alpha\propto|\sigma|^{-1/2}d\alpha'$. The transverse condition is one equation on the surface data.
- $P^q$ has a formal first integral to every order in the distance from the leaf. So, given analytic surface data
  satisfying that one equation, a filling near the leaf exists formally to all orders. The same holds at a
  Diophantine leaf.
- Hence the vacuum form of X144's condition [07660800] is empty at every order, not only at first order. A local
  obstruction at a sheared rational leaf, which the brief asked for, does not exist at finite order. What can fail
  is beyond all orders, and global.

### 6. Second-order closure at $c\nabla\phi$ (proved, internally checked; formula checked numerically)

- **Proposition 5.** For $\Phi=\phi+\eta\Phi_1+\eta^2\Phi_2$, $\Phi_1=\sum(a_m\cos m\phi+b_m\sin m\phi)$:
  $P=\mathrm{id}+2\pi\eta^2[R(\partial_z\psi_2,-\partial_R\psi_2)+R^2\nabla\langle\Phi_2\rangle]+O(\eta^3)$,
  $\psi_2=\tfrac12R^3\sum_m\{b_m,a_m\}/m$. Closure to second order holds iff $\Delta^*\psi_2=0$.
- The mirror class has $\psi_2=0$. So have fields with no mirror, for example
  $\Phi_1=c_1\sin\phi+c_2\cos2\phi$.
- Numerical check (`closure2.py`, `closure2.txt`): for a generic $\Phi_1$ the relative error of the prediction is
  $0.15,\ 0.071,\ 0.034$ at $\eta=0.02,\ 0.01,\ 0.005$. For the no-mirror example $|P-\mathrm{id}|/\eta^3$ tends to
  about 88 (ratios $11.9$, $9.5$ towards 8). For a mirror example $|P-\mathrm{id}|=3\times10^{-15}$.
- So the second-order analysis the brief proposed does not rule out finite return without a mirror. It does not
  produce it either: at order three the condition is linear in the nonaxisymmetric part of $\Phi_2$, and for a
  $\Phi_1$ with finitely many modes it is one equation in two variables for finitely many functions of one variable.
- Flat analogue ($\Phi=z+\eta\Phi_1$, periodic): closure to second order holds iff the family of displacement
  loops $x_\perp\mapsto V(x_\perp,\cdot)$, $V=\partial_z^{-1}\nabla\Phi_1$, is isotropic for the loop-space form
  $\oint\partial_z\delta_1V\cdot\delta_2V\,dz$; equivalently $\sum_n\beta_n^*\omega/n=0$ for the Fourier coefficients
  $\beta_n:\mathbb R^2\to\mathbb C^3$ of $\nabla\Phi_1$ and the Kähler form $\omega$. The mirror class is the case of
  totally real $\beta_n$.

### 7. Shape restricts helicity (proved, internally checked)

- **Lemma 7.** On a nonresonant QS torus of a field that is vacuum inside it, the curve $\{F=\max\}$ lies where the
  surface is strictly concave along $\mathbf B$ (Hopf's lemma). Every closed curve of locally convex points has
  class proportional to $(M,N)$. A torus with a locally convex poloidal ring has $M=0$.
- No filling and no assumption on the return are needed.

### 8. Stability of the mirror exclusion (short argument, internally checked)

If the field is within $\eta$ in $C^1$ of a mirror-class field on $V$, a transverse torus with
$|M\iota-N|\ge\omega_0$ has $\operatorname{osc}f\le C(\omega_0)\,\eta$: the identity $F(a,t)=F(a,-t)$ holds up to
$O(\eta)$ on $|t|\le\pi/\omega_0$, and the argument of Corollary 2 gives $|f(x)-f(y)|\le C\eta$.

## Structure of the problem (heuristic unless marked)

- **Count.** A torus $S$ determines its vacuum field inside (Neumann problem). The shape is one function of two
  variables. Transverse QS on $S$ is one equation in two variables, modulo the profile. Finite return is a further
  equation in two variables ($P^q=\mathrm{id}$ on the disk). So a finite-return transverse torus is overdetermined by
  one function of two variables, unless closure is automatic in a class with that much freedom.
- **Closure classes known.** The mirror class has the full freedom (a Dirichlet problem between two planes) and is
  excluded by parity. The harmonic-morphism classes have a holomorphic function: the conical one is excluded by
  Lemma 3, the annular López one by [c88d7cfc]. The web family has finitely many parameters and fails numerically.
  Near $c\nabla\phi$ the period is a submersion.
- **What would change this.** A closed-line vacuum class with two-variable freedom and no mirror. Proposition 5
  shows the second-order cone at $c\nabla\phi$ is that large. Whether any of it survives to all orders is open; the
  linearized closure operator is smoothing, so a truncated rank test cannot decide it.
- **Infinite return.** By result 5 the local theory never obstructs. The question is whether the Neumann field of a
  torus that is QS on its boundary can be integrable in the whole solid. Only finitely many parameters of exactly
  integrable nonsymmetric vacuum fields are known.
- **Comparison with X144 (force-free).** There $\nabla\times\mathbf B=\lambda\mathbf B$ with $\lambda$ a free
  function on the space of lines. This is the two-variable freedom that makes closure automatic without a mirror.
  Vacuum has $\lambda=0$. The block is specific to vacuum.

## What blocks

1. *Producing finite return without a reflection* does not block: exact examples exist (result 1). They come in
   finite-parameter or holomorphic families only.
2. *The profile conditions* block in every closure class available: parity in the mirror class, scaling in the
   conical class, [c88d7cfc] in the López class, the numerical test in the web family.
3. *Global integrability* blocks the infinite-return case. No local argument can decide it (result 5).

## What failed, with scope

- **A general exclusion for finite return.** I looked for a functional $A_g$ with no interior critical point, or a
  contradiction between Hopf's lemma on $\{F=\max\}$ and the constancy of all $A_g$ on $\Gamma$. None found. The
  special classes have one ($\oint\log F\,d\Phi$ in the conical and planar classes), the general case does not:
  $\Delta\log|\nabla\Phi|$ has no sign in three dimensions. A general argument may still exist.
- **A second-order exclusion in the flat weak-field model.** With QS data on $\Gamma$ the second-order stream
  function has a strict sign on $\Gamma$ (Hopf) and must be harmonic inside. For one harmonic of the profile this
  forces $|M|=1$. For general profiles I found no contradiction. Not written up as a result.
- **Analytic proof for the web family.** Not attempted beyond the symmetric points, where the first-order test is
  empty: on the half-turn axis the tangential gradient of $F$ vanishes identically.

## Unfinished runs and cluster requests

None. No cluster request was made.

## Ideas not pursued, and what I would try next

NEXT
