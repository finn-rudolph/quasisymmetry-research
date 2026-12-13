# Testing the trajectory diagnostic

**Numerical CLAIM, float64.** The [field-line lower bound](tracing.md#1-field-line-data-without-a-fitted-surface) can be evaluated two ways. The whole-surface calculation here uses fitted tori so that the actual error is available for comparison. The second implementation takes starting positions and field data alone. Neither calculation provides interval enclosures.

## What to compute

Given a vacuum field, choose $G>0$ as the circulation of $\mathbf B^\flat$ around the axis divided by $2\pi$. Set $Y=G\mathbf B/b^2$, $v=1/b$. At each starting point fit the derivative of $v$ at all five times in [tracing (10)](tracing.md#6-five-shifts-suffice), equally weighted. Call the minimized local RMS $D_5$. The tabulated dimensionless surface score is
$$
 L_5=\sqrt{\frac{\langle D_5^2\rangle_{\rm flat}}{\langle v^2\rangle_{\rm flat}}}\le E .
$$
Here $E$ is the full two-term surface RMS. A second score $L_d$ replaces the five observations by the uniform midpoint rule on $0\le s\le4\pi$ with 128 or 256 observations. The measures differ, so these scores are not ordered. Both ignore the target. For a comparison that **does** control the target, compute also [the minimum $E_*$ over real slopes](tracing.md#8-when-does-the-lower-bound-track-the-desired-score) and the distance of its slope from the prescribed integer.

### Whole surface

[trace.py](trace.py) computes the same tori as in [the radial study](pilot.md), with both angular resolutions. Use the section derivative with respect to toroidal flux from the Newton system. Holding Boozer angles fixed when differentiating requires two corrections. Subtract the shift of the potential longitude along the field, then subtract $\phi\,\iota_\psi v_\theta$ since the starting label is $\theta-\iota\phi$. Do not differentiate a radial normalizing factor. On an exact vacuum disk the two transverse parameters span the plane $\ker\mathbf B^\flat$.

Project $(K_N v,v_\theta,v_\psi,Yv)$ divided by $\|v\|_2$ on the same Fourier box, this time including target modes and the constant. Each observation along the line shifts Fourier coefficients by $e^{i(m\iota-n)s}$. [lsfit.py](lsfit.py) evaluates them by FFT on a flat $32\times160$ or $48\times216$ grid per field period. At each point the two columns in the fit are proportional to $v_\theta$ and $v_\psi+s\iota_\psi v_\theta$, all at the shifted angles, by [tracing (13)](tracing.md#8-when-does-the-lower-bound-track-the-desired-score). Orthogonalize the columns and subtract both projections of the response. Check that replacing $K_Nv$ by $Yv$ leaves the minimum unchanged. Using the former is convenient for a small error since it subtracts a large target contribution before projection. Compare with the spectral lower bound (14) using the poloidal derivative in the same box. This checks consistency of the limiting expression. No finite numerical test of the transform establishes irrationality.

### Physical field alone

For a more direct check start at 16 points on the geometric section of the reference edge for each of QA0, B2, QH0 and QW, using the tori **only to select those positions** and to compare the results. In [trajectories](lsfit.py) use the vacuum field and its analytic first derivatives. The inputs after choosing starting positions are $G$, source locations and strengths, and solver settings. Integrate in geometric angle $\varphi$ with the two columns of the variation in $(R_0,Z_0)$ to just past two turns. Recover each required increment of $\phi=\Phi/G$ by a scalar root. For either column of section variations $(\delta R,\delta Z)$ at fixed $\varphi$, evaluate
$$
 (v_R-(Yv) B_R/G)\,\delta R+(v_Z-(Yv) B_Z/G)\,\delta Z.
$$
This is the variation at fixed final potential. At the start it projects the two geometric directions to $\ker d\phi$ along $Y$, a basis since geometric longitude is monotone in these tests. At the destination it is the transported variation of that basis at the prescribed potential increment. Fit these columns to $Yv$ with a separate least-squares solver. Compare the local minima with those from the series at the **same starting positions**, normalizing both afterward by the common $\|v\|_2$. This checks the conversion of derivatives internally. Both routes share the source field and geometric ODE, and this section sample by itself is not a surface average.


## Eight-field controls

[Data](lsfit.json), [run](lsfit.txt), [comparison](lsfit_summary.txt). On the refined grid, at $x=0.12,0.5,1$ in each of the eight fields of [the pilot](pilot.md), the range of $L_5/E$ is **0.7154 to 0.9749**. For $L_d/E$ it is **0.9924 to 0.99999**. Comparing resolutions changes $L_5$ by at most $7.8\,10^{-7}$ relative, and $L_d$ by up to 0.0026 relative. For $L_d$ the time grids also differ, so these are approximations for two discrete measures. A value close to unity should be interpreted in light of those differences.

* The relative norm of the target projection of $v_\theta$ exceeds 0.99997 on these 24 tori. The fitted optimal real slope is within 0.000135 of the target, and the projected slope-free minimum is within $2.5\,10^{-7}$ of $E$ in relative terms. These high ratios reflect the choice of very well-matched configurations and the finite spectral box. They do not demonstrate precise convergence of an infinite-time trajectory.
* **Countercheck.** Switch QA to $N=2$ and QH to $N=0$ as in the [winding test](pilot.md#checks-and-limits). The same five-time estimate can now be as little as $2.48\,10^{-7}$ of the error for the specified target. Even the largest ratio is only 0.216 rounded up. Use a separate helicity check.
* Replacing the response by $Yv$ leaves the fitted profile within $2.0\,10^{-10}$ in norm relative to $E$ on the refined grid. The two columns have ample numerical separation, with the second retaining at least 83.6% of its squared norm after orthogonalization in the five-time fit. In the four direct trajectory controls the largest discrepancy in local minima divided by the whole-surface $E$ is below $2.35\,10^{-5}$ at both resolutions. The maximum matrix condition number is below 6.33. The largest mismatch in recovered potential increments is below $1.3\,10^{-14}$. These checks are internal, not certification.

Reproduce this part from the repository root with the following commands, one at a time.

~~~sh
SW_THREADS=4 SW_TIMEOUT=1200 swarm/sw run X166 -u swarm/X166/lsfit.py
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/audit.py fits
~~~


## Choosing a design on the four paths

[Same 68 candidates](decision.md), [raw data](lsfit_paths.json), [run](lsfit_paths.txt), [checks](lsfit_paths_summary.txt). Here evaluate only the true fitted core edge. Compare to the reference peak, attained at that edge in every case. This tests relaxation of the symmetry vector with everything else already fitted. It does **not** yet address errors in placing a launch or weighting it.

| Path | Reference $j$ | $L_5$ choice | Excess in peak $E$ | $L_d$ choice | Minimum refined $L_d/E$ |
|---|---:|---:|---:|---:|---:|
| A | 6 | 6 | 0 | 6 | 0.9990 |
| B | 9 | 8 | 0.385% | 9 | 0.9995 |
| C | 9 | 10 | 0.0405% | 9 | 0.9998 |
| D | 11 | 11 | 0 | 11 | 0.9945 |

Both resolutions selected the same indices. The largest changes for individual scores were $1.85\,10^{-6}$ relative or less for $L_5$ and 0.00569 or less for $L_d$. The latter exceeds some of the gaps between competing candidates. The minimum target projection fraction of $v_\theta$ is 0.99999982, rounded down. The maximum discrepancy between the spectral and directly integrated response norms on the refined grids is $1.25\,10^{-7}$ relative or less. These checks support useful retention on this family, without giving certified rankings. The much more consequential test for possible use before solving for tori is [the physical launch experiment](prescreen.md).

~~~sh
SW_THREADS=4 SW_TIMEOUT=1500 swarm/sw run X166 -u swarm/X166/lsfit.py --paths --out lsfit_paths.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/audit.py paths
~~~

