# M300: symmetric periodic orbits of the vacuum level-≤4 flow, by shooting in M126's chart

**Rules:** `rules/LANE.md` (repository lane; write only in `swarm/M300/`).

## The problem

**Setting.** M126's vacuum near-axis hierarchy, levels ≤ 4, at $W\ne0$ and $Q\ne0$ on the axis, in the form of
[`7f4c1a9f`](../../knowledge/graph/7f4c1a9f.md): a polynomial vector field $X$ on the 9-dimensional state space
$x=(K,g,Q,Q',J)$, $J=\operatorname{Im}(\bar Q Q'')$, depending on seven constants
$h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}$, and one function $\Xi_4$. The QS germs through level 4
are the integral curves of $X$ along which $\Xi_4$ is constant ($=h_{FFF}$), that is, $X^k\Xi_4=0$ for all $k\ge1$.
*Real* means $\bar K,\bar g,\bar Q,\bar Q'$ are the complex conjugates; *elliptic* means $h_F<0$; *Killing* means a
relative equilibrium of the frame rotation (constant data).

**Symmetry.** At symmetric constants $\omega_G=\ell_{FG}=0$ the reversor $\sigma$ fixes
$\mathrm{Fix}=\{K=\bar K=k,\ g=i\gamma,\ Q=i\beta,\ Q'=\bar Q'=\rho,\ J=0\}$ and the odd $X^k\Xi_4$ vanish on Fix
([`fa5003f0`](../../knowledge/graph/fa5003f0.md)). The frame rotation acts with weight 1 on $K,g$, weight 2 on
$Q,Q'$, weight 0 on $J$. An orbit through a point of Fix that reaches a rotated copy $R_\theta\,\mathrm{Fix}$ at
time $T>0$ has data periodic modulo the rotation: $x(t+2T)=R_{2\theta}x(t)$. In rotation-invariant form the arrival
conditions are
$$\operatorname{Re}(\bar Kg)=\operatorname{Re}(\bar K^2Q)=\operatorname{Im}(\bar K^2Q')=J=0\quad\text{at }t=T .$$

**Question $(R4_\sigma^{\rm per})$.** Find the real, elliptic, non-Killing orbits of $X$ at symmetric constants that
pass through Fix, return to a rotated Fix, and have $\Xi_4$ constant. Known members:
- the **vacuum conic** of M277 and its reflection (two Fix points per cell; return after half a cell);
- the **helical points** of [`828a3af9`](../../knowledge/graph/828a3af9.md), among them P\*
  ([`42a45e8c`](../../knowledge/graph/42a45e8c.md)): their data are constant modulo the rotation, so they are
  periodic too. The question as M277's review words it (open question 2) omits them. They are not closed curves.

Is there any other orbit? Is any of them, known or new, part of a positive-dimensional family?

The full question (R4$^{\rm per}$) drops the symmetry: periodic orbits modulo the rotation at all seven constants,
not through Fix. It is the second target, if the first is done.

## What is known that this needs

- **The field and $\Xi_4$ as polynomials:** X64's export `swarm/X64/lane/r4_exact.json`
  ([`6ef55225`](../../knowledge/graph/6ef55225.md)): $Q''$ (`Q2`, `Qb2`), `ImQQ3` $=\operatorname{Im}(\bar QQ''')$
  and `Xi`, with `u0` $=1/K$ and `q0` $=1/Q$. Then $K'=g-2\bar KQ$, $g'=h_FK-2\bar gQ$, and
  $J'=\operatorname{Im}(\bar Q'Q'')+\mathrm{ImQQ3}$ (`swarm/X64/lane/r4_mod.py`, `raw_rhs`). The exact
  prolongation recurrence for $X^k\Xi_4$ is in `r4_mod.py`. The polynomials are M126's, confirmed by independent
  derivations ([`64f35a61`](../../knowledge/graph/64f35a61.md)).
- **A float implementation, checked on the conic:** `swarm/M300/brief/conic_shoot.py` (the brief writer's first
  test, log `conic_shoot.txt`). The vacuum conic's symmetry point at maximal curvature is
  $k=2.71300316511$, $\gamma=-0.377656023856$, $\beta=-0.157337117209$, $\rho=0.10274415566$, at the constants
  $h_F=-n^2$, $h_{FF}$, $\omega_F$, $\ell_{FF}$, $\ell_{GG}$ that M277's referee solved
  (`swarm/M277/review/m126_conic.txt`). There $\Xi_4=h_{FFF}$ to $4\cdot10^{-14}$. Integrating $X$ for
  $T=\pi/(2\omega)=1.412974$ reaches the rotated Fix at $|K|^2=A-e$ (residuals $\le3\cdot10^{-12}$), with $\Xi_4$
  constant to $10^{-9}$ (float64).
- **The conic itself:** M277 `classification.md` §§1, 4, `vacuum_point.txt` (50 digits). The dictionary to M126's
  chart is in `swarm/M277/review/m126_conic.py`: $a=\sigma$, $\omega_0=-n$, $h_F=-n^2$; $K=\kappa e^{i\Theta}$,
  $Q=\tilde Qe^{2i\Theta}$, $g=K'+2\bar KQ$. The conic is rigid among vacuum P4 solutions (tangent = orbit + gauge,
  exact mod $p$; in outline), its axis does not close (each cell is a screw with pitch $0.0990\ldots\ne0$), and it
  fails level 5.
- **Scaling.** $k$ can be normalised: M132's census works in the $k=1$ chart and a twisted chart (the two square
  classes). With $k$ free, the first test's shooting Jacobian has exactly one null direction.
- **The algebraic side (CLAIM):** M132's census at $p=13,\dots,61$ found no non-Killing $\mathbb F_p$-points on Fix
  except reductions of P\*. The conic is invisible to it because $e=\sqrt{A^2-1}\notin\mathbb F_p$ there
  ([`85a384b9`](../../knowledge/graph/85a384b9.md), M277's correction). Ladder rung 2: no non-Killing component
  whose image in symmetric constant space has codimension ≤ 2. **A family whose image has dimension ≤ 2 is not
  excluded**, and two dimensions are what generic closure of an axis needs.
- **Without the constraint:** periodic orbits of $X$ with $\Xi_4$ not constant exist and even close
  ([`4f93b5f8`](../../knowledge/graph/4f93b5f8.md), X67). Near the reversible elliptic helix A of M149, a shooting
  search for periodic orbits found none (CLAIM, M149 result.md, `work/q0/lyap.py`). Whether there are periodic
  orbits near M161's helix is open ([`47cc635d`](../../knowledge/graph/47cc635d.md)).
- **Closure** of the axis of a periodic orbit: zero pitch and a rational angle of the cell's screw motion. On a
  rigid orbit these are two conditions on no parameters.

## What is wanted, and what it teaches

1. An engine for symmetric periodic orbits with $\Xi_4$ constant, validated on the conic and on P\*.
2. A search over a stated region of the scaled Fix coordinates and the five symmetric constants with $h_F<0$, for
   a stated number of returns. Report every orbit found, its local dimension (the rank of the full set of
   conditions there), and the screw motion of its cell (pitch, angle).
3. Certification: say what is feasible. Existence of a reversible periodic orbit of $X$ at given constants is a
   square problem (validated integration, Krawczyk). That $\Xi_4$ is exactly constant along it is overdetermined:
   intervals cannot show that it is exactly zero. Exactness needs algebra: an identification over a number field and
   exact checks, or an ansatz like M277's conic. A second engine is `level4.py`'s residuals with M277's dictionary.
   Numerical orbits are CLAIM until certified.

**If a new orbit is found:** a new solution of levels ≤ 4. If it lies in a family of dimension ≥ 2, closed
elliptic vacuum axes at third order become expected, and Q8 ([`4b1dee36`](../../knowledge/graph/4b1dee36.md))
turns towards "yes". Test closure. If it is rigid, closure needs a coincidence.

**If none is found:** numerical evidence for $(R4_\sigma^{\rm per})$ in the searched region, no proof. With M277's
non-closure of the conic it does **not** settle Q8. A counterexample could still live
- off the symmetry: non-reversible periodic orbits, or $\omega_G,\ell_{FG}\ne0$ (a closed axis need not be
  stellarator-symmetric);
- outside the chart: orbits through $Q=0$ or $K=0$;
- outside the region, or at more returns.

A proof of (R4$^{\rm per}$) needs an algebraic route. The search should still tell whether the non-Killing
solutions are isolated, which is the structural question behind Q8.

**First test (the brief writer).** See "What is known". The shooting residual (Ξ4 at 24 points on $[0,T]$ and the
four arrival conditions; unknowns $k,\gamma,\beta,\rho$, five constants and $T$) vanishes at the conic to
$4\cdot10^{-10}$. Singular values of its Jacobian, with $k$ fixed, run from $1.6\cdot10^5$ to $0.93$, then
$3.0\cdot10^{-3}$ and $2.3\cdot10^{-4}$. So the conic is isolated, but two directions are soft
(float64, finite differences; the scaling null direction came out at $4\cdot10^{-7}$). The basin test is
unfinished (`conic_shoot.py basin`): one F evaluation at the conic takes about 0.1 s, but Levenberg–Marquardt from
$10^{-2}$-perturbed starts did not finish within 4 minutes. The integrations presumably run into hard regions.
Guard the integrator (step and time caps, $|Q|$ and $|K|$ floors). Expect near-solutions along the soft directions,
and tell them from solutions at high precision.

## Setup

- **Model:** Fable 5.2, xhigh.
- **Cores:** 14–15, 3 GB.
- **Time limit:** 4 h.
- **Cluster:** allowed.
- **Beside you:**
  - M299 (the rigid-ellipse stratum of P4; its vacuum slice overlaps your question, so compare);
  - M293, M294, M292.

## Reading

- Facts [`7f4c1a9f`](../../knowledge/graph/7f4c1a9f.md), [`fa5003f0`](../../knowledge/graph/fa5003f0.md),
  [`6ef55225`](../../knowledge/graph/6ef55225.md), [`828a3af9`](../../knowledge/graph/828a3af9.md),
  [`85a384b9`](../../knowledge/graph/85a384b9.md).
- `swarm/X64/lane/r4_mod.py`, `r4_exact.json`; `swarm/M300/brief/conic_shoot.py`.
- M277 `classification.md` §§1, 4 and `swarm/M277/review/m126_conic.py` (the conic in M126's chart).
- M126 `lane/result.md` l. 665–708 (Proposition 7.1).
