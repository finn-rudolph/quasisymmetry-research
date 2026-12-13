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

### Tracking commands

[Tracker](stress.py) and [audit](stress_audit.py). This uses 8 lines and 32 midpoint heights per combination on the [base mesh](orbit.md#orbit-implementation), 12 lines and 56 heights on the fine mesh. Choose the same angular shifts and time steps as the corresponding main runs. Each integration through 32 bounces also gives the shorter eight-bounce result.

~~~sh
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/stress.py
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/stress.py --grid fine --fine --lines 12 --pitches 56 --out stress_fine.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/stress_audit.py stress stress_fine
~~~

## Outcomes away from the nominal launch

**Numerical CLAIM**. [Base](stress.json), [fine](stress_fine.json), [base summary](stress_summary.txt), [joint audit](stress_check_summary.txt). The fine run covered 43,008 launches, 672 for each of 64 distinct choices of field and initial conditions before sampling pitch and phase. Both durations on each launch are read from the same trajectory. The two starting families are the same as in training. These are controlled comparisons, not 16 independent designs.

The table gives **geometric mean / worst** of the eight relative RMS values within each field. All denominators refer to the joint proposal *at the same radius, width and duration*. Max refers to the largest absolute displacement at the sampled mirror points of each launch, followed by RMS across launches. The worst column statistic instead takes the worst of the eight RMS ratios.

| Proposal | QA0 all tips | QA0 max | QH0 all tips | QH0 max |
|---|---:|---:|---:|---:|
| Two-term | 1.084 / 1.128 | 1.082 / 1.125 | 1.341 / 1.433 | 1.343 / 1.438 |
| Local response | .990 / 1.062 | .993 / 1.066 | 1.092 / 1.152 | 1.103 / 1.169 |
| Joint | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 |
| Reversal | 1.913 / 2.558 | 1.928 / 2.489 | 2.163 / 2.251 | 2.145 / 2.238 |
| Capped reversal | 1.101 / 1.177 | 1.099 / 1.174 | 1.070 / 1.094 | 1.068 / 1.095 |
| Tip | .897 / 1.223 | .921 / 1.175 | 1.094 / 1.485 | 1.089 / 1.472 |
| Capped tip | .902 / 1.024 | .905 / 1.011 | .962 / 1.134 | .957 / 1.129 |
| Capped range | **.893 / .989** | **.896 / .975** | **.945 / .9994** | **.943 / .998** |

The 32-bounce tip choice transferred unevenly. Split the all-tip ratios by horizon. Their geometric means for QA0 at 8 and 32 were 1.067 and .753, for QH0 1.353 and .884. Capped range instead had .951 and .840 for QA0, .974 and .916 for QH0. At 32 alone the single-setting criterion has a real advantage on this mean. For uncertain horizons or a shorter duration it is risky. I would test a range of inputs in a new design and guard the training symmetry error. The use of a geometric mean here is just a reporting convention. Training range minimized a different, explicitly given arithmetic mean of relative **squares**.

The lowest proposal per setting stayed unchanged on both grids for each statistic. Capped range attained 7 of 16 such minima on either statistic. It was below joint on both grids in every setting, with the **smallest difference much smaller than the grid changes**. This is not evidence for strict dominance. In QA0, between-grid changes in relative terms for the raw all-tip and maximum-excursion RMS reached 0.51% and 1.25%. In QH0 they reached 6.95% and 6.81%, in the reversal-only step. The median changes were below 0.19% for either statistic in each family. All fine-grid energy and momentum residuals were below $1.7\,10^{-10}$ and $3.4\,10^{-11}$ respectively. All trials reached 32 bounces.

### Narrowest margin

The closest range–joint comparison for the all-tip RMS was QH0 at $s_0=.65$, half width and eight bounces. Range divided by joint changed from .99621 to .99940. I chose this one comparison **after** seeing the table for further resolution. Use 10 radial nodes, $96\times448$ spline knots, steps parameter 448, and vary both the number of labels and their offset, as well as the number of midpoint heights. Keep field, charge, spectrum cuts and width fixed. This test cannot affect the chosen steps.

~~~sh
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/close.py
~~~

**Numerical CLAIM.** [Log](close.txt) and [numbers](close.json). The higher-resolution all-tip ratios were .999659, .999709 and .999710 for $16\times96$, $24\times192$ and $32\times384$ labels and heights. The corresponding maximum-excursion ratios were .997932, .998230 and .998128. The sign persisted in these checks. A .03% difference has very little weight in my recommendation. The tests share the field representation and the chosen set of pitches.
