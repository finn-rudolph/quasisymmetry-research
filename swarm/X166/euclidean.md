# Checking the smooth-annulus approximation on the original source fields

## Test proposed after the base orbit results

The main [trajectory experiment](orbit.md) assumes a smooth, nested vacuum reconstruction. A small residual in that reconstruction need not imply accurate orbits. Check the **same** initial conditions by a separate integration in physical space, using only the external sources and multivalued toroidal potential to advance the guiding center. In particular use neither a representation of flux surfaces nor the transform in the time-stepping equation. This still uses a guiding-center approximation and is internal numerical evidence. It is not an independent equilibrium, a proof of a foliation or a loss calculation.

I chose this validation after seeing the [base comparison](orbit_base_summary.txt). In each family test the joint and 32-bounce tip steps at $s_0=.50$, also the range step if feasible. Use the same charge, speed parameter and turning strengths. Compare **signed** shifts at each of the next 64 mirrors on a small common grid, with a step refinement, instead of using this sample to estimate the pitch average. Include the accumulated times, toroidal phases, energy and sensitivity to how flux is assigned to a mirror. For wide coverage, start with the small runs, measure their cost, and set the sample count within the remaining lane budget.

## Equations

Use physical coordinates $\mathbf X$, time $\tau$ and dimensionless turning field $y$ as in [orbit](orbit.md#equations-and-internal-checks). Write $b=|\mathbf B|$, $\mathbf h=\mathbf B/b$, $\kappa=m_* v_0/e_*=\eta b_*\psi_c/G$. With vacuum and no electric field, the equations from the same guiding-center one-form are
$$
 \dot{\mathbf X}=\frac{G}{b_*}
 \left[\xi\mathbf h+\kappa\left(\xi^2+\frac{b}{2b_* y}\right)
              \frac{\mathbf h\times\nabla b}{b^2}\right],
 \qquad
 \dot\xi=-\frac{G}{2 b_*^2 y}\,\mathbf h\cdot\nabla b .
 \tag{1}
$$
For clarity, take the spatial one-form $\mathbf A+\kappa\xi\mathbf h$ after division by charge, and the Hamiltonian in time $\tau$ to be $(G/b_*)\kappa(\xi^2+b/(b_* y))/2$. Varying $\xi$ gives $\mathbf h\cdot\dot{\mathbf X}=(G/b_*)\xi$. Varying position gives
$$
 \dot{\mathbf X}\times(\mathbf B+\kappa\xi\,\nabla\times\mathbf h)
 -\kappa\mathbf h\dot\xi=\frac{G\kappa}{2b_*^2 y}\nabla b .
$$
Vacuum gives $\nabla\times\mathbf h=\mathbf h\times\nabla b/b$, hence (1) by substitution. It preserves $\xi^2+b/(b_* y)=1$. The underlying one-form is the usual first guiding-center approximation, see [Littlejohn (1983)](https://doi.org/10.1017/S002237780000060X).

The actual field is the gradient of $G\varphi+\Phi$ in Euclidean space, with geometric toroidal angle $\varphi$ and the archived signed point-source potential $\Phi$. Compute $\mathbf B$, the Hessian and $\nabla b=(\nabla\mathbf B)\mathbf h$ directly in Cartesian components, converting velocities to $(R,\varphi,Z)$ to carry an unwrapped angle. Integrate by fixed steps using the order-eight DOP853 tableau. Detect a sign change in $\xi$ and locate its zero by **reintegrating a fractional step** with a Newton correction. Then continue on the original mesh. This uses different equations, interpolation and stepping from [the flux test](orbit.md).

## Launch and measurement

Both models choose a left mirror at fixed $u=\phi-t/w$ and turning field. Here $\phi=\varphi+\Phi/G$ is vacuum longitude, $t=\theta-N\phi-\chi_0$, and $w=\iota-N$. Start on the accurately fitted $s_0$ section at $\varphi=0$ with section label $\alpha=\chi_0-wu$. Follow the field by $d\mathbf X/d\phi=G\mathbf B/b^2$ to the mirror longitude estimated by bisection in the fitted launch spectrum. Correct the launch by solving $b=b_* y$ on this physical field line using $\partial_\phi b=G\mathbf B\cdot\nabla b/b^2$. Then use (1) from $\xi=0$.

To measure flux at each subsequent mirror, follow the field from there to the closest geometric section $\varphi=2\pi j/P$ by integrating in geometric longitude. Invert the section map in $(R,Z)$ using Fourier series in section angle and local polynomial interpolation in $\sqrt s$ between separately solved rings about $s_0$. Use the nearest point on a dense section grid at $s_0$ as the angular seed, so this measurement uses no estimated position from the orbit in flux coordinates. Check that the assigned flux lies in the interpolation interval. Test the result also on an adjacent section for selected events. A flux assignment requires approximate local field-line surfaces at the point of measurement, even though propagation does not.

## Pilot and choice of controls

**Numerical CLAIM**. [Python](euclidean.py), [C](euclidean.c), [pilot data](euclidean_pilot.json), [pilot log](euclidean_pilot.txt). Pilot at $s_0=.50$ with each joint step, two labels, two pitches, two full bounces. The relative norm difference of the signed displacements for all mirrors was $4.43\,10^{-7}$ in QA0 and $3.75\,10^{-8}$ in QH0. This used the fine flux model, and the base physical steps below. For the 32-bounce comparison take **four** uniformly spaced labels with shift .319 steps, and the **five** midpoint turning heights $.172,.336,.5,.664,.828$. This includes the region near precession reversal. Use the same 20 launches in each of the six fields, including range. Compare on two grids.

| Input | Base | Fine |
|---|---:|---:|
| DOP853 steps parameter, QA0 | 288 | 432 |
| DOP853 steps parameter, QH0 | 144 | 216 |
| Minimum field-line steps per period | 48 | 80 |
| Section rings in radial polynomial | 5 | 7 |
| Flux trajectory grid | base | fine |

The steps parameter uses the same nominal period as [orbit](orbit.md#orbit-implementation). The flux comparison in this test always uses fine tori in evaluating the two grids. The section rings have cosine spacing in $\sqrt s$ on $\sqrt{.5}\pm.045$. The adjacent-section controls apply at events 1, 2 and 64 per orbit. The second geometric section is a full period away from the first. The angular seed for section inversion uses 256 grid points. The diagnostic array in the log lists the maximum absolute initial energy and longitude mismatches before Newton adjustment, change of launch longitude from its estimate, trajectory and mirror energy residuals, parallel velocity magnitude at detected mirrors and maximum step count.

### Reproduction

Run after [the stored field changes](transfer.md#new-steps) are available.

~~~sh
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/euclidean.py
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/euclidean.py --turns 32 --labels 4 --pitches 5 --names joint tip range --grid base --out euclidean_base.json
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/euclidean.py --turns 32 --labels 4 --pitches 5 --names joint tip range --grid fine --qa 432 --qh 216 --line-steps 80 --rings 7 --out euclidean_fine.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/euclidean_audit.py euclidean_base euclidean_fine
~~~

## Results on the six fields

**Numerical CLAIM**, float64. [Base](euclidean_base.json), [fine](euclidean_fine.json), [paired audit](euclidean_summary.txt), [audit code](euclidean_audit.py). Both integrations returned all 64 events for each of the 120 launches at both resolutions. The table uses the fine grid and the signed vector $v$ of all launch-to-tip displacement values in $s$ for each of the six fields. Compare direct output $v_D$ with flux-model output $v_F$. The last column is included to show the effect of selecting just 20 launches. It is not a refined estimate of the launch average.

| Field | Step | $\|v_F-v_D\|_2/\|v_D\|_2$ | Largest absolute difference in $s$ | Direct all-tip RMS relative to joint on this sample |
|---|---|---:|---:|---:|
| QA0 | Joint | $5.30\,10^{-7}$ | $2.12\,10^{-9}$ | 1 |
| | Tip | $1.01\,10^{-6}$ | $2.24\,10^{-9}$ | .549 |
| | Range | $6.68\,10^{-7}$ | $2.18\,10^{-9}$ | .818 |
| QH0 | Joint | $1.09\,10^{-8}$ | $8.20\,10^{-11}$ | 1 |
| | Tip | $1.62\,10^{-8}$ | $1.23\,10^{-10}$ | .682 |
| | Range | $1.27\,10^{-8}$ | $1.06\,10^{-10}$ | .843 |

Across all events in the refined comparison, the largest absolute differences in $\tau$, lifted $\phi$ and angle $t$ modulo $2\pi$ were below $6.40\,10^{-6},1.27\,10^{-8},9.4\,10^{-9}$. The largest alternate-section change in $s$ was below $7.46\,10^{-12}$. Maximum direct normalized energy defect was below $7.4\,10^{-12}$. Relative changes in the **signed vector** under refinement were below $7.12\,10^{-8}$ in the direct solves and $1.10\,10^{-6}$ in the flux-coordinate solves. This small matched test supports using the latter for these orbits. Numerical agreement does not establish small errors in all possible trajectories. The finite guiding-center ordering, source fields, launch states and geometric section solves are common assumptions. Flux assignment at mirrors still requires local field-line information.

The difference between .549 here and .663 in the [denser launch test](orbit.md#thirty-two-bounce-comparison), both for the same QA0 tip-to-joint ratio, illustrates a much larger effect of **which orbits are sampled**. The small grid deliberately oversamples the neighborhood of a reversal by putting a fifth of the pitch weight at .828. Treat the dense results as the estimates of uniform-pitch means.
