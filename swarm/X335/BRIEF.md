# X335 — A closed-form smooth equilibrium that is axisymmetric only on a core

## The problem

Find an explicit $\mathbf B,\ p$ and flux label $\psi$ on a Euclidean solid torus $U\subset\mathbb R^3$ with:

1. **Equilibrium.** $\mathbf B,p\in C^\infty(U)$, $\operatorname{div}\mathbf B=0$, $(\nabla\times\mathbf B)\times\mathbf B=\nabla p$, and $\mathbf B\ne0$ on $U$. The last condition is the setting of [M180](../M180/BRIEF.md#the-problem) and X167. If your construction only achieves $\mathbf B\ne0$ off the axis, say so.
2. **Nested flux surfaces on the whole domain.** $\psi\in C^\infty(U)$ has $\mathbf B\cdot\nabla\psi=0$. Its levels are compact embedded tori, nested around one closed magnetic axis $\Gamma$, filling $U\setminus\Gamma$, with $\nabla\psi\ne0$ off $\Gamma$. The pressure $p$ is constant on each torus. This holds on the core and the exterior alike.
3. **Axisymmetric core.** For some $\psi_1$, on the solid core $U_1=\{\psi<\psi_1\}$ the field is invariant under every rotation about one line $\ell$, and so are the tori there. The core may be vacuum, $\mathbf B=C\nabla\phi$, as in X167, or carry pressure.
4. **Not axisymmetric.** No rotation group preserves $\mathbf B$ on $U$. Also state whether any continuous Euclidean symmetry survives (`killing_defect` together with a proof).
5. **Not quasisymmetric outside.** No torus $\{\psi=c\}$ with $c>\psi_1$ is quasisymmetric in the Boozer sense of [PROBLEM_STATEMENT.md](../../PROBLEM_STATEMENT.md#goal), for any helicity $(M,N)$. A torus with constant $|\mathbf B|$, or with $|\mathbf B|$ constant along every closed line, counts as QS. If you prove this only on part of the exterior, say exactly which tori it covers.
6. **Closed form.** Formulas built from elementary functions and a fixed smooth flat function such as $e^{-1/x}$ (extended by $0$). Piecewise definitions glued to infinite order are fine, and so are quantities defined implicitly by explicit equations with a unique root, as in Landreman's coordinate maps. An explicit coordinate map $\mathbf x(q)$ with $\mathbf B$ a multiple of $\partial\mathbf x/\partial q_k$ also counts. Finitely many one-variable quadratures of explicit integrands are acceptable if you flag them. Series, implicit-function or fixed-point constructions and unsolved ODEs or PDEs do not count.

Any example meeting 1–6 counts, whatever its mechanism. It need not resemble X167. Nonconstant pressure on the exterior would make it more interesting, but it is not required.

## What is known

- **The smooth example exists, but not in closed form.** See X167, [result](../X167/result.md) and [review](../X167/REVIEW.md#L5), fact `5a842a33`. It has a vacuum azimuthal core, then a sheared QA shell. It leaves the rotation with infinite-order contact on a pressure torus inside a band of closed lines with constant rational transform. On the branch of [waveform](../X167/waveform.md) (REVIEW verdict 7), every regular torus up to and including the joining torus is QA, and every sufficiently close exterior torus fails QS for every helicity. Cutting the outer boundary there gives an example of exactly the requested kind. Existence there is proved by convergent analytic estimates on a degenerate scalar equation, where the coefficient $D$ has a cubic zero at the join ([closed §§1–3](../X167/closed.md), [rates](../X167/rates.md), [all_modes](../X167/all_modes.md)). It has no formula.
- **The example must be non-analytic.** For a real-analytic field, an angular QS shell forces one rotation throughout the connected filling ([M180 REVIEW](../M180/REVIEW.md#L5), verdict A). So a flat function, or a gluing to infinite order, must occur at the joining torus or accumulate there.
- **Necessary conditions at the joining torus $S_0$.** These are accepted results from X167.
  - A rotation continues across any torus on which the local shear $c=\Omega(N,\mathbf B,[N,\mathbf B])$, $N=\nabla s/|\nabla s|^2$, has no zero, for any pressure. So $c$ must vanish somewhere on $S_0$ ([continuation Theorem 1](../X167/continuation.md#1-statements-and-geometry), REVIEW verdict 9).
  - Constant pressure beyond the join with a finite-order transform departure and $\lambda'=O(s^{n-2})$ also continues the rotation ([ends Theorem 2](../X167/ends.md#L7)).
  - An azimuthal joining field, $\mathbf B\parallel\partial_\phi$ on $S_0$, followed by closed lines throughout the exterior forces $\mathbf B=C\nabla\phi$ there ([ends Theorem 3](../X167/ends.md#L47), REVIEW verdict 10).
- **Vacuum and Beltrami fields are rigid next to the core.** The region just outside the core cannot be vacuum, or Beltrami with constant $\lambda$. Those fields satisfy an elliptic system with rotation-invariant coefficients. A rotated copy has the same Cauchy data on the rotational torus $S_0$, so by unique continuation it is the same field. Departure at a flux torus is possible at all only because flux tori are characteristic for MHS with $\nabla p\ne0$.
- **Gluing shells of different symmetry.** Finitely many shells of pure type (determinate symmetric, Beltrami with constant $\lambda$, $\mathbf B=0$) with non-proportional Killing fields are separated by $\mathbf B=0$ (fact `27fece59`). So the exterior cannot simply be symmetric about another axis.
- **Landreman's mechanism with its quadratic potential is rigid (first test of this brief).** [Landreman](../../refs/analytic_3d_equilibrium.tex), l. 106–260, writes the field as a steady Euler flow $\mathbf B\cdot\nabla\mathbf B=-\nabla Q$ with $Q=R^2/2+2z^2$. He then deforms an axisymmetric seed by constant linear maps commuting with $\operatorname{Hess}Q$. Keep this $Q$ fixed. Then a flow that equals the axisymmetric seed on an open set is a member of the axisymmetric family $F^2=\beta R^2-R^4-4z^2$ everywhere, where $F=RB_\phi$. Making Landreman's or Issan's deformation parameter depend on the flux label therefore fails. Any route in this direction must change $Q$ itself, non-analytically. Argument: [BRIEF_NOTES](BRIEF_NOTES.md#first-test). Exact checks: [script](brief/landreman_rigidity.py) and [output](brief/landreman_rigidity.txt). Internally checked.
- **Certifying non-QS.** Take a regular torus $S$ with $F=|\mathbf B|^2>0$ and $G=\mathbf B\cdot\nabla F$. Angular QS of any helicity forces $d_SF\wedge d_SG=0$ on $S$ (fact `caa0259d`, [X145 surface §1](../X145/surface.md)). A nonzero value anywhere on $S$ therefore excludes QS there. X145 applied this rank test to the explicit families (fact `a8cbc327`). X167's [waveform](../X167/waveform.md) gives another route through line averages of $|\mathbf B|^4$. On closed-line tori every line has the same $|\mathbf B|$ profile under QS (fact `91e264cc`), a quick filter. Proving non-QS on **every** exterior torus near the join needs the leading term in the flat amplitude, not samples.
- **Checking a candidate.** Use `qslib.acceptance` (`make_diag`, `make_diag_map`, `evaluate`, `killing_defect`; [PROBLEM_STATEMENT, Testing a candidate](../../PROBLEM_STATEMENT.md#testing-a-candidate)). The residuals must sit at round-off on several tori on both sides of the join. Exact symbolic verification of force balance is preferred wherever the formulas allow it.

## What is wanted

- **The example.** Formulas for $\mathbf B$, $p$ and $\psi$, and a script that reproduces the checks of 1–6. Written proofs of the properties that sampling cannot show:
  - smoothness across the join;
  - nested regular tori on all of $U$;
  - $\mathbf B\ne0$;
  - non-axisymmetry;
  - non-QS on every exterior torus.

  Add a clean statement, suitable for a paper.
- **Partial results**, each with its exact scope:
  - a closed form up to one explicit ODE or quadrature;
  - non-QS on only part of the exterior;
  - a closed-form local collar, with the filling left open.
- **If no example is found:** the natural closed-form mechanisms you tried, each with the reason it is rigid or fails. Where possible give a proof, and say which of the necessary conditions above it runs into.

**If it works.** We get an explicit, computer-checkable smooth equilibrium in which axisymmetry holds on an open set of flux surfaces and fails outside. This shows by formula that "QS on every flux surface" in the rigidity theorem (`QS.Rigidity`, the user's `thm:main`) cannot be weakened to "QS on an open set of surfaces" without analyticity. It can stand in for X167 at this point in a paper. It does not replace X167's sheared QA interval. The answers in [OPEN_QUESTIONS](../../OPEN_QUESTIONS.md#2a-can-quasisymmetry-hold-on-an-interval-of-flux-values) do not change. The example lives exactly in the non-analytic gap the analytic theorem leaves.

**If it fails.** We learn which explicit structures are rigid. Ideally we also learn why every departure needs a degenerate join like X167's cubic zero, which no finite formula can solve.

## Angle

None. The route is yours.

## Setup

- Astra (Codex), persistent, in the main checkout. Cores 0–3, 2 GB (`SW_MEM_GB=2`), cluster available.
- Time limit 7 h. The orchestrator adds the start time at launch.
- Write only in `swarm/X335/`. X334 (a Lean lane, cores 4–5) and two cluster builds run beside you. Do not touch their files.

## Reading

- [PROBLEM_STATEMENT.md](../../PROBLEM_STATEMENT.md): the QS definition and the candidate tests.
- [X167 result](../X167/result.md) and [closed §§1–3](../X167/closed.md): the existing construction and its surface equations in magnetic time.
- [Landreman](../../refs/analytic_3d_equilibrium.tex), l. 106–260: the Euler form of an explicit construction.
- [X145 surface §1](../X145/surface.md): the rank test.
- [BRIEF_NOTES.md](BRIEF_NOTES.md): the first test.
