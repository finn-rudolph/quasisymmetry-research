# X148 · One transverse QS pressure torus in volume coordinates

Round 21, S5 lane 9. Read `rules/COMMON.md` and `rules/LANE.md`. Use
[OPEN_QUESTIONS.md §2](../../OPEN_QUESTIONS.md). [X141](../X141/proof.md)
answers the angular question in resonant vacuum. Here require a regular
pressure torus with $\nabla p\ne0$ and nonconstant strength in a smooth
nested equilibrium whose **field** breaks rotational symmetry. On such
a torus resonance would force constant strength
([X145](../X145/surface.md), lines 28–32).

## Question

Can a deformation of the volume immersion of
[Enciso, Peñafiel-Tomás and Peralta-Salas (EPT)](https://arxiv.org/pdf/2611.21574)
have one exact QS trace? Use §§2–7 and
[S5 lines 781–820](../../rounds/R21/strategy/strategy.tex#L781).
The two settings give different tests.

* On the separating cover, audit S5's exclusion for ordinary trial braids,
  including the size of the correction to the axis speed. Address the
  exceptional centered profiles $f=2\kappa_*g'$ as well. What conditions
  on the **corrected** speed and the mixed harmonics survive at a single
  radius, including when that radius shrinks with the amplitude? Distinguish
  EPT's chosen correction from other homogeneous solutions. Identify which
  exceptional braids are actually excluded or can still separate.
* On **one sheet** seek a genuine nonrigid direction with zero full trace
  on one positive-radius torus in the kernel of the linearized volume and
  current equations. Start at fixed irrational $\kappa_*>1$ with a low
  longitudinal frequency, e.g. $|m|=2$. Check the one-sheet hypotheses
  of any inverse used. The [hand test](BRIEF_NOTES.md) suggests that
  every finite list of low trace harmonics can be controlled. Check it
  independently. Push to the entire angular function or find the actual
  obstruction. The selected radius can stay fixed as the deformation
  starts here. A boundary calculation needs extension past the leaf.

In volume angles at irrational slope the linear QA trace at fixed source
field $v$ is the nonzero longitudinal part of
$2\,\partial_v\Phi_0\cdot\partial_v D$ for physical displacement $D$.
Check the angular criterion and include the Boozer change of angles for
rational slopes. No normal derivative of QS is imposed. Remove coordinate
freedom and rigid motions. A free boundary displacement needs a solution
through the core.

## Wanted

Aim for a construction or a rigorous obstruction in these regimes.
If a physical kernel survives, pursue nonlinear compatibility or an
inverse for the equations with the trace added. State exactly where
the estimates hold and what is still missing. Finite matrices alone
cannot settle the kernel. A negative result should locate the remaining
profiles, frequencies or radii, and distinguish an obstruction to one
branch from an obstruction to all equilibria.

For an example verify smooth nonvanishing force balance, embedding and
full nesting through the axis and past the selected leaf. Give the
primitive helicity and transform in the meridian and preferred
zero-linking longitude. The user especially values transverse QH with
$d\iota/d\psi\ne0$ there for a regular flux label. Check EPT (7.3)
on a braid. On a single sheet a surviving $(1,0)$ harmonic fixes QA.
EPT's fixed slope has zero shear, and §8 gives only finite regularity
for twist. Identify what can extend to shear if reachable. X144 pursues
the force-free problem separately.

## Setup

Main repository, branch `swarm`. Codex `gpt-6.3-astra`, effort xhigh. Cores
12–15, 2 GB locally via `SW_MEM_GB=2 swarm/sw run X148`. Cluster available
under `rules/LANE.md`. Time limit 4 h from launch.

Started 2026-12-12 17:29 workstation time. Finish by 21:29.
