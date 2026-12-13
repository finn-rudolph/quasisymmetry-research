# Does a different radial rule change a design selection?

**Protocol after the first pilot and coarse screen, before the full comparison.** Test the same four low-dimensional paths on a denser parameter grid and on withheld radii. Each path is a line segment between two archived harmonic fields with identical point sources, $G=1$, period count, stellarator symmetry and intended helicity. Linearly interpolate the **source strengths** at $\alpha=j/16$ for $j=0,\ldots,16$, then solve the axis and tori of each new field. A screening pass at $j=0,4,8,12,16$ evaluated the axis, middle in flux and edge to check solvability and the range of objectives. There was some variation in preferred parameter. See [screen](screen.txt) and [data](screen.json). These are not blind examples.

| Path | $\alpha=0$ | $\alpha=1$ | Fixed $\psi_c$ |
|---|---|---|---:|
| A | B2 | W15 | $5.91986148644\,10^{-4}$ |
| B | W15 | W075 | $1.52776580982\,10^{-4}$ |
| C | W075 | W0375 | $3.88224419757\,10^{-5}$ |
| D | H1 | QW | $2.77257212931\,10^{-4}$ |

For A–C use the geometric mean of the two pilot core fluxes. D uses four times the QW flux as H1 was optimized on a larger set than QW. Use [the same method](pilot.md#numerical-method) and the same fixed physical flux for each candidate and both resolutions. There is **no** coil, orbit or finite-pressure constraint. The only design choice is a point on one line segment. For each score pick a minimizing candidate on the finite grid. Break any exact tie toward smaller $\alpha$.

* Compare $E$ on the axis, flux midpoint and edge by maximum or equal-weight RMS, and the edge by itself. Compare direct maximum, weighted RMS, and [degree-five fitted peak](diagnostics.md#2-a-possible-diagnostic-for-a-missed-peak) for each of the three-point Gauss and [right Radau](diagnostics.md#5-three-nonzero-radii-if-the-outer-edge-matters) sets. Also compare flux-weighted RMS of the off-line $b/B_{00}$ cosine amplitudes divided by $\sqrt2$ at the three Gauss nodes, both the full test box $(14,72)$ and the smaller $(8,5)$ box in field-period units.
* Judge each choice by (a) maximum of $E$ over **all** sampled radii including endpoints, (b) independent 12-point Gauss estimate of normalized flux RMS of $E$, (c) the analogous 12-point strength RMS using the full angular box. Include the separate maximum on the 12 held-out radii as a check. Report the ratio to the best candidate on each path for that same criterion, not the size of the training score. Evaluate all candidates on all 12 withheld radii regardless of which one was selected.
* Check rankings, absolute and relative objective values on a second resolution. Treat numerical ties as such. The 12-point quadrature and sampled peak are references, without rigorous control of interpolation or quadrature error. Good performance on one criterion does not demonstrate a benefit on the others.


## Results

**Numerical CLAIM, float64.** [Summary and resolution checks](decision_summary.txt), [base](decision.json) and [refined](decision_fine.json) data, [base](decision.txt) and [refined](decision_fine.txt) logs. The maximum and the two flux means chose different candidates on all four paths. Indices below are $j$ in $\alpha=j/16$. The reported excesses compare a chosen design with the minimum of the **evaluation** score on that path.

| Training criterion | A | B | C | D | Worst excess in peak $E$ | Worst excess in flux RMS $E$ |
|---|---:|---:|---:|---:|---:|---:|
| Core edge only, or max at axis, middle and edge | 6 | 9 | 9 | 11 | 0 | 42.04% |
| Equal-weight RMS at axis, middle and edge | 9 | 14 | 13 | 12 | 14.24% | 5.49% |
| Direct max at Gauss nodes | 8 | 12 | 11 | 12 | 5.75% | 15.84% |
| Peak of Gauss disk fit | 6 | 9 | 9 | 11 | 0 | 42.04% |
| Direct max or fitted peak at Radau nodes | 6 | 9 | 9 | 11 | 0 | 42.04% |
| Gauss or Radau weighted RMS of $E$ | 11 | 15 | 15 | 13 | 27.17% | 0 |
| Gauss weighted RMS of off-line $b/B_{00}$, either box | 10 | 16 | 16 | 12 | 25.97% | 5.49% |

![Left, three input tori predict the QW edge rise. Right, path B has different peak and flux RMS minimizers.](selection.png)

The left panel uses the [fixed-field QW pilot](pilot.md). On the right, the curves on path B are divided by their **own** grid minima. Lines connect evaluated mixtures. The best sampled peak is $4.303\,10^{-8}$ at $j=9$. The best 12-point flux RMS is $2.109\,10^{-8}$ at $j=15$. The best corresponding strength spectrum is at $j=16$.

* **A change in sampling can change a decision.** On path B the direct maximum over Gauss points selected $j=12$, giving a 5.75% larger peak than the best on this grid. The disk fit at those points selected $j=9$. But the edge alone worked equally well here. All 68 candidates had their largest sampled $E$ at that edge. If only the 12 withheld radii count, the best indices are $6,9,10,11$, so the edge choice on C is 0.135% above the best held-out maximum. This small difference could be sensitive to the evaluation grid.
* **Choose the intended evaluation norm first.** The three-point Gauss and Radau RMS scores both found the 12-point RMS minimizer for every path. Training the spectral score also found the 12-point spectral minimizer every time. The peak-minimizing choice on B had 2.28 times the best attainable flux RMS of the off-line **strength** on that grid, in spite of minimizing a derivative-based peak. Conversely the strength-optimal choice on B had 26.0% more peak two-term error than the peak-optimal choice. Neither criterion represents transport.
* **Accuracy.** Across the two resolutions no minimizing index changed for any score. Worst relative changes were below $2.51\,10^{-5}$ for individual $E$, $1.4\,10^{-6}$ for sampled peak, $6.2\,10^{-7}$ for flux RMS of $E$ and $4.7\,10^{-6}$ for the strength RMS. The closest relative gap from a peak minimum to its runner-up was $4.05\,10^{-4}$ on C, still small in practical terms. Angular checks on the refined run give maximum (absolute) parity indicator $2.56\,10^{-12}$, section area error $1.70\,10^{-8}$, flux constraint error $7.46\,10^{-11}$ relative, and discrepancies of the spectral versus direct derivative below $3.94\,10^{-4}$ relative to $E$. These are empirical checks with shared software.
* **Scope.** These are related source fits, with tiny variations in transform over each path, not 68 independent stellarators. The finite mixture grid tests ranking, without proving that the continuous minimum lies at a grid point or that a different basin behaves similarly. The three-sample equal-weight comparator here should not be confused with the full radial grid of Landreman & Paul. The study does not establish sensitivity to pressure changes, coils or particle orbits.

## Reproduction

Run one command at a time from the repository root after generating [the pilot record](pilot.json). [decision.py](decision.py) defines the paths, [audit.py](audit.py) checks and compares the saved results, [figure.py](figure.py) produces the plot.

~~~sh
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/decision.py --screen --n 4 --out screen.json
SW_THREADS=4 SW_TIMEOUT=2400 swarm/sw run X166 -u swarm/X166/decision.py --n 16
SW_THREADS=4 SW_TIMEOUT=3000 swarm/sw run X166 -u swarm/X166/decision.py --fine --n 16 --out decision_fine.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/audit.py decisions
SW_THREADS=1 swarm/sw run X166 swarm/X166/figure.py
~~~

