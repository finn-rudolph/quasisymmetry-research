# M179 · Which equations survive at a fast curvature pole?

**Setup.** Opus xhigh in the repository, cores 8–11, 2 GB on the workstation (`SW_MEM_GB=2 swarm/sw run M179`), three hours. Cluster available through the orchestrator. Follow [LANE](../../rules/LANE.md) and [COMMON](../../rules/COMMON.md).

## Problem

For [R22, Question 1 with pressure](../../OPEN_QUESTIONS.md#L25), verify the local equations needed to test one of the open [algebraic pole types](../../knowledge/graph/e8042d77.md). Work in X28's Theorem B with pressure and current, the $\phi$-independent particular $\beta$ branch, $I_0=0$, $B_0=\eta=1$, $\nu\ne0$. At a curvature pole on the compact normalization of the algebraic lower orbit take
$$
t=1/k,\quad k=\kappa,\quad x=-\sigma,\quad L=t\,k'/(\nu k),\quad z=(\tau_f-I_2)/\nu,
\qquad D_s t=-\nu L .
$$
Here $s$ is arclength. Assume $x,z$ bounded and $L(0)=J/(2\nu)$ with $J^2=-1$. Both signs concern **speed**. Allow complex residues even for real profiles. Write $(X_d,L_d,Z_d)=[t^d](x,L,z)$.

## Wanted

1. Independently derive the first variations and resonances behind [X87's arclength lemma](../X87/other_poles.md#L5) and justify the integer series used in the table. The proposed speed resonances are $1,2$ and the spin resonances $2,3$. Check the two signed denominators. With $X=X_0$, $\mathrm{pp}=p_\psi(0)$ and $K=b_{02}-2b_{20}-\mathrm{pp}/2$, is the following exact identity valid after Riccati?
$$
-\frac{6}{\nu^2}[t^2](t^4 Q_2)
=(8-4X^2)K-12b_{11}X+12b_{20}-4L_1^2-18L_1X+6\mathrm{pp}-12X^2-1 .
$$
2. Verify or correct [X87's table](../X87/fast_pole.py) through normalized degree **seven** for general data. This means $[t^j](t^{w_R}R)$, $0\le j\le7$, for the six raw rows $Q_2,C_{32},Q_3,C_{42},C_{43},Q_4$ through physical level 5 and both signed combinations $C_{32r},C_{32i}$. [The transcript](../X87/fast_pole.txt) gives the individual weights and hash. Include zero entries, jet substitutions, and the residual constraints at failed pivots. Justify precision under differentiation. Aim for exact symbolic comparison in characteristic zero. Distinguish agreement as polynomials from agreement modulo earlier equations.
3. Leave a reproducible system for subsequent elimination, with variables, free resonant jets, row normalizations, guards and any reductions explicit. Retain all profiles and exceptional residues, including $X=0$ and $X^2=2$. In $(K,b_{20})$ coordinates the proposed quadratic has a constant $b_{20}$ pivot. Identify which equations add information after lower constraints. If a check fails, isolate the earliest discrepancy and specify which equations remain reliable.

## Starting points and scope

The [raw exporter](../../knowledge/graph/a6ca8763.md) and [signed row comparison](../X87/reduced_m23.py) are checked. The arclength lemma is in outline. The quadratic and jet table remain CLAIM. Derive from the equations independently of X87's table construction. [M23's recurrence](../M23/engine_p.py) with [cubic pressure source](../M23/engine_g0.py#L72) is available. X87's pullback and pivot code are comparison targets. Redirect its scratch output to this lane.

[S6 §7.4](../../rounds/R22/strategy/strategy.tex#L390) suggests a [quartic control](../../rounds/R22/strategy/strategy.tex#L224). The [pilot](brief/pilot.py) at $\nu=1,I_2=2$ passes level 4 and gives $[t^7](t^{12} C_{43})=-J/5$. Q5 is reviewing S6's general claims separately.

Success gives necessary equations on any such pole, ready for a level-5 elimination. A surviving jet still needs higher orders and continuation. Full elimination and level 6 are beyond this assignment. No fast pole is guaranteed. Divergent spin, unbounded tilt, transcendental orbits and other branches remain separate.

Started 2026-12-12 22:51 workstation time. Finish by 2026-12-13 01:51.
