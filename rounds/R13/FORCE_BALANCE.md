Last updated 2026-11-30 by a research agent of the orchestrator (Claude Opus 5.5). Not refereed.

# Force balance in the quasisymmetry problem

Two questions: (1) what role force balance plays in the problem of `PROBLEM_STATEMENT.md`; (2) what examples exist
if force balance is dropped.

Evidence labels: **[pub]** published (source given); **[proj]** a project result, with its grade where it has one;
**[here]** derived for this note (short proofs below) or checked here with sympy (`rounds/R13/force_balance_checks.py`,
run through `swarm/sw run ORCH`; output in Appendix A). Nothing here is refereed.

## 0. Short answers

**(1) Role.** Force balance does three things in the problem.

- *It makes the chosen definition meaningful.* The Boozer form $B=B(\psi,M\vartheta_B-N\varphi_B)$ needs Boozer
  coordinates, and those exist only if the current is tangent to the flux surfaces, $\mathbf J\cdot\nabla\psi=0$
  (`refs/stellarators.tex` l. 2156). Force balance with $\nabla p\ne0$ gives this ($\mathbf J\cdot\nabla p=
  \mathbf J\cdot(\mathbf J\times\mathbf B)=0$) and also supplies the flux label, $\psi=p$.
- *It makes the different definitions agree.* On tori with dense field lines and $\nabla p\ne0$, the weak form (W)
  (Rodríguez, Helander, Bhattacharjee), the Boozer/two-term form (B) (the user's choice) and the strong form (S)
  (Burby, Kallinikos, MacKay) are equivalent ((S) after rescaling $\mathbf u$ by a flux function). Without force
  balance they are three different problems: (B) is (W) plus $\mathbf J\cdot\nabla\psi=0$, and neither (B) nor (S)
  implies the other (Sec. 1.2-1.3).
- *It is what makes the problem overdetermined.* Write the current as $\mathbf J=a\,\mathbf u-D\,\mathbf B$ (possible
  when $\mathbf J\cdot\nabla\psi=0$). Given (W), force balance is exactly three scalar conditions:
  $\mathbf J\cdot\nabla\psi=0$, $\mathbf u\cdot\nabla a=0$, $\mathbf B\cdot\nabla a=0$. The first two turn (W) into
  (S) $\cap$ (B); the third is force balance proper. In a heuristic count (three unknown functions of three
  variables), (W) is underdetermined by one, (B) is balanced, and (S), (S) $\cap$ (B) and the full problem are
  overdetermined by one. The last step, $\mathbf B\cdot\nabla a=0$, only constrains functions of two variables,
  because $a$ is already $\mathbf u$-invariant. So the expensive part of force balance is that it *forces* the strong
  form and a tangent current. Once those hold, it adds little (Sec. 1.4).

How much of the project's rigidity comes from force balance is mixed. Near symmetric fields, (S) is infinitesimally
rigid even without force balance (C4; exact mod $p$, not rigorous over $\mathbb Q$). Far from symmetry, (S) without
force balance has local non-Killing solutions, and force balance destroys each of them (C4; exact). Near the axis,
the Garren–Boozer overdetermination goes away for (W) without force balance (Rodríguez, Sengupta, Bhattacharjee
2022) and for anisotropic pressure (Rodríguez, Bhattacharjee 2021). The project's main theorems are about vacuum
fields, $\mathbf J=0$, which is force balance in its most restrictive form.

**(2) Examples without force balance.** No exact example would answer the question in any of the three forms. The
question needs a non-Killing symmetry, compact tori nested about a closed axis, $|\mathbf B|$ varying on the tori,
and $\mathbf u$ tangent to the tori with $\iota$ irrational on a dense set. What exists:

| Example | Form | Nested tori about a closed axis | $\lvert\mathbf B\rvert$ varies on surfaces | No Euclidean symmetry | Exact | Why it is not an answer |
|---|---|---|---|---|---|---|
| Killing $\mathbf u$, any $\psi$, $C$ (Sec. 2.1) | (S), (W); (B) if $C=C(\psi)$ | yes | yes | no | yes | symmetric |
| C4's families P1', P1, P2 (Sec. 2.2) | (S) | no: graphs, helicoids | yes | yes | yes | open surfaces; each line lies on a second invariant surface |
| Sato 2022 (Sec. 2.4) | relaxed (W) | yes | yes | yes | yes | $\iota=0$ (all lines closed); $\mathbf u$ not tangent to the tori |
| Sato, Qu, Pfefferlé, Dewar 2021 (Sec. 2.5) | (W) | local only | yes | yes | yes | no toroidal periodicity |
| Near-axis series (Sec. 2.6) | (W); anisotropic pressure | formally | yes | yes | formal | series, probably divergent |
| Constantin, Drivas, Ginsberg 2021 (Sec. 2.7) | approx. (W) | yes | yes | yes | no | QS only approximate (small force) |

Open without force balance: (S) on a solid torus with a non-Killing $\mathbf u$. This is the question of Burby et al.
(2025); their global theorem covers only a toroidal annulus, and the case with a magnetic axis is left to future
work. Also open: (W) or (B) with $\mathbf u$ tangent to nested tori and irrational $\iota$, exact and non-symmetric.
I found no example, although the count says (W) is underdetermined, so the obstruction would have to be global
(Sec. 3).

## 1. The role of force balance

Notation as in `PROBLEM_STATEMENT.md`: $\mathbf J=\nabla\times\mathbf B$, $B=|\mathbf B|$,
$S=S_{\mathbf u}=\tfrac12(\nabla\mathbf u+\nabla\mathbf u^T)$, $C=\mathbf u\cdot\mathbf B$. Throughout,
$\nabla\cdot\mathbf B=0$.

### 1.1 Three definitions

- **(W)** (weak; `refs/quasisymmetry_conditions.tex` l. 177-182; Constantin, Drivas, Ginsberg, Definition 1,
  `refs/quasisymmetry_small_force.tex` l. 171-182):
  $\nabla\cdot\mathbf u=0$, $\mathbf B\times\mathbf u=\nabla\psi$, $\mathbf u\cdot\nabla B=0$.
- **(S)** (strong; Burby, Kallinikos, MacKay; `refs/admissible_quasisymmetries.tex` l. 81-86):
  $\nabla\cdot\mathbf u=0$, $\nabla\times(\mathbf u\times\mathbf B)=0$,
  $\mathbf J\times\mathbf u+\nabla(\mathbf u\cdot\mathbf B)=0$, that is, $L_{\mathbf u}\mathbf B^\flat=0$. By the
  identity $L_{\mathbf u}\mathbf B^\flat=[\mathbf u,\mathbf B]^\flat+2(S\mathbf B)^\flat$, this is
  $[\mathbf u,\mathbf B]=0$ and $S\mathbf B=0$.
- **(B)** (Boozer/two-term; the user's definition): $B=B(\psi,M\vartheta_B-N\varphi_B)$ in Boozer coordinates. With
  irrational $\iota$ this is equivalent to the two-term form
  $(\mathbf B\times\nabla\psi)\cdot\nabla B=C(\psi)\,\mathbf B\cdot\nabla B$ (`refs/stellarators.tex` l. 4439-4470).

(W) already gives $[\mathbf u,\mathbf B]=0$: from $\nabla\times(\mathbf B\times\mathbf u)=0$ and the two divergences
(`reports/guide.tex` l. 312, step (ii)). (S) implies $\mathbf u\cdot\nabla B=0$
(`refs/admissible_quasisymmetries.tex` l. 243-246), and $\mathbf B\times\mathbf u=\nabla\psi$ locally, so (S)
implies (W) locally. Both (W) and (S) give flux surfaces without any equilibrium assumption
(`refs/quasisymmetry_conditions.tex` l. 184; `refs/quasisymmetry_mathematics.tex` l. 365-367).

Two identities hold for all vector fields $\mathbf u,\mathbf B$ (`reports/guide.tex` l. 314-316; checked here,
Appendix A (1)):

```math
[\mathbf u,\mathbf B]=\nabla C+\mathbf J\times\mathbf u-2S\mathbf B,\qquad
\mathbf u\cdot\nabla B^2=2\,\mathbf B\cdot S\mathbf B+2\,\mathbf B\cdot[\mathbf u,\mathbf B].\tag{I}
```

### 1.2 The user's definition presupposes a tangent current

**Lemma 1 [here].** Under (W), $\ \mathbf B\cdot\nabla C=\mathbf J\cdot\nabla\psi$.

*Proof.* Under (W), $[\mathbf u,\mathbf B]=0$, so by the second identity in (I), $\mathbf B\cdot S\mathbf B=0$. Dot
the first identity with $\mathbf B$: $0=\mathbf B\cdot\nabla C+\mathbf B\cdot(\mathbf J\times\mathbf u)$, and
$\mathbf B\cdot(\mathbf J\times\mathbf u)=\mathbf J\cdot(\mathbf u\times\mathbf B)=-\mathbf J\cdot\nabla\psi$. $\square$

With force balance and $\psi=p$ this is the project's step (iv), $\mathbf B\cdot\nabla C=0$
(`reports/guide.tex` l. 314). Burby, Kallinikos and MacKay prove $C=C(\psi)$ for MHS fields
(`refs/quasisymmetry_mathematics.tex` l. 650-662). Without force balance $C$ varies along field lines exactly when
current crosses the surfaces. One more formula [here]: for $C=C(\psi)$ and
$\mathbf u:=(C\mathbf B+\nabla\psi\times\mathbf B)/B^2$,

```math
\nabla\cdot\mathbf u=-\frac{\mathbf J\cdot\nabla\psi}{B^2}+\frac{2}{B^3}\Big((\mathbf B\times\nabla\psi)\cdot\nabla B-C\,\mathbf B\cdot\nabla B\Big).
```

`reports/guide.tex` l. 323-328 has this formula with the first term absent, because there force balance gives
$\mathbf J\cdot\nabla p=0$.

**Consequence.** On a torus with a dense field line, (B) $\iff$ (W) and $\mathbf J\cdot\nabla\psi=0$. Proof: if
$\mathbf J\cdot\nabla\psi=0$, Lemma 1 makes $C$ constant along the dense line, so $C=C(\psi)$, and
$\mathbf u\cdot\nabla B=0$ is the two-term form. Conversely, the two-term form with $C(\psi)$ and
$\mathbf J\cdot\nabla\psi=0$ gives $\nabla\cdot\mathbf u=0$ by the formula above. Boozer coordinates themselves need
$\mathbf J\cdot\nabla\psi=0$ (`refs/stellarators.tex` l. 2156). So **the part of force balance that the user's
definition needs is $\mathbf J\cdot\nabla\psi=0$.** Rodríguez, Sengupta and Bhattacharjee use "generalized Boozer
coordinates" that need only $\oint\mathbf J\cdot\nabla\psi\,dl/B=0$ along field lines, which (W) guarantees (arXiv
2110.13703, Sec. II).

**Remark (coordinate form of (W) without force balance) [here, elementary].** Let $\mathbf B$ have nested flux tori
with Diophantine $\iota$. Then there are straight-field-line coordinates $(\psi,\theta,\phi)$ whose Jacobian is
constant on each torus. Start from any straight-field-line coordinates and shift the angles by
$\iota\nu,\nu$; the change of Jacobian is a magnetic differential equation for $\nu$ with zero-mean right-hand side.
These coordinates are unique up to shifts. Their coordinate fields are divergence-free, tangent to the tori, and
commute with $\mathbf B$. (W) holds iff $B=F(\psi,M\theta-N\phi)$ in them: take
$\mathbf u=N\partial_\theta+M\partial_\phi$, which gives $\mathbf B\times\mathbf u=(\iota M-N)\nabla\psi$; conversely,
on a Diophantine torus every field commuting with $\mathbf B$ has constant coefficients. Under force balance these are
Hamada coordinates, and the statement is Burby, Kallinikos and MacKay's (`refs/quasisymmetry_mathematics.tex`
l. 713). So without force balance (W) still has a coordinate form, but in these Jacobian-flux-function coordinates,
not in Boozer coordinates.

