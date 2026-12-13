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

