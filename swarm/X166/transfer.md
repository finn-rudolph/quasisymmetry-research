# Changing launch radius, width and horizon

## Protocol after the first trajectory test

The initial [32-bounce comparison](orbit_base_summary.txt) favored the [finite-width response](tip.md) in both fields at its intended launch radius and width. The short-horizon winner differed. I will test transfer to radii and widths unused in making those decisions. I will also compare one further **capped** proposal covering a range of widths, radii and durations. The following choices were made before running the new optimizations or trajectories. They are methodological choices, not physical operating tolerances.

1. **Fixed designs.** Use the larger-budget fields with nonlinear restoration. Keep the original physical flux, $b_*$, phase convention, charge sign and input $\eta$ per case. Compare the two-term, radial response, joint, two reversal proposals and two mirror-point proposals. No score gets a larger field-change budget.
2. **One extra proposal per initial field.** Keep the same two caps on $E$ and radial response as the capped reversal and tip designs. Make a single objective using three launch fractions $s_0=.30,.55,.80$, two widths $0.65\eta,\eta$ and two horizons 8 and 32. Take the equally weighted mean of the twelve **squared** responses (3) of [tip](tip.md#1-formula-and-proof), each divided by its starting value squared. The normalization makes a reduction at the smaller width count too. Use exactly the previous signed spectrum sensitivities at $.25,.60,.90$ interpolated in $\sqrt{s}$. Require the projected orbits to stay inside the interpolation bracket. Call this proposal **range**.
3. **Check independently of the proposal calculations.** Track the actual finite-width model separately in each refitted candidate, at $s_0=.35,.65$, each with $\eta/2$ and $\eta$. Use the same extended band, uniform label and turning-height sampling and both 8 and 32 bounces. These are eight combinations. The two questions are whether a choice transfers beyond its nominal launch and whether taking more launches into account in training improves the decision. Compare both RMS over all tips and RMS of the largest excursion per launch. As a summary only, report the geometric mean of each proposal's ratios to the original joint choice over the eight combinations, with the worst ratio separately. This keeps the measures dimensionless and weights the smaller excursions too.
4. Compare resolutions and keep all failures. It is still a small study of nearby vacuum fields. The design space, reference widths and bands come from earlier tests. Sampling choices can influence estimates, especially for a largest excursion. No success here predicts an alpha loss fraction.


## New steps

**Numerical CLAIM, float64.** [Code](range_design.py), [base](range_steps.json), [fine](range_steps_fine.json), [restored](range_restored.json), [audit](range_steps_summary.txt). Between 72 and 144 pitches and 448 and 896 nodes per half period with a changed projection grid, field steps changed by at most $1.23\,10^{-6}$ relatively. The largest estimated solver gap for the averaged squared cost was $7.92\,10^{-8}$ of initial. The projected orbits on both grids stayed between $s=.2666$ and $.8441$. Both new steps saturated the cap on $E$. Predicted interior drift relative to joint was 1.031 and 1.002. Nonlinear restoration changed them by at most 0.321% of their lengths, with absolute equality residuals below $4.2\,10^{-12}$.

Run after the steps in [second](second.md) and [tip](tip.md). [merge_steps.py](merge_steps.py) simply combines the [eight restored steps](all_restored.json) per family.

~~~sh
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/range_design.py
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/range_design.py --grid fine --nq 144 --half 896 --tol 2e-12 --out range_steps_fine.json
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/reversal_design.py --restore range_steps_fine --grid fine --labels 2048 --names range --out range_restored.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/step_audit.py range_steps range_steps_fine --restore range_restored
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/merge_steps.py
~~~