### 1.3 Force balance turns (W) into (S) $\cap$ (B): the current decomposition

Assume (W) on tori with dense field lines, $C\ne0$, and $\mathbf J\cdot\nabla\psi=0$, i.e. (B). Then $\mathbf J$ is
tangent to the tori, which $\mathbf u$ and $\mathbf B$ span, so

```math
\mathbf J=a\,\mathbf u-D\,\mathbf B
```

for functions $a$, $D$. With $\psi=p$ and force balance, the problem's "one system" is the case $a\equiv-1$,
$D=D(p)$ (`PROBLEM_STATEMENT.md`, Equations). In general [here]:

1. $\nabla\cdot\mathbf J=0\iff\mathbf u\cdot\nabla a=\mathbf B\cdot\nabla D$.
2. $2S\mathbf B=(C'-D)\nabla\psi$: the first identity in (I) with $[\mathbf u,\mathbf B]=0$ and
   $\mathbf J\times\mathbf u=-D\,\mathbf B\times\mathbf u=-D\nabla\psi$. This generalises C4's L1
   (`swarm/C4/lemmas.md`).
3. Rescaling $\tilde{\mathbf u}=k(\psi)\mathbf u$ keeps (W) and gives $2\tilde S\mathbf B=[k(C'-D)+k'C]\nabla\psi$.
   So **(S) holds for some rescaling iff $D$ is a flux function, iff $\mathbf u\cdot\nabla a=0$.** This is C4's L2.
4. $\mathbf J\times\mathbf B=a\,\mathbf u\times\mathbf B=-a\nabla\psi$. So **force balance holds iff $a$ is a flux
   function** ($a=-p'(\psi)$). This is Burby, Kallinikos and MacKay's $\mathbf J=-p'\mathbf u-C'\mathbf B$
   (`refs/quasisymmetry_mathematics.tex` l. 667-683).

So on tori with dense lines and $C\ne0$ ($C=0$, class (a), needs C4's L6 instead):

| Level | Conditions beyond (W) |
|---|---|
| (W) | none |
| (B) | $\mathbf J\cdot\nabla\psi=0$ |
| (B) $\cap$ (S) (after rescaling $\mathbf u$) | $\mathbf J\cdot\nabla\psi=0$, $\ \mathbf u\cdot\nabla a=0$ |
| (B) and force balance = the problem | $\mathbf J\cdot\nabla\psi=0$, $\ \mathbf u\cdot\nabla a=0$, $\ \mathbf B\cdot\nabla a=0$ |

Force balance with $\nabla p\ne0$ gives all three, so under force balance (W) $=$ (B) $=$ (S). Constantin, Drivas
and Ginsberg note that for unforced toroidal fields (S) and (W) agree (`refs/quasisymmetry_small_force.tex` l. 208);
Burby et al. prove both directions for MHS fields with $p=p(\psi)$: (S) gives the Boozer and Hamada forms (l. 642),
and the Boozer or Hamada form with dense irrational surfaces gives (S) (`refs/quasisymmetry_mathematics.tex`
l. 802-850).

Without force balance the levels are distinct, and neither (B) nor (S) implies the other. (S) does not imply
$\mathbf J\cdot\nabla\psi=0$: under (S), $\nabla C=-\mathbf J\times\mathbf u$, so $C$ is $\mathbf u$-invariant but
$\mathbf B\cdot\nabla C=\mathbf J\cdot\nabla\psi$ can be non-zero. C4's family P1' has
$\mathbf B\cdot\nabla C=\mathbf J\cdot\nabla\tilde\psi=k^2\Gamma''$, where $\tilde\psi=-\int k\,d\psi$ is the label
with $\mathbf B\times\mathbf u=\nabla\tilde\psi$ (Appendix A (2)). That example has no dense lines;
whether (S) forces $\mathbf J\cdot\nabla\psi=0$ on tori with dense lines I have not settled. (B) does not imply (S),
because nothing in (B) makes $D$ a flux function.

In vacuum ($\mathbf J=0$), $a=D=0$, all three conditions hold trivially, and the normalisation $C\equiv1$ gives the
project's system $\mathcal E$: $\nabla\cdot\mathbf u=0$, $S\mathbf B=0$, $\mathbf u\cdot\mathbf B=1$
(`reports/guide.tex` l. 482).

### 1.4 Counting: where the overdetermination sits

Use the Lagrangian form (C4's L3; C6's normal form, `reports/quasisymmetry.tex` l. 288-295). Under (W), the commuting
fields $\mathbf u$, $\mathbf B$ and the label $\psi$ give local coordinates $(\psi,s,t)$ with
$\mathbf x_s=\mathbf u$, $\mathbf x_t=\mathbf B$. Conversely, any map $\mathbf x(\psi,s,t)$ with Jacobian $-1$ gives
divergence-free $\mathbf u$, $\mathbf B$ with $\mathbf B\times\mathbf u=\nabla\psi$ (dual relations). The unknown is
$\mathbf x$: three functions of three variables. With $g_{ij}=\mathbf x_i\cdot\mathbf x_j$
($g_{tt}=B^2$, $g_{ts}=C$, and $\mathbf J\cdot\nabla\psi\propto\partial_sg_{tt}-\partial_tg_{ts}$):

| System | Equations on $\mathbf x$ (functions of 3 variables) | Count |
|---|---|---|
| (W) | $\det=-1$, $\ \partial_sg_{tt}=0$ | 2 for 3: underdetermined by 1 |
| (B) | add $g_{ts}=C(\psi)$ | 3 for 3 |
| (S) | $\det=-1$, $\ \partial_s g_{tt}=\partial_s g_{ts}=\partial_s g_{t\psi}=0$ | 4 for 3: over by 1 (the count of Burby et al. on $\mathbf u$: $\operatorname{tr}S$, $\det S$, two components of $[\mathbf e_3,\mathbf u]$) |
| (S) $\cap$ (B) | (S) and $\partial_t g_{ts}=0$ (two variables) | 4 for 3 |
| problem | add: $\lambda=\partial_tg_{t\psi}-\partial_\psi g_{tt}$, a function of $(\psi,t)$, is a function of $\psi$ (two variables) | 4 for 3 |

The last row agrees with `PROBLEM_STATEMENT.md`: "five first-order equations for the four unknowns
$(\mathbf B,p)$" is also overdetermined by one. These are formal counts. Functions of fewer variables, compatibility conditions and global constraints are ignored,
and only a prolongation analysis decides solvability. Under these caveats, the count says:

- Force balance, once (S) and $\mathbf J\cdot\nabla\psi=0$ hold, is a condition on two-variable data. This is C4's
  L2 (`swarm/C4/lemmas.md`): then $\mathbf J=\lambda\tilde{\mathbf u}-\tilde C'\mathbf B$ with $\lambda$
  $\tilde{\mathbf u}$-invariant, and force balance is the single extra scalar condition $\mathbf B\cdot\nabla\lambda=0$.
- The cost of force balance is that it forces (S) and $\mathbf J\cdot\nabla\psi=0$. Without it, the user's question
  splits into a balanced problem (B) and an overdetermined problem (S).

### 1.5 Where the project's results use force balance

- **The one system and its normal form.** The one system, the identities (`reports/guide.tex` l. 336-341), the
  normalised field $\mathbf v$ with $S_{\mathbf v}\mathbf B=0$, and C6's normal form (the problem as flatness of a
  metric with two free entries) all assume force balance. The jet analysis ((AX), stages, $\mathcal U$) is done on
  these systems, mostly in vacuum.
- **Axis.** Isodynamic fields are excluded near a regular axis because force balance gives
  $\nabla_\perp B=B\vec\kappa$ there (`reports/guide.tex` l. 494). Resonant quasisymmetry ($B$ constant along closed
  lines) is isodynamic when $\nabla p\ne0$, via $P=p+B^2/2$ (C3; `reports/quasisymmetry.tex` l. 306-310).
  Quasi-poloidal symmetry fails near the axis because $p'=0$ there (`refs/stellarators.tex` l. 4407).
- **Closed lines.** Force balance makes $C$ and $D$ flux functions only on surfaces with a dense line; on
  closed-line surfaces they may vary from line to line (class (c), `reports/guide.tex` l. 500).
- **Near symmetry.** The project's rigidity theorems (P1's Theorem A; X15, X18, X25) assume force balance. C4's R1
  found that (S) without force balance is already infinitesimally rigid at generic Killing seeds: the formal
  solutions of $\nabla\cdot\mathbf v=0$, $S_{\mathbf v}\mathbf b=0$ have the dimension of the Killing fields, 6, for
  jet orders $K=1,\dots,6$ (prolongation order $N=8$; exact mod two primes; not rigorous over $\mathbb Q$;
  `swarm/C4/NOTES.md`). The exception is the poloidal seed $C=0$. So near symmetry the
  rigidity looks like a property of (S), not of force balance.
- **Far from symmetry.** (S) without force balance has local non-Killing solutions (Sec. 2.2), and force balance
  destroys each of them. The "Killing shear" construction behind them preserves force balance, but every seed it
  admits is vacuum or has straight field lines (C4, D3).
- **Near the axis.** Garren and Boozer's overdetermination at third order is for quasisymmetric equilibria with
  isotropic pressure, where (W) $=$ (B) $=$ (S) (`refs/near_axis_quasisymmetry.tex` l. 111). (W) without force
  balance can be solved to all orders (Rodríguez, Sengupta, Bhattacharjee 2022), and so can (W) with anisotropic
  pressure (Rodríguez, Bhattacharjee 2021; pyAQSC, Fu et al. 2025). Both are formal series.
- **Hidden symmetry.** Every non-degenerate equilibrium with $\nabla p\ne0$ has a volume-preserving circle action
  commuting with $\mathbf B$ and $\mathbf J$ (`refs/generalized_grad_shafranov.tex` l. 326). Quasisymmetry asks that
  one such action also preserve $B$. Without force balance, divergence-free fields tangent to the tori and commuting
  with $\mathbf B$ still exist (the coordinate fields of the Remark in Sec. 1.2), but they need not commute with
  $\mathbf J$.

### 1.6 Physical meaning, briefly

Boozer defined quasisymmetry for MHS equilibria. Guiding-centre confinement needs only (W) to first order in the
gyroradius (`refs/quasisymmetry_conditions.tex` l. 262-268), and (S) for an exact symmetry of the truncated
guiding-centre Lagrangian (`refs/admissible_quasisymmetries.tex` l. 88). Force balance constrains the plasma
(its current must be in equilibrium with the field), not the particle orbits. Burby et al. note that ideal MHS is
probably not the right model at small scales (Grad's conjecture; `refs/admissible_quasisymmetries.tex` l. 88).

Neither ingredient is rigid by itself. Exact non-symmetric toroidal MHS equilibria exist ([proj] fact 8c2d990e;
`refs/grad_conjecture_counterexamples.tex`), and (S) alone has non-symmetric local solutions. The question is about
their combination on nested tori.

## 2. Examples without force balance

### 2.1 Killing symmetry, arbitrary flux function [pub]

If $\mathbf u$ is Killing, every $\mathbf B=(\mathbf u\times\nabla\psi+C\mathbf u)/|\mathbf u|^2$ with
$\mathbf u$-invariant $\psi$ and $C$ satisfies (S) (`refs/admissible_quasisymmetries.tex` l. 126-165, Lemma 2). For
$\mathbf u=R\,\mathbf e_\phi$ and any $\psi(R,Z)$ with nested level sets this is an axisymmetric field on nested tori
with $B$ varying on them. It satisfies (W), and (B) when $C=C(\psi)$. Force balance cuts this down to solutions of the
Grad–Shafranov equation. Dropping it frees $\psi$ entirely, but the field stays symmetric, so it fails condition 4.

### 2.2 Local non-Killing strong quasisymmetry (C4) [proj: exact, refereed by P1; rerun 2026-11-30]

`swarm/C4/verify_families.py` (rerun here: "strong-QS identities all zero: True" and $S_{\mathbf u}\ne0$ for all
three):

- **P1'**: $\chi=x-\Gamma(y)$, $\psi=z-f(\chi)$, $\mathbf B=k(\psi)(\Gamma'(y),1,0)$, $\mathbf u=(1,0,f'(\chi))$.
- **P1**: $\chi=\Phi(r)-\theta$, $\psi=z-f(\chi)$, $\mathbf B=k(\psi)\,\hat z\times\nabla\chi$,
  $\mathbf u=(-y,x,-f'(\chi))$.
- **P2**: $\eta=z-\Lambda(r)$, $\psi=\theta-K(\eta)$, $\mathbf B=F(\psi)(\mathbf e_r+\Lambda'(r)\hat z)/r$,
  $\mathbf u=\hat z+K'(\eta)(-y,x,0)$.

Each has $\nabla\cdot\mathbf B=\nabla\cdot\mathbf u=0$, $[\mathbf u,\mathbf B]=0$, $S_{\mathbf u}\mathbf B=0$,
$S_{\mathbf u}\ne0$, $B$ varying on the surfaces, no Euclidean symmetry of $\mathbf B$ for generic data, and free
functions. So non-Killing admissible $\mathbf u$ in the sense of Burby et al. exist locally, which answers their
local question (`refs/admissible_quasisymmetries.tex` l. 442-443).

None is toroidal. The surfaces are graphs or helicoids, $\mathbf J\cdot\mathbf B=0$, and every field line also lies
on a second invariant surface ($\chi=$ const, resp. $\theta,\eta=$ const), so no line is dense in its surface. $C$
is not a flux function in general (P1': $C=k\Gamma'(y)$; P2: $C=F\Lambda'/r$), so these are (S) but not (B).

Force balance destroys each family. P1' has $(\mathbf J\times\mathbf B)\times\nabla\psi=-k^2\Gamma''(\Gamma',1,0)$,
so straight lines (rerun). P1 needs $\chi$ harmonic with $|\nabla\chi|$ a flux function, which leaves a uniform
direction. P2 needs $\Lambda'=cr$ and then vacuum (by hand, `swarm/C4/NOTES.md`).

### 2.3 Contrast: non-Killing $\mathbf u$ with force balance [proj]

The helicoid vacuum fields
$\mathbf B=c_\phi\mathbf e_\phi/R+c_Z\mathbf e_Z$ have non-Killing witnesses
$\mathbf u=\alpha(R)\partial_\phi+\beta(R)\partial_Z$ (`reports/guide.tex` l. 1272-1280). X4's Lemma E
(`swarm/X4/force_balance.md` l. 31) gives an exact equilibrium of class (b) with a non-Killing symmetry field. In
both, $\mathbf B$ itself is symmetric (translation-invariant), the surfaces are not compact, and the field lies on
the rank-one stratum. With force balance, "non-Killing $\mathbf u$" has so far only come with a symmetric
$\mathbf B$; without force balance (P1', P1, P2) $\mathbf B$ itself has no symmetry.

### 2.4 Sato 2022: toroidal, but closed lines and a non-tangent $\mathbf u$ [pub; checked here]

N. Sato, *Existence of weakly quasisymmetric magnetic fields without rotational transform in asymmetric toroidal
domains*, Sci. Rep. 12, 11322 (2022); arXiv 2204.09241. Example: $\eta=m\phi+z/r$,

```math
\mathbf B=\nabla(z-\varepsilon\sin\eta)\times\nabla\log r,\qquad
\Psi=\tfrac12\big[(r-r_0)^2+E\,(z-\varepsilon\sin\eta)^2\big],\qquad \mathbf u=r\,(m\,\mathbf e_z-\mathbf e_\phi).
```

Sato's claims: for small $\varepsilon$ the level sets of $\Psi$ are nested tori about a closed axis, the solid torus
and the field have no Euclidean symmetry, and the field is smooth away from $r=0$. $B^2$ is a function of
$(r,\eta)$. Checked here (Appendix A (3)): $\nabla\cdot\mathbf B=\nabla\cdot\mathbf u=0$,
$\mathbf B\times\mathbf u=m\nabla r$, $\mathbf u\cdot\nabla B^2=0$,
$\mathbf B\cdot\nabla\Psi=\mathbf B\cdot\nabla r=0$, $\nabla\times(\mathbf J\times\mathbf B)\ne0$ (no isotropic
equilibrium).

Why it does not count, even for (W):

- $\mathbf B$ has two independent first integrals, $r$ and $z-\varepsilon\sin\eta$, so every field line is closed
  and $\iota=0$. On closed-line surfaces the definitions split even with force balance (`PROBLEM_STATEMENT.md`).
- The flux in $\mathbf B\times\mathbf u=\nabla\zeta$ is $\zeta=mr$, not the toroidal label $\Psi$. $\mathbf u$ is
  tangent to the cylinders $r=$ const and not to the tori: $\mathbf u\cdot\nabla\Psi=Emr\,(z-\varepsilon\sin\eta)$
  (Appendix A (3)). Its orbits are helices that leave the domain. Sato says so himself: the quasisymmetry direction
  is not tangential to the boundary.
- Sato places the fields in anisotropic MHD with $P_\perp=P_0-B^2/2$, $P_\parallel=P_0+B^2/2$. That choice satisfies
  $\nabla\cdot\Pi=\mathbf J\times\mathbf B$ for every divergence-free $\mathbf B$ (Appendix A (4)): it is the
  firehose-marginal case $P_\parallel-P_\perp=B^2$, and it constrains nothing.

Sato lists as open whether a non-zero rotational transform, or zero current, is compatible with weak
quasisymmetry.

### 2.5 Sato, Qu, Pfefferlé, Dewar 2021: local solutions [pub]

*Quasisymmetric magnetic fields in asymmetric toroidal domains*, Phys. Plasmas 28, 112507 (2021); arXiv 2108.01818.
Where flux surfaces and surfaces of constant $B$ are transverse, the system for (W) reduces to one degenerate
nonlinear second-order PDE with assigned initial data. Smooth local solutions are constructed; they lack toroidal
periodicity. The authors name the obstruction as topological: local solutions do not extend globally. This agrees
with the count in Sec. 1.4.

### 2.6 Formal near-axis solutions [pub]

- Rodríguez, Sengupta, Bhattacharjee, *Weakly quasisymmetric near-axis solutions to all orders*, Phys. Plasmas 29,
  012507 (2022); arXiv 2110.13703. The equations of (W) are solved to any order in the distance from the axis,
  without force balance and in generalized Boozer coordinates. Solutions need the current or $\iota$ profile to be
  chosen appropriately. The authors state that convergence is not proved and the series is likely divergent but
  asymptotic.
- Rodríguez, Bhattacharjee, *Solving the problem of overdetermination of quasisymmetric equilibrium solutions by
  near-axis expansions*, I and II, Phys. Plasmas 28, 012508 and 012509 (2021); arXiv 2008.04715, 2008.12580. With
  anisotropic pressure the Garren–Boozer overdetermination can be avoided. Fu, Rodríguez, Conlin, Bhattacharjee
  (arXiv 2505.20475, pyAQSC) solve the anisotropic expansion to any order and recall that isotropic pressure is
  overdetermined at third order.

### 2.7 Approximate, or exact for another metric [pub]

- Constantin, Drivas, Ginsberg 2021 (`refs/quasisymmetry_small_force.tex` l. 471-485). Smooth non-symmetric fields
  on toroidal domains near axisymmetry, with nested tori, exact $\mathbf B\times\xi=\nabla\psi$ and
  $\nabla\cdot\mathbf B=0$. Force balance holds up to a force bounded by the distance of $\xi$ from Killing. The
  symmetry of $B$ is only approximate (l. 561-568). Exact quasisymmetry in a volume is left open (l. 584-588).
- The same fields are exact symmetric MHS solutions for a metric $g$ in which $\xi$ is Killing ("designer metrics",
  l. 530-556; Cardona, Duignan, Perrella, arXiv 2312.14368, for non-symmetric MHS with non-flat metrics). They are
  exact for $g$ but not Euclidean-quasisymmetric.
- Optimised fields (precise QA and QH; DESC) are approximate in both senses (`reports/quasisymmetry.tex`
  l. 136-150).

### 2.8 The project's searches without force balance [proj: numerical]

C4's R4 (`swarm/C4/dp_strong.py`) enumerated doubly periodic finite-Fourier maps ($|j|,|k|\le2$, 799 mode subsets,
Taylor degree 2 in $r$) for (S) on a toroidal shell without force balance. All 984 converged solutions were Killing.
The variant with $C$ not a flux function stopped after 71 subsets, with all 53 converged solutions Killing. Together
with R1 (Sec. 1.5), no non-Killing toroidal (S) field turned up, with or without force balance
(`swarm/C4/NOTES.md`, final summary).

## 3. What is open, and what it would tell the project

- **(S) on nested tori without force balance.** Open. Burby et al. prove necessary conditions on $\mathbf u$,
  local sufficiency, and a global characterisation on a toroidal annulus. With a magnetic axis,
  $\mathbf u\parallel\mathbf B$ on the axis and their Theorem 3 does not apply; they leave this to future work
  (`refs/admissible_quasisymmetries.tex` l. 480). A proof that (S) on nested tori about a closed axis forces a
  Killing $\mathbf u$ would show that force balance enters the user's question only by forcing (S) (Sec. 1.3). It
  would also settle the user's question for $C\ne0$ on tori with dense lines, since force balance gives (S) there
  and a Killing $\tilde{\mathbf u}$ commuting with $\mathbf B$ is a Euclidean symmetry of $\mathbf B$. The
  project's vacuum and near-symmetry machinery is a natural tool, since system $\mathcal E$ is (S) with
  $\mathbf u\cdot\mathbf B=1$ and $\mathbf J=0$.
- **(B) or (W) with $\mathbf u$ tangent to nested tori and irrational $\iota$, without force balance.** I found no
  exact non-symmetric example. (W) is underdetermined in the count, local solutions exist (Sec. 2.5), and formal
  near-axis solutions exist to all orders (Sec. 2.6), so any obstruction is global. An explicit example would not
  answer the user's question. It would show that the rigidity, if any, needs (S) or force balance, not
  quasisymmetry of $B$ alone.
- **Whether (S) forces $\mathbf J\cdot\nabla\psi=0$ on tori with dense lines** (Sec. 1.3). Not settled here.

## Appendix A. Symbolic checks

`rounds/R13/force_balance_checks.py` (sympy), run with `swarm/sw run ORCH`:

```
(1) [u,B] = grad(u.B) + J x u - 2 S B : True
    u.grad|B|^2 = 2 B.S.B + 2 B.[u,B]  : True
(2) P1': B x u + k(psi) grad psi = 0 : True
    B.grad C - J.grad psit = 0 (grad psit = -k grad psi) : True
    B.grad C = k(z - f(x - Gam(y)))**2*Derivative(Gam(y), (y, 2))
(3) Sato: B = Matrix([[0, (-epsilon*cos(m*phi + z/r) + r)/r**2, epsilon*m*cos(m*phi + z/r)/r**2]])
    |B|^2 = (epsilon**2*m**2*cos(m*phi + z/r)**2 + epsilon**2*cos(m*phi + z/r)**2 - 2*epsilon*r*cos(m*phi + z/r) + r**2)/r**4
    div B = 0 ; div u = 0
    B x u - m grad r = Matrix([[0, 0, 0]])
    u.grad|B|^2 = 0
    B.grad Psi = 0 ; B.grad r = 0
    u.grad Psi = E*m*r*(-epsilon*sin(m*phi + z/r) + z)
    curl(J x B) at (r,phi,z) = (3/2,1/3,1/5), eps = 1/10, m = 2: [-0.0917474, -0.174056, -0.0230950]
(4) div Pi = J x B for B = curl A, P_par - P_perp = B^2: True
```

Components in (3) are in the frame $(\mathbf e_r,\mathbf e_\phi,\mathbf e_z)$. A non-zero
$\nabla\times(\mathbf J\times\mathbf B)$ at one point shows that $\mathbf J\times\mathbf B$ is not a gradient.

Also rerun: `swarm/C4/verify_families.py`. P1', P1 and P2 print "strong-QS identities all zero: True" and
"S_u != 0 (non-Killing): True". For P1', $(\mathbf J\times\mathbf B)\times\nabla\psi=
-k^2\Gamma''(\Gamma',1,0)$. For P2, $C=F(\psi)\Lambda'(r)/r$.

## Sources

In `refs/`: `quasisymmetry_conditions.tex` (Rodríguez, Helander, Bhattacharjee 2020), `quasisymmetry_mathematics.tex`
(Burby, Kallinikos, MacKay 2020), `admissible_quasisymmetries.tex` (Burby, Kallinikos, MacKay, Perrella, Pfefferlé
2025), `quasisymmetry_small_force.tex` (Constantin, Drivas, Ginsberg 2021), `generalized_grad_shafranov.tex`,
`near_axis_quasisymmetry.tex`, `stellarators.tex`. Project: `reports/guide.tex`, `reports/quasisymmetry.tex`,
`swarm/C4/` (NOTES.md, lemmas.md, verify_families.py), `swarm/X4/force_balance.md`. Web, read 2026-11-30:

- Sato 2022: https://arxiv.org/abs/2204.09241 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9256717/
- Sato, Qu, Pfefferlé, Dewar 2021: https://arxiv.org/abs/2108.01818
- Rodríguez, Sengupta, Bhattacharjee 2022: https://arxiv.org/abs/2110.13703
- Rodríguez, Bhattacharjee 2021: https://arxiv.org/abs/2008.04715 , https://arxiv.org/abs/2008.12580
- Fu, Rodríguez, Conlin, Bhattacharjee 2025 (pyAQSC): https://arxiv.org/abs/2505.20475
- Cardona, Duignan, Perrella 2023: arXiv 2312.14368 (cited in `refs/admissible_quasisymmetries.tex`; not read)
