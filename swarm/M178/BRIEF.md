# M178 · Does a periodic axis close in space?

**Setup.** Opus xhigh in the repository, cores 4–7, 1 GB (`SW_MEM_GB=1`), two hours. Cluster available through the orchestrator. Follow [LANE](../../rules/LANE.md) and [COMMON](../../rules/COMMON.md).

## Problem

For [R22, Question 1 with pressure](../../OPEN_QUESTIONS.md#L25), give future searches a reusable numerical test of spatial closure. Given smooth real periodic curvature $k>0$ and signed Frenet torsion $\tau_f$, test a **specified circuit** of arclength $L$. It may contain several periods of the input. Allow general data without reflection symmetry.

In arclength $s$, take $R=(T,N,B_f)$ with $B_f=T\times N$, $R(0)=I$, and $X(0)=0$. Then
$$
X'=T,\qquad T'=kN,\qquad N'=-kT+\tau_f B_f,\qquad B_f'=-\tau_f N .
$$
The two returns are $X(L)=0$ and $R(L)=I$. See [X28's closure conditions](../X28/vacuum_reduction.md#L243) in a different column order. [S6 §8.1](../../rounds/R22/strategy/strategy.tex#L441) uses $\phi=2\pi s/L$ for a full circuit. Make the length convention explicit.

## Wanted

An importable routine in this lane, a short usage example and reproducible tests. Return the displacement vector and relative rotation with separate, well-scaled errors. Give enough numerical checks to distinguish a resolved mismatch from a residual at the integration or input precision. Show what changes on refinement. A half-turn must register as a frame mismatch.

- Recover all three M23 axes certified by X31 [e9ddaa30](../../knowledge/graph/e9ddaa30.md). Use [the refined parameters](../X31/runs/closure_mp.json) and [X31's formulas](../X31/closure_proof.md#L8). Compare one period $\pi/\nu$ with the circuit $3\pi/\nu$. [X31's numerical check](../X31/closure_mp.py) integrates in a Bishop frame whose normals need not return. Check the Frenet frame.
- Validate on circular helices with nonzero torsion. After a full turn the frame returns but the position drifts. Check the predicted displacement, including its direction.
- A complementary control from the pilot has $\tau_f=0$ and $ds/d\theta=1-(5/9)\cos(2\theta/3)$ for tangent angle $0\le\theta\le3\pi$, $k=d\theta/ds$. Here $\int e^{i\theta}\,ds=0$ but the frame turns by $\pi$.

This test separates periodic intrinsic data from a closed immersion in Euclidean space. Failure on a control should identify the convention or accuracy limit before the test is trusted on a new candidate. Failure on one circuit alone leaves longer circuits open. Even a numerical pass leaves embedding, the pressure equations and existence of an equilibrium open. A counterexample on the [particular branch](../../knowledge/graph/c94dfb8a.md) could still have varying curvature and both returns. X151 tackles the periodic obstruction. Keep this lane to the geometry and its numerical validation.

Started 2026-12-12 22:51 workstation time. Finish by 2026-12-13 00:51.
