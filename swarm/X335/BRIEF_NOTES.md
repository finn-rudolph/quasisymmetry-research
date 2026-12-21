# X335 — brief notes

**Closest earlier work.**

- **X167** ([result](../X167/result.md), [review](../X167/REVIEW.md), fact `5a842a33`, ACCEPTED). A smooth filling, rotational up to and including a joining torus, then non-rotational. On the [waveform](../X167/waveform.md) branch, every sufficiently close exterior torus is non-QS. After cutting the boundary there, X167 is already an example of the requested kind. It is an existence proof by convergent analytic estimates and has no formula. X167 also supplies three accepted necessary conditions at the join, listed in the brief.
- **Landreman and Issan et al.** Explicit, analytic, globally non-symmetric families with no core. X145 shows every regular torus in them is non-QS (fact `a8cbc327`).
- **Salat–Kaiser** (cited in [GLT](../../refs/grad_conjecture_counterexamples.tex), l. 408). Exact equilibria with free functions along a straight axis, in an infinite cylinder only. They are elliptic linear flows in planes $z=\text{const}$ with $\det S(z)$ constant.
- **M186/M181.** Smooth flat perturbations of an isodynamic shell (fact `314b5ac2`). They are rotational, so not relevant here.

**What is new.** Only the closed form. Mathematically, X167 already settles existence, so success would not change any answer in OPEN_QUESTIONS. Its value is an explicit, refereeable statement of sharpness for the rigidity theorem.

## First test

I tested Landreman's explicit mechanism, the most natural closed-form route, for compatibility with an axisymmetric core. The test was a written argument plus exact sympy: [script](brief/landreman_rigidity.py), [output](brief/landreman_rigidity.txt), all checks PASS, sha256 `83bc4696…2aec`. Command from the repository root:
`PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 swarm/sw run X335 swarm/X335/brief/landreman_rigidity.py`.

**Claim (internally checked).** Fix the Euler potential $Q=R^2/2+2z^2$ of Landreman's $\iota=2$ family. Let $\mathbf B$ be a smooth divergence-free field with $\mathbf B\cdot\nabla\mathbf B=-\nabla Q$ on a connected region. Suppose it agrees with the axisymmetric seed on an open set, and its line family is nondegenerate (below). Then $\mathbf B$ belongs to the axisymmetric family $F^2=\beta R^2-R^4-4z^2$, $F=RB_\phi$, everywhere. Constant linear maps $\operatorname{diag}(M,\kappa)$ commute with $\operatorname{Hess}Q$. So the same holds for Landreman's stretched seeds with their transformed quadric.

The argument:

1. **The lines are oscillator orbits.** In magnetic time the lines are $x=\operatorname{Re}(a_1e^{it})$, $y=\operatorname{Re}(a_2e^{it})$, $z=\operatorname{Re}(ge^{2it})$. Write $V=(a_1,a_2,g)$ as a function of two line labels.
2. **The fourth Fourier mode.** Divergence-free means the line Jacobian $\det(\partial_1r,\partial_2r,\partial_tr)$ is independent of $t$. Its $e^{4it}$ coefficient is $(i/8)\det_{\mathbb C}[\partial_1V,\partial_2V,EV]$ with $E=\operatorname{diag}(1,1,2)$ (check 2). It must vanish.
3. **A complex surface.** In the nondegenerate case, where $\partial_1V,\partial_2V,EV,iEV$ are real-independent, this means the $\mathbb C^*$-saturation of the family is a complex surface.
4. **The identity theorem.** The seed lies on the quadric $P=a_1^2+a_2^2+4ig=0$ (check 1). So $P$ vanishes on the whole connected saturation by the identity theorem.
5. **One unknown.** On $P=0$ the flow has $B_R=2z/R$, $B_\phi=F/R$ and $B_z=(4z^2+F^2-R^4)/(2R^2)$ with one unknown $F$. Force balance and divergence reduce exactly to (I) $\mathbf B\cdot\nabla F=0$ and (II) $F_\phi+FF_z+4z=0$ (check 3).
6. **Characteristics of (I).** Substituting (II) into (I) leaves an equation whose characteristics have the first integrals $F/R^2$ and $(F^2+R^4+4z^2)/R^2$ (check 4).
7. **Only the axisymmetric family survives.** Write the general solution as $(F^2+R^4+4z^2)/R^2=G(F/R^2,\phi)$. Then (II) becomes $R^2G_\phi=4zG_t$ (check 5). On a level curve of $F/R^2$ at fixed $\phi$, the ratio $z/R^2$ is not constant, so $G_t=G_\phi=0$. The branch $F/R^2=h(\phi)$ contradicts (II). Hence $G=\beta$, which is axisymmetric.

**Scope.**

- Only for this $Q$, and with a nondegenerate saturation.
- Other axisymmetric seeds of the same $Q$, on quadrics $a^Ta+cg=0$ with other phases of $c$, were not treated. Neither were non-quadratic $Q$.
- What it shows: making $\epsilon$ in Landreman's or Issan's families depend flatly on the label cannot work while $Q$ is kept. A closed-form route must make $Q$ (equivalently $p+|\mathbf B|^2/2$) itself non-analytic across the join, or use another mechanism.

**General lesson, heuristic.** Explicit constructions tend to come from integrable or holomorphic structure, which is rigid under unique continuation from the core. Flexibility at a flux torus comes from the characteristic direction. X167's departure needs a degenerate scalar coefficient: a cubic zero of $D$, with real exponential rates in the label. That suggests the free data must enter as functions of the label at a degenerate join, and an explicit solution would need the nonlinear coupling of harmonics to close.

I did not test the other ideas I considered. They are only pointers for the lane:

- an exterior band of closed lines with an explicit magnetic-time embedding and a single-harmonic exact solution;
- Lortz-type plane-symmetric closed-line constructions, where symmetry kills the closed-line solvability condition;
- a non-quadratic $Q$, designed together with the line family.

## Assessment

**Likely failure point.**

- Explicit formulas are usually analytic on open sets. The example must be non-analytic exactly at the join.
- At the join it must meet three necessary conditions: local shear vanishing somewhere, no vacuum or constant-$\lambda$ collar, and no azimuthal join into closed lines.
- The one known working mechanism (X167) solves a nonlinear evolution that is elliptic in the label, through a degeneracy, by series.
- I expect the lane either to find a special structure in which that nonlinearity closes or to end with a list of rigid mechanisms. My estimate of full success is low (roughly one in five).

**Recommendation.** Launch: the user gave the go for 7 h, and even failure yields documented obstructions. It does not serve the round's aim (Lean formalization) directly. It serves the paper: an explicit sharpness example for `thm:main`.

**Changes against the problem as given.**

1. I added $\mathbf B\ne0$, the setting of X167 and M180, because the QS notion on exterior tori needs it.
2. "Nested flux surfaces throughout" is the user's later addition. It is now condition 2.
3. I defined "closed form" (flat functions, piecewise gluing and explicit implicit equations allowed; no series and no IFT).
4. I defined "not QS outside" as every exterior torus, Boozer form, any helicity, with isodynamic tori counting as QS.
5. Per the user's clarification, the route is left open and X167 is cited only as prior work.
