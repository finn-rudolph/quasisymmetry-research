# A finite-width challenge to the surface rankings

## Question and status

Can an objective derived from an unperturbed bounce on a single surface help with radial motion after the particle has moved to other surfaces? This is a separate test from the [redesign comparison](redesign.md) and [precession follow-up](second.md). It uses a **flux-coordinate guiding-center model** interpolated from the vacuum-field fits. It is not a loss calculation. Its inputs presuppose a local smooth reconstruction, and no orbit here checks that the true Euclidean field has a filling. No experimental particle distribution, material boundary, collisions or electric field enters.

References for the setup are [Paul et al., *Energetic particle loss mechanisms in reactor-scale equilibria close to quasisymmetry*, §3 and the banana-tip discussion](https://arxiv.org/pdf/2208.02351#page=9), [*Fast particle trajectories and integrability in quasiaxisymmetric and quasihelical stellarators*, §§1–3](https://www.cambridge.org/core/journals/journal-of-plasma-physics/article/fast-particle-trajectories-and-integrability-in-quasiaxisymmetric-and-quasihelical-stellarators/15BC7EDE235629960E5BF4D64E3AB85A), and the guiding-center phase-space Lagrangian of [Littlejohn, JPP 29, 111–125 (1983)](https://doi.org/10.1017/S002237780000060X). The rationale here is to measure a **change of toroidal flux at mirror points**. Displacement between a mirror point and the middle of the same orbit, which can be substantial even for exact QS, answers a different question.

## Equations and internal checks

For vacuum with $I=0$, $G>0$, in the conventions of [drift](drift.md), a vector potential one-form is $\psi\,d\theta-\psi_p\,d\phi$ with $\psi_p'=\iota$. The unit field one-form is $(G/b)\,d\phi$. Use constant speed scale $v_0$, positive charge $e_*$, a fixed field scale $b_*$, toroidal flux per radian $\psi_c$ and dimensionless variables
$$
 B=b/b_*,\quad s=\psi/\psi_c,\quad t=\theta-N\phi-\chi_0,\quad
 \xi=v_\parallel/v_0,\quad \tau=t_{\rm physical} v_0 b_*/G,\quad
 \eta=\frac{m_* v_0 G}{e_* b_*\psi_c}.
$$
Use a constant origin $\chi_0$, and $w(s)=\iota(s)-N$, $F'(s)=w(s)$. With $\mu$ fixed by a mirror at dimensionless field $y$, divide the guiding-center one-form including the Hamiltonian term by $e_*\psi_c$. Up to an immaterial flux constant it becomes
$$
 s\,dt+p\,d\phi-\mathcal H\,d\tau,\qquad
 p=\eta\xi/B-F(s),\quad
 \mathcal H=\tfrac12\eta\big(\xi^2+B/y\big),\qquad
 \xi=(p+F(s))B/\eta .
$$
Here the first $dt$ is a helical angle differential. Hamilton's equations, expressed using $\xi$, give, with $A=\xi^2/B+1/(2y)$,
$$
 \dot\phi=\xi B,\quad
 \dot t=w\xi B+\eta A B_s,\quad
 \dot s=-\eta A B_t,\quad
 \dot\xi=-\frac{B}{2y}(w B_t+B_\phi),\quad
 \dot p=-\eta A B_\phi .
 \tag{1}
$$
$B_\phi$ is taken at fixed helical angle. Here $B_s$ is a radial derivative. Direct differentiation verifies both $\xi^2+B/y=1$ for the chosen energy and the identity for $p$. Thus at successive mirrors
$$
 F(s_{\rm tip})-F(s_{\rm start})=
 \eta\int A B_\phi\,d\tau .
 \tag{2}
$$
For the exact target all mirror points have the same $s$ if $w$ is of one sign. For a regular well and one full bounce, $\Delta s/(\eta\Delta\tau)$ approaches the same signed local drift $C_b/(w T)$ as $\eta\to0$. Indeed $AB_\phi=(1+\xi^2)K\log b/2$ on the chosen energy and the simple-root equations give continuous dependence of the next two crossings of $\xi=0$ on $\eta$. Over many bounces (1) has no frozen surface, precession or phase. Equation (2) is useful as a numerical cross-check by separately integrating the last equation of (1) while advancing the first four.

## Choice before tracking

Use $s_0=0.50$, distinct from all training and check radii of the redesign tests. Start on the left mirror of the well about $t=0$ at a specified value of $u=\phi-t/w(s_0)$ modulo $2\pi/P$ for $P$ field periods. Take uniform line-label and fractional turning-strength samples in the extended interval $q\in[.09,.91]$ of the initial well projected in **each candidate**, and also report the original interval $[.15,.85]$. This compares corresponding trapped states. A uniform grid of turning fields is an experiment with its own measure. It is not the isotropic shell measure in [response](response.md). The two pitch bands and one pitch that concentrates precession error can differ.

For each initial field use its central $B_{00}(s_0)$ as $b_*$. Choose $\eta$ so that $\eta\sqrt{\Delta B}/|w(s_0)|=0.04$ in that starting field, with $\Delta B$ its projected well range in dimensionless units. This gives a nominal radial scale in $s$ and keeps the tests in the fitted core. Keep $b_*,\psi_c,\eta$ fixed across proposals from that field. Use the larger redesign budget for the meaningful comparison and examine changes over several return counts. Use initially the $E$, response and joint proposals, also testing the reversal proposals if feasible. The main statistic is RMS over launches of the largest absolute $s_{\rm tip}-s_0$ through a specified number of full bounces, including both tips. Retain any departure from the fitted domain as a failure, not as a wall loss. Require resolution checks and exact-target controls.


## Orbit implementation

[orbit.py](orbit.py) recomputes tori from the proposed **source fields**, after nonlinear [restoration](second.md), at radii spaced by cosine nodes in $\sqrt{s}$ between $s=.15$ and $1$. It fits the physical strength amplitudes normalized with a common $b_*$, including the varying mean. It fits $\iota-N$ on the same nodes and integrates that polynomial exactly up to rounding for $F$. The two angular variables are $t$ and $P\phi$ in a full period. Apply the inverse periodic cardinal quintic spline filter to each radial coefficient spectrally, with symbols $(66+52\cos x+2\cos(2x))/120$. Evaluate the resulting polynomial in radius using the $6\times6$ nearby angular nodes and differentiate the same interpolant. Check against spectra and radial derivatives from the torus solve at separate radii. All these operations concern finite interpolants.

[orbit.c](orbit.c) uses the **asymmetric** interpolant. It finds the initial left mirror by bisection at fixed $u$ and advances (1) by classical fourth-order Runge–Kutta, integrating the change in $p$ as an additional variable from zero. It checks the energy and momentum identity throughout. Use a cubic Hermite reconstruction within each step for mirror crossing times and displacements and check (2) at those events. Check also the alternating signs in $t$ and that no orbit crosses $\pm\pi$ at the grid times. Time step is $4\pi/(|w|\sqrt{\Delta B})$ divided by the steps parameter. These checks and changed grids are internal consistency tests, without validated error bounds.

| Parameter | Base | Fine |
|---|---:|---:|
| Tori for radial polynomial | 7 | 9 |
| Angular nodes | $56\times240$ | $80\times360$ |
| Steps parameter QA, QH | 576, 224 | 864, 336 |
| Launch lines, shift in steps | 12, .25 | 20, .421 |
| Midpoint turning heights | 48 | 96 |

The separate [transfer test](transfer.md) uses fewer launches. The [pilot](orbit_pilot.txt) used a coarser grid and eight bounces. Full checks include a symmetry control with every off-target amplitude set to zero and four widths down to $\eta/512$ for the single-bounce comparison to [the local drift](precession.md). The **all-tip RMS** is averaged over every subsequent mirror through the requested bounce count. The **maximum-excursion RMS** takes the largest absolute change at those mirrors for each launch, then the RMS over launches. The maximum along a full path including non-mirror points is a different observable.
