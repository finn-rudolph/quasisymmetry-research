# Does a short harmonic fit work just as well?

## Protocol

A serious comparator for [the two-turn trajectory fit](prescreen.md) is the approach used in the earlier [M5 code](../M5/boz3.py#L172) and [M13 study](../M13/result.md#method). Fit a waveform in potential longitude, with per-line transform adjustment. The earlier optimizations used different starts and longer validation windows. This is a **new short-window comparison**. The candidate paths are close relatives of fields already optimized by the waveform approach.

Use exactly the [four paths](decision.md), angular grids and launch ellipses of the first two [field-only runs](prescreen.md#trial-protocol). Use two geometric turns in every case, quadrature in potential longitude $s$. For each line independently, put $w=\iota_0-N+\delta$ and fit
$$
 b(s) \simeq a_0+\sum_{m=1}^8 a_m\cos(mws)+b_m\sin(mws).
$$
Weight the residual by $\sin^2(\pi s/S)$ on the interval $0\le s\le S$ before squaring. Fit the coefficients by linear least squares. Search $\delta\in[-0.02,0.02]$ on a five-point grid then by bounded scalar minimization between neighbors of its best point. This is a local frequency search about the known axial value. Recenter $s$ for conditioning, subtract and restore the line mean in the constant, and check conditioning, frequency shifts and boundary hits. Full angular origin information is unnecessary for this fit.

* **B** uses the residual in strength divided by the unwindowed line mean. This is the derivative-free baseline. **Y** fits $Yv=dv/ds$, $v=1/b$, on the same frequencies and with no constant term, since a time derivative of the target series has no constant. Its denominator uses $v^2$ with the same weight. This companion baseline requires just a first field derivative at the observation locations.
* **D** is the local two-parameter test with that same window. **D_flat** is the unwindowed version used for ranking previously. Both need the two variational columns along the orbit. The harmonic fits use the transform branch and requested integer. The two trajectory fits ignore them. As before, a time window from one starting section alone is not the uniform measure used in a rigorous volume bound.
* On each ring sum numerator and denominator integrals separately with initial flux weights. Use the same three Gauss weights in normalized flux on the ring mean squares. Also compare B and Y on the single outboard start per ring ($u=0$). Take the best score for each on the 17 candidates and compare with the [12-point reference RMS](decision.md#results) for both $E$ and the ordinary normalized off-line $b$ spectrum. Separately select by each method on the outer ring and evaluate by the earlier sampled peak $E$.
* The responses, objective norms and derivative costs differ. The short QA traces contain under one helical oscillation on these paths. Even at an excellent fit, high-order amplitudes and the optimized frequency can be imprecise on short arcs. This is a comparison of **selections**, not equal-cost optimization, trial counts in a new search, or transport.


## Two-turn results

**Numerical CLAIM, float64.** [Two-turn data](waveform.json), [refined](waveform_fine.json), [base](waveform.txt) and [refined](waveform_fine.txt) logs, [comparison](waveform_summary.txt). The excess in each column is relative to the optimum **of that column's reference**, maximized over the four paths. Score on the three interior rings for the two mean criteria. Independently choose by the corresponding edge score in the last column.

| Rank by | Core choices A–D, fine | Excess in RMS $E$ | Excess in RMS off-line strength | Edge choice excess in peak $E$ |
|---|---|---:|---:|---:|
| B | 10, 11, 11, 12 | 24.3% | 109.5% | 5.44% |
| Y | 10, 13, 14, 13 | 8.34% | 70.1% | 2.30% |
| D | 10, 15, 15, 13 | 1.48% | 18.7% | 0.385% |
| D_flat | 11, 15, 15, 13 | 0 | 18.7% | 0.256% |
| B, one start per ring | 10, 10, 11, 12 | 33.2% | 121.6% | 5.44% |
| Y, one start per ring | 10, 13, 13, 13 | 8.34% | 70.1% | 7.29% |

No search reached its frequency boundary. Maximum shifts were below 0.00711, with largest harmonic basis condition number below 1300 in the short QA traces and below 1.42 on D. Across resolutions the B and Y core picks were unchanged, D changed once, and D_flat never changed. For B, Y and D one edge choice each changed. Largest changes in the core scores were about 7.00%, 5.56%, 5.68% and 1.46% in the order of the four multi-line methods. Tapering alone changes the weighting materially. The comparison shows an advantage of the two-turn test **here**, for the cost of integrating variations. It is not evidence against the longer methods in M5 and M13.


## Longer comparison

Use exactly the same launch scheme, objective functions and frequency-search interval with **six** geometric turns instead of two. Use eight lines per ring and 192 panels per field period in the base mesh and 16 lines and 320 panels per period in the refined one, as passed to the [field-line tracer](prescreen.py). The weight entering each normal equation is the **square** of the residual window. The free frequency is fitted using B, then inherited by Y. Thus Y has not had an independent frequency optimization. These comparisons do not address a version in which every method has its own optimized time window or radial sampling plan.

**Numerical CLAIM, float64.** [Base](waveform_six.json), [fine](waveform_six_fine.json), [base log](waveform_six.txt), [fine log](waveform_six_fine.txt), [comparison](waveform_six_summary.txt). Same definitions as for the two-turn results.

| Rank by | Core choices A–D, fine | Excess in RMS $E$ | Excess in RMS off-line strength | Edge choice excess in peak $E$ |
|---|---|---:|---:|---:|
| B | 10, 16, 14, 12 | 5.49% | 17.7% | 16.90% |
| Y | 10, 14, 14, 13 | 2.65% | 44.6% | 2.30% |
| D | 11, 15, 15, 13 | 0 | 18.7% | 0.256% |
| D_flat | 11, 15, 15, 13 | 0 | 18.7% | 0.256% |
| B, one start per ring | 12, 16, 14, 13 | 1.73% | 17.7% | 16.90% |
| Y, one start per ring | 12, 15, 14, 14 | 2.06% | 18.7% | 0.857% |

All choices were stable between grids. The largest relative change in any of these scores was below .446%. Every frequency shift was below .000486 in magnitude and the condition numbers were below 1.475. The smallest runner-up gap among the multi-line trajectory tests was only .079% on the outer ring. D and D_flat picked the same candidates here, though D_flat could overshoot the intended RMS by 12.74%. Guessed ellipses and start weights matter.

Six turns help the simple harmonic comparisons substantially for the core means. Even a **single** line per radius did well on this small four-path test, beating the multi-line harmonic versions on worst RMS $E$ regret. That option is attractive if field evaluations are expensive. The taper, different norms, narrow path family and absence of an equal-cost benchmark prevent claiming an overall advantage for the trajectory test. In particular the latter was designed for $E$, and the six-turn B comparison now has a slightly smaller worst excess for off-line strength.

### Reproduction

Use the field paths of [decision](decision.md), and [waveform.py](waveform.py). All six commands use the repository root.

~~~sh
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/waveform.py
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/waveform.py --fine --out waveform_fine.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/waveform.py --summary waveform waveform_fine
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/waveform.py --turns 6 --out waveform_six.json
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/waveform.py --turns 6 --fine --out waveform_six_fine.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/waveform.py --summary waveform_six waveform_six_fine
~~~
