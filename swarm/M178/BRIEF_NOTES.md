# M178 · Recommendation to launch

**Closest work.** [X28](../X28/vacuum_reduction.md#L243) gives the two endpoint conditions. [X31](../X31/closure_proof.md) certifies three M23 pressure axes using symmetry and a Bishop integration. [X61](../X61/review/indep_returns.py#L69) integrates a Frenet system tied to a specific reduced flow. I found no general validated routine for periodic inputs in the repository.

**New contribution.** A callable check for unrestricted periodic curvature and torsion with separate errors for both returns, suitable for [R22 §8.1](../../rounds/R22/strategy/strategy.tex#L441). This helps distinguish candidates that close in space from periodic data on a quotient. It cannot exclude untested closed moving axes or prove pressure rigidity.

**First test.** Run `SW_MEM_GB=1 swarm/sw run M178 swarm/M178/brief/pilot.py`. Float64 DOP853, relative tolerance $10^{-13}$, absolute $10^{-15}$. The internally checked numerical residuals were

| Circuit | $\|\Delta X\|_2$ | $\|R-I\|_F$ |
|---|---:|---:|
| X31, $\rho=1/5$, one intrinsic period | 2.61938 | 2.44949 |
| Same, three periods | 9.1e-14 | 2.4e-14 |
| $k=\tau_f=1$, one full turn | 3.14159 | 4.6e-14 |
| Planar control in brief | 1.2e-14 | 2.82843 |

For the planar control the displacement is $2i-(5/9)(18i/5)=0$ by direct integration. The rotation has zero skew part despite reversing the tangent.

**Likely failure and scope.** Confusing the scalar period with the circuit would reject all three positive controls. A test based only on the skew part would accept the planar control. Launch as proposed, adding that inexpensive converse to the helix so both mistakes are detectable. The pilot checks feasibility on fixed inputs. The reusable interface and accuracy checks remain for M178.
