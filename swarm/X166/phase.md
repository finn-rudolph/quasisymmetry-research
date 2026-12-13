# Does the finite-width calculation earn its cost?

## Protocol

The [32-bounce comparison](orbit.md#thirty-two-bounce-comparison) used a finite-width score with a specified pitch measure and duration, and a different local-drift proposal chosen over three radii and a smaller band. Is the gain due to the choice of radii and pitch weights, including precession between bounces, or computing the radial motion **within** a bounce? This is a follow-up chosen after that comparison. I will compare the 32-bounce tip step with two further optimizations. Use the same $s_0=.50$, $\eta$, pitch range and uniform weights as for tip, the same 32 source coordinates, same three-surface interpolation of the signed perturbations, same large length budget and tangent constraints. Use the same nonlinear restoration and run the same maximum and all-tip excursion checks in a separately refitted field. Use the proposals **without** the two additional predicted-score caps in this comparison, to test what each isolated criterion buys. If precession with zero-width input suffices at these settings, prefer the cheaper formula for further trials here.

1. **Kick only.** Use the local first variation for one full radial increment, inferred from [horizon (3)](horizon.md#3-shrinking-the-phase-per-bounce). For $k>0$ put $b_k^{(0)}=2\eta A_{1,k}/|w|$, $a_k^{(0)}=b_k^{(0)}/2$. A common unit phase from the initial mirror was dropped since it cancels in the score. In [tip (3)](tip.md#1-formula-and-proof) use these values and $z_k=1$. This is equivalent for minimization to minimizing the uniform-pitch mean square of the **full-bounce increment**. It matches the width score's radius and pitch choices, including the time spent in one bounce. It has no precession decorrelation.
2. **Local with advance.** Use exactly these same two increments and take $z_k=\exp[ik\eta d(q)]$ with $d=2Z_0/(w|w|)$ from [horizon (3)](horizon.md#3-shrinking-the-phase-per-bounce). This takes the small-width approximation for a single bounce but then retains the finite polynomial for **32** bounces. The kick on each half receives no phase change *within* its own period. There is no reason this works for large $k\eta d$. It is a deliberately simple baseline.

Both proposals can use just the launch surface and its radial derivatives for the background, without integrating an orbit. Use the same three-surface sensitivity interpolation as for tip for comparability. Compare each to joint and to the **uncapped** finite-width tip on the same trajectory grid. Also record changes in the model forecasts made from the same linear step. This is neither a tuning of the original tip criterion nor an assessment of costs in an independent code. Here the magnetic field and equilibrium sensitivity computation can be far more costly than the choice between these response formulas.

## Reproduction

Use the cache from [redesign](redesign.md#replay), [all restored designs](transfer.md#new-steps) and [both orbit resolutions](orbit.md#reproduction). The extra control steps use a separate file. They leave the earlier comparisons unchanged.

~~~sh
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/phase.py
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/phase.py --grid fine --nq 192 --out phase_steps_fine.json
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/reversal_design.py --restore phase_steps_fine --grid fine --names kick advance --labels 2048 --out phase_restored.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/step_audit.py phase_steps phase_steps_fine --restore phase_restored
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/orbit.py --grid base --turns 32 --file phase_restored --names kick advance --lines 12 --pitches 48 --out phase_orbit_base.json
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/orbit.py --grid fine --fine --turns 32 --file phase_restored --names kick advance --lines 20 --pitches 96 --out phase_orbit_fine.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/phase_audit.py
~~~

## Matched control for several launch settings

A second control addresses the actual recommendation from [the transfer study](transfer.md). The following specification precedes both local-control optimizations. Match **all twelve** training settings, per-setting normalizations, caps at 110% of the original predicted joint scores, training sensitivity interpolation, budget, restoration, then **all eight** verification settings of that study in each family. Change only the single-bounce input in the score to **local with advance** above. Evaluate its projected strength and derivative from the actual launch surface of the starting fit. Hold $b_*$ and physical $\eta$ fixed across launch radii. The local routine internally normalizes by each launch surface's $B_{00}(s)$ so it must also use $\eta b_*/B_{00}(s)$ and divide the interpolated spectrum perturbation by that same local strength scale. The physical $s$ derivative is taken with this normalization held fixed. The width factor in each training setting multiplies $\eta$ as before.

Compare all-tip and maximum-displacement RMS at each setting, plus geometric means and worst ratios. An extra term with little gain relative to this baseline has a weaker claim on computing time. The set of families, operating points and metrics is the one already examined. No new validation set is claimed.

[Code for the proposal](phase_range.py), [tracking](stress.py), [comparison](phase_range_audit.py). The new track files only contain these extra proposals. Use the earlier [range and comparison files](transfer.md#new-steps) unchanged.

~~~sh
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/phase_range.py
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/phase_range.py --grid fine --nq 192 --out phase_range_fine.json
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/reversal_design.py --restore phase_range_fine --grid fine --names local_range --labels 2048 --out phase_range_restored.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/step_audit.py phase_range phase_range_fine --restore phase_range_restored
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/stress.py --file phase_range_restored --names local_range --out phase_stress.json
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/stress.py --file phase_range_restored --names local_range --grid fine --fine --lines 12 --pitches 56 --out phase_stress_fine.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/phase_range_audit.py
~~~
