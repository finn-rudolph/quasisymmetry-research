# Where does positivity enter? Elliptic axes of quasisymmetric vacuum fields

## The problem

Setting: a vacuum field $B=\nabla\chi$ that is quasisymmetric near a closed field line $\Gamma$ (the axis) in the
strong sense of the attached `X60_BRIEF.md` (known result 1: a field $u$ with $\nabla\cdot u=0$, $[u,B]=0$,
$u\cdot B=1$, $W|_\Gamma\ne0$; tube coordinates $(\chi,F,G)$ with $u=\partial_\chi$). The axis is elliptic iff
$h_F<0$. **The conjecture (N): $h_F\ge0$ for every such germ along a closed axis.**

**Positivity is necessary.** The same equations in signature $(2,1)$, or with complex-valued harmonic $\chi$ on a real
tube, have a solution with Killing $u$, a circular closed axis and $h_F<0$ (M126's Theorem 2, attached
`M126_Thm2_and_failed_attempts.md`). So no argument that would hold verbatim over $\mathbb C$ proves (N). Every proof
must use an inequality that holds only for a positive-definite metric and real data. In the Killing case that is the
maximum principle: $u$ is a rotation, the field is axisymmetric, $\Delta^*\psi=0$, and the flux function has no
interior extremum.

**Your question: where can positivity enter a proof of (N) beyond the Killing case?** Find such an inequality, use
it, and show what it proves.

## Known results (do not re-derive)

- The attached `X60_BRIEF.md`, known results 1-7 (tube coordinates, level 2 as an $SL(2,\mathbb R)$-connection and a
  free curve of metrics in $H^2$, the loop identities (S4.1) and (LM), level 3 and 4, the near-circle analysis).
  Positivity facts already in view there: $|Mk|^2=-\det(M)|k|^2\ge0$, and $\Delta F=2|\nabla\nabla\chi|^2\ge0$ ($|B|^2$
  is subharmonic).
- **What failed** (M126, Section 8.1, attached): a maximum principle for $\psi$, $|u|^2$, $p$ or $|S|^2$ (none found,
  none disproved); integral identities from momentum, angular momentum, virial or centroids (all tautologies or valid
  for every vacuum field); averaging the metric over the circle action of $u$ (gives
  $\operatorname{vol}_{\bar g}\ge\operatorname{vol}_g$ with equality iff $u$ is Killing, but $\bar g$ is not flat and no
  reverse inequality was found); the hodograph map.
- **What worked, partially:**
  - Near any non-circular closed embedded curve on a sphere, levels 2-3 force $h_F>0$, with no bound on the field
    (X60, attached `X60_result.md`). Positivity entered through a self-intersection argument: embeddedness.
  - A pointwise criterion that holds on a closed field line of any vacuum field, quasisymmetric or not: if the strain
    of the linearised field-line flow beats the rotation of its principal axes everywhere, the axis is not elliptic
    (a classical invariant-cone argument; it uses only level 2, so it cannot decide (N)).
  - Near a circle with a bounded field on a tube, (N) holds (in outline).
- Level 2 imposes no condition, and level 3 has no local first integral at $W\ne0$. So the decisive input is not a
  low-order conservation law.

## What is wanted, in order of value

1. An inequality that uses positivity and the quasisymmetry beyond level 2 (for instance $\Delta F\ge0$ with
   $u(F)=0$, a Bochner identity for $u$, or the averaged metric of the circle action) and proves (N), or proves it for
   a class of closed axes not covered above.
2. A precise negative: a natural class of positivity arguments (stated exactly, containing the maximum-principle proof
   of the Killing case) that cannot prove (N), with the reason.
3. Structure: what the complex counterexample of Theorem 2 violates, stated as a real inequality.

## How to work

Geometry and beauty first: the tube, the circle action of $u$, the quotient by it, the flux function, maximum
principles, Bochner identities, convexity. No coordinate or Taylor expansions and no long case analyses: a short,
beautiful argument for a special case beats a long case analysis. Python 3.12 with sympy, mpmath, numpy and scipy is
at `~/Code/lanes/.venv/bin/python`, for exact checks a reader can rerun in seconds, not for Gröbner bases or
elimination. `result.md` is for a mathematician: statements, complete proofs, and what failed, with its exact scope.

## Setup

- Time limit: 2 hours from the start; the start time is added below.
- Cores: 4 (8-11; pin your processes, e.g. `taskset -c 8-11`). Memory: 2 GB for all your processes together. No
  cluster.
- Attached in this directory: `X60_BRIEF.md` (the setting and known results), `X60_result.md` (the spherical sign
  theorem), `M126_Thm2_and_failed_attempts.md`.

## Setup at the start

- Started: 2026-12-01 21:28 (workstation time; the command date shows it). Time limit: 2 hours, until 2026-12-01 23:28.
- Cores: 4 (8-11). Memory: 2048 MB for all your processes together.
