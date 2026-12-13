# Can the trajectory residual rank candidates before fitting their surfaces?

## A one-section bound

**X166 CLAIM.** Assume the vacuum hypotheses of [tracing (3)](tracing.md#1-field-line-data-without-a-fitted-surface). Let $\Sigma$ be a transverse section crossed once per geometric toroidal turn, with $B_\varphi>0$ for a section of constant geometric longitude $\varphi$. Put $d\Psi=\mathbf B\cdot\mathbf n\,dA$ on this section. The flux element is $B_\varphi\,dR\,dZ$ in cylindrical coordinates. From each starting point $x$ use $s=\Delta\Phi/G$ along $F_s$, the increment of potential longitude. Stop after $h\ge1$ full turns, at $S_h(x)>0$. For any known part $U$ of the plasma section form
$$
 R_h(x)=\min_{\mathbf B(x)\cdot a=G}
  \int_0^{S_h(x)}\left|d(v\circ F_s)_x\,a\right|^2ds,
 \qquad v=1/|\mathbf B|.
$$
The derivative in the integrand is at fixed $s$. There is no differentiation of $S_h$. For $M=1$, even allowing $N$ to vary between tori,
$$
 \boxed{\displaystyle
 \frac{\int_{\mathcal V}E_{1,N}^2\,dV}{|\mathcal V|}
 \ \ge\ \frac{G}{h|\mathcal V|}\int_U R_h(x)\,d\Psi .}
 \tag{1}
$$
Indeed the actual $a=K_N(x)$ is an admissible competitor transported to $K_N(F_s x)$. The section sweep from **all** starts in the plasma counts every volume element $h$ times up to seams of zero volume. Its Jacobian is $b^2 dV=G\,d\Psi\,ds$, by preservation of $b^2dV$ under $Y=G\mathbf B/b^2$ and contraction with $Y$ on the section. Hence the full competitor integral times $G/h$ is $\int_{\mathcal V} b^2|K_Nv|^2\,dV=\int_{\mathcal V}E_{1,N}^2\,dV$, by the vacuum volume element in Boozer coordinates. Restriction to $U$ and minimization prove (1). If $U$ is the whole plasma section one can also compute the denominator exactly as
$$
 |\mathcal V|=\frac{G}{h}\int_U\int_0^{S_h(x)}v^2(F_s x)\,ds\,d\Psi .
$$
For a strict subset, using only its sweep for the denominator generally loses the guarantee. An upper bound on total volume suffices, e.g. $4\pi^2 G\psi_c/b_-^2$ if $2\pi\psi_c$ is total section flux and $b\ge b_->0$ everywhere inside.

The same proof uses a single surface if one knows its section and the function $\theta-\iota\phi$ around it. Use $|d(\theta-\iota\phi)|$ for $d\Psi$, replace the numerator and denominator by the corresponding flat two-angle integrals, and take a ratio as before. This is because the one-form on the section is the contraction of $d\phi\wedge d\theta$ with $Y$. If the scalar functions, field and region repeat after one field period, the full-section volume proof also works by summing the rotated copies of a one-period sweep. In that case the denominator must be scaled consistently.

## Trial protocol

This tests a **surrogate**, without a guarantee of inclusion or accurate flux on an individual launch. The [paths](decision.md) and their flux scales have already been chosen. Supply the same four $\psi_c$ as before to [prescreen.py](prescreen.py). These scales came from the original endpoints. The program uses the source field and derivatives, a magnetic-axis guess, and the linear return. It never fits a finite-radius torus. The information on intended helicity and the axial transform enters only an extra control calculation. [compare.py](compare.py) will separately compare these scores to the reference rankings.

1. Use stellarator symmetry as in [the pilot](pilot.md#numerical-method) to find the axis intersection at $\varphi=0$ and its linearized ellipse with signed height ratio $k<0$. Sample the ellipse
   $$
   R=R_0+A\cos u,\qquad Z=kA\sin u,\qquad
   A=x\sqrt{\frac{2\psi_c}{|k|B_\varphi(R_0,0,0)}}.
   $$
   Take equal steps in $u$ and use the three Gauss radii $x=\sqrt{t_i}$ plus $x=1$. This specifies **nominal** flux by linear theory. Exact tori can deform, and different starts of the same nominal flux need not be on the same flux surface.
2. Follow each trajectory and the two variational columns for two full geometric turns, computing the derivatives of $v$ at fixed potential as in [the physical checks](lsfit.md#physical-field-alone). Use the trapezoid rule in $\varphi$ with weight $ds/d\varphi=Rb^2/(G B_\varphi)$. Fit the two free components separately on each line, measuring the minimum integrated square. Use eight launch angles per radius with 192 panels per field period, then sixteen with 320 and a tighter ODE tolerance. Check flux preservation, the integrated potential increment, angle resolution, the rank of the columns and the effect of using only every second time.
3. Sum these minima using the **initial** $B_\varphi$ weights. For a score on one ring divide by the similarly weighted sum of $\int v^2 ds$ on that ring and take a square root. For the core score use the Gauss weights to combine the three inner rings separately in numerator and denominator before dividing. This approximates the right side of (1) **if** the full ellipse adequately approximates the actual section, since the coordinate Jacobian in $(u,t)$ is constant. Also compute the Gauss mean square of the individual ring scores. The evaluation goal is the flux RMS as in [the earlier trial](decision.md), which can differ from a volume RMS.
4. Record estimates at one field period, two field periods, one full turn and two full turns. For a control, instead of minimizing, try the linear-axis extrapolation $Yv+(N-\iota_0)(R_u\,c_R+Z_u\,c_Z)$, with $c_R,c_Z$ the same two fixed-potential columns. This approximates $K_Nv$ using only the tangent to the launch ellipse and the axial transform. It is a simple test of the effect of extrapolation, not an implementation of a published optimizer.
5. Select by minimum edge estimate and minimum core estimate on each path. Evaluate by the corresponding sampled peak and 12-point flux RMS of the independently fitted tori. Report excess over the best on the tested grid, resolution changes, and agreement of magnitudes. This is a test on known paths, without an independent optimization set. Computational speed, robustness to coils or islands and transport predictions would need other tests.


## Results

**Numerical CLAIM, float64.** [Base](prescreen.json), [refined](prescreen_fine.json) and [shifted check](prescreen_check.json), with [base](prescreen.txt), [refined](prescreen_fine.txt) and [check](prescreen_check.txt) logs. [Initial comparison](prescreen_summary.txt) and [three-grid comparison](prescreen_grid.txt). After seeing up to 1.54% relative changes in the two-turn edge estimates on the first two grids, I added a third using 32 angles per ring, shifted by half a step, with 512 panels per field period. Keep the ODE tolerance of the refined grid. In all three runs there was **no** candidate torus fit. Each used the same externally specified physical flux scales.

| Window | Edge choices A–D | Worst excess in peak $E$ | Core choices A–D | Worst excess in flux RMS $E$ |
|---|---|---:|---|---:|
| One field period | 6, 9, 9, 9 | 4.85% | 11, 15, 15, 13 | 0 |
| Two field periods | 6, 9, 9, 10 | 0.256% | 10, 15, 15, 13 | 1.48% |
| One turn | 6, 9, 9, 10 | 0.256% | 10, 15, 15, 13 | 1.48% |
| **Two turns** | **6, 9, 9, 10** | **0.256%** | **11, 15, 15, 13** | **0** |
| Linear-axis control, two turns | 16, 16, 16, 0 | 147% | 16, 16, 16, 0 | 286% |
| Best on [reference grid](decision.md#results) | 6, 9, 9, 11 | 0 | 11, 15, 15, 13 | 0 |

* The table uses the shifted check grid and rounds positive excesses up. Two periods are one turn for A–C, half a turn on D. All **two-turn** choices agreed on all grids. Shorter-window choices sometimes changed. The single-field-period core score on C picked 14 on both coarser grids, 15 on the shifted grid. The ratio of the two leading scores on that last grid differs from one by less than $3\,10^{-5}$. Do not read significant differences into it.
* On the shifted grid, two-turn edge estimates were **0.996 to 1.156** times true fitted edge scores, rounded. Core estimates were **0.999 to 1.124** times the reference flux RMS. Changing the core score to the flux-weighted mean of squared ring estimates left all choices unchanged. The refined to shifted change was at most $2.19\,10^{-5}$ relative on the edge and $6.89\,10^{-6}$ relative on the core. The smallest relative gap to the runner-up for the two-turn edge and core estimates on the shifted grid was $8.01\,10^{-4}$ or more. None of these are certified errors.
* The overestimate occurs even though [on the true tori](lsfit.md#choosing-a-design-on-the-four-paths) the dense surface score was very close to $E$ and bounded by it in the continuum. The nominal ellipse changes positions and weighting. A smaller LS score is **not** an upper bound either. Only the hypotheses and the actual integration in (1) would give a rigorous lower bound. On the final grid the variational flux defect was at most $5.3\,10^{-12}$ and integrated potential discrepancy below $3.3\,10^{-8}$ relative. Decimating time by two changed the full profiles by at most $4.7\,10^{-6}$ relative. Spatial and time convergence do not establish accuracy of the ellipse as a flux surface.
* The simple tangent extrapolation fails badly in this test of **tiny** residuals. Point placement error is far more damaging when the tangent itself is prescribed from the ellipse. The fit removes that requirement. It also forgets the target and can reward unwanted directions. For a possible correction see [the flux moment](target.md).
* For scale, the summed in-program times for the 68 candidate traces, variations and scores were about 68, 165 and 349 seconds on four shared workstation cores. These timings exclude setup, axis finding and the reference solutions. This is not a fair cost comparison to a production optimizer. The 68 points are closely related and have no external validation. This evidence warrants a **ranking test** in broader data, not adopting the score as an optimization target.

## Reproduction

From the repository root after the pilot and reference runs, one at a time. The last run repeats the comparison including the third grid. Filenames with the indicated command stems and suffix .txt contain redirected output.

~~~sh
SW_THREADS=4 SW_TIMEOUT=2800 swarm/sw run X166 -u swarm/X166/prescreen.py
SW_THREADS=4 SW_TIMEOUT=2700 swarm/sw run X166 -u swarm/X166/prescreen.py --fine --out prescreen_fine.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/compare.py
SW_THREADS=4 SW_TIMEOUT=2400 swarm/sw run X166 -u swarm/X166/prescreen.py --fine --angles 32 --panels 512 --offset .5 --out prescreen_check.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/compare.py prescreen prescreen_fine prescreen_check
~~~

