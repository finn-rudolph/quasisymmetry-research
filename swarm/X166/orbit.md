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

## Thirty-two-bounce comparison

**Numerical CLAIM, float64.** [Base](orbit_base.json), [fine](orbit_fine.json), [comparison](orbit_check_summary.txt). There were 576 launches per field on the base grid and 1,920 on the fine grid. The first set contains both original fields and seven proposals per field. The fine grid includes the [range](transfer.md) proposal made after the base test, for 18 fields including both originals. Every launch reached the requested 64 subsequent mirrors. The step named **joint** minimizes an equally weighted combination of the squared response and squared symmetry residual, each divided by its initial square. See [redesign](redesign.md), [second](second.md), [tip](tip.md) for objectives and the common field-change budget. All proposed fields in this test include the fixed-length nonlinear constraint correction. Both “capped” versions limit the linear predictions of $E$ and local response to 1.10 times joint, before the correction.

| Fine, ratio to joint | QA0 all tips | QA0 max per orbit | QH0 all tips | QH0 max per orbit |
|---|---:|---:|---:|---:|
| Original | 4.295 | 4.389 | 17.445 | 17.948 |
| Two-term $E$ | 1.029 | 1.034 | 1.359 | 1.355 |
| Local response | 1.053 | 1.056 | 1.152 | 1.176 |
| Joint | 1 | 1 | 1 | 1 |
| Reversal | 1.638 | 1.657 | 2.164 | 2.117 |
| Capped reversal | 1.055 | 1.045 | 1.094 | 1.079 |
| 32-bounce tip | **0.663** | **0.702** | **0.768** | **0.808** |
| Capped tip | 0.799 | 0.811 | 0.827 | 0.843 |
| Capped range | 0.816 | 0.826 | 0.909 | 0.914 |

The joint reference values in the four columns are approximately $(0.00068654,0.00111262,0.00177865,0.00285577)$ in $s$. At this horizon the uncapped tip step was best in both families on the two main measures. The result extends to the 90th percentile and largest sampled displacement on this grid. A capped step need not dominate joint on those extremes. In QH0 the single **largest** excursion was 11.6% worse for capped tip and 14.5% worse for range, even as both RMS measures improved. The free reversal step was worst among these eight proposals in every displayed column. Even this step beat the starting fields.

At the intended setting the [linear prediction](tip.md) was close to the measured all-tip RMS. Comparing [training predictions](tip_steps_fine.json) to the completed 32-bounce trajectory runs in the seven candidates and origin, the largest relative discrepancies were 0.30% in QA0 and 3.63% in QH0. The tip and capped tip forecasts used steps before restoration. The five others used restored steps. This comparison tests the *combined* effect of linearizing the equilibrium and trajectory, using only three radial sensitivity samples, correcting equality constraints, and changing quadrature. It cannot bound any of those errors separately.

![Horizon and pitch dependence of the all-tip RMS](trajectories.png)

The upper panels compare accumulated RMS through each horizon, relative to joint at that horizon. Lines join sampled durations. After one bounce the 32-bounce tip steps were **56.5% and 46.4% worse**. After eight the QA0 step beat joint by 7.6% but the QH0 step was still 32.4% worse. The lower panels show the same measurements at fixed pitch after 32 bounces in absolute units. Gains are uneven. A single good pitch, a chosen number of bounces and a particular measure can all mislead. The time parameter, launch radius, field normalization and charge are part of the design question.

### Checks and limits

* Nominal widths were $\eta=.07533,.63895$ for QA0, QH0. The corresponding $m_* v_0/(e_*G)$ were $9.88\,10^{-5},4.70\,10^{-5}$. The families have different sizes and inputs. Compare proposals **within** each family.
* On the fine grid the full radial span in all integrations of the main comparison was within $[.283,.703]$. Maximum residuals in dimensionless energy $\xi^2+B/y-1$, momentum and the tip identity were below $2.1\,10^{-10},1.3\,10^{-10},1.2\,10^{-10}$ respectively. With off-target coefficients set to zero, the maximum mirror excursion on the control grid was below $3.7\,10^{-13}$.
* Comparing the fitted interpolant at $.29,.50,.72$ to separate torus evaluations in the same field, relative RMS differences in $B,B_t,B_\phi,B_s$ were below $(4.1\,10^{-13},6.0\,10^{-10},5.9\,10^{-8},3.7\,10^{-10})$. Absolute transform differences were below $1.5\,10^{-12}$. The same torus solver and spectral truncations were used. See [the physical-space check](euclidean.md) for a different integration.
* In 16 matched fields, resolution changes at 32 bounces were below 0.085% in all-tip RMS and 0.126% in maximum-excursion RMS. The largest excursion changed by up to 6.18%. Restricting the extended grid by a cut to approximate the middle band gave changes up to 7.88% in the corresponding RMS. The midpoint nodes near the cut change, and pitches at the edge of a restricted sample can dominate. Use a dedicated rule for that band. These resolution comparisons do not control error in the underlying design model.

### Reproduction

Use the restored inputs in [second](second.md), [tip](tip.md) and [transfer](transfer.md). The first command gives the [pilot](orbit_pilot.json). Logs share the stem of the JSON.

~~~sh
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/orbit.py --checks
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/orbit.py --grid base --turns 32 --names origin E response joint root capped tip tipcap --lines 12 --pitches 48 --out orbit_base.json
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/orbit.py --grid fine --fine --checks --turns 32 --names origin E response joint root capped tip tipcap range --lines 20 --pitches 96 --out orbit_fine.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/orbit_audit.py orbit_base orbit_fine --tip tip_steps_fine
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/trajectory_figure.py
~~~
