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

## Matched nominal results

**Numerical CLAIM.** See the [base steps](phase_steps.json), [fine steps](phase_steps_fine.json), [restored steps](phase_restored.json), [solver and step checks](phase_steps_summary.txt), [base trajectories](phase_orbit_base.json), [fine trajectories](phase_orbit_fine.json) and [comparison](phase_summary.txt). The last file uses the original [joint and finite-width results](orbit_fine.json). The fine ratios below are **measured after correction**, with the joint step as reference at each window.

| Field and step | One bounce, all tips | Eight, all tips | 32, all tips | 32, max per launch |
|---|---:|---:|---:|---:|
| QA0 kick | .97790 | .97682 | 1.05233 | 1.06114 |
| QA0 local with advance | 1.54679 | .92030 | .66340 | .70098 |
| QA0 finite width | 1.56523 | .92365 | .66336 | .70184 |
| QH0 kick | .96567 | .97069 | .99497 | .99805 |
| QH0 local with advance | 1.46241 | 1.32300 | .76809 | .80743 |
| QH0 finite width | 1.46426 | 1.32418 | .76812 | .80762 |

At 32 bounces the cheaper local-with-advance choice was within .007% in all-tip RMS and .124% in maximum-excursion RMS of the finite-width one. Its **field step** differed from that step by 1.14% QA0 and .0912% QH0 of the common budget. The local prediction over the six steps printed in the audit, divided by the all-tip outcome, ranged from 1.004 to 1.012 QA0 and .9995 to 1.012 QH0. The [time-continuum approximation](horizon.md#6-a-finite-duration-limit-with-cheap-inputs) also did well on these same steps, with ratios from .991 to 1.003. No step was fitted to the latter approximation. Ignoring the advance overpredicted the same RMS by factors 2.70–7.14 QA0 and 1.29–2.66 QH0. The kick and advance forecasts of their own optimized steps use the uncorrected linear proposals. Those of the other steps use their corrected coefficients.

For the four controls, the largest relative change of the field step between grids was $3.90\,10^{-9}$ and the largest normalized estimated optimality gap $5.38\,10^{-8}$. Correction changed the steps by up to .341% of the budget, with final equality residuals below $1.05\,10^{-11}$. The two extra proposals per family had changes on refinement below .048% and .141% for all-tip and maximum-excursion RMS at 32 bounces. The nominal measurements cannot establish an advantage to either of the nearly tied proposals.

The [local fine kernels](phase_steps_fine.txt) including kick, advance and the time-continuum control took .62 s QA0 and .69 s QH0 after 3.48 s and 5.74 s of surface setup. [Building the finite-width kernels](tip_steps_fine.txt) at several durations took about 4.1 s and 4.3 s after 11.1 s and 19.5 s of setup. These are single observations with different sets of auxiliary calculations, on a shared workstation. They exclude the common sensitivity calculations. For the nominal test I would use the local approximation with phase advance in a first search and check the full orbit on finalists.

## Results on the held launch settings

**Numerical CLAIM.** [Base](phase_range.json), [fine](phase_range_fine.json), [restored](phase_range_restored.json), [step checks](phase_range_steps_summary.txt), [base tracks](phase_stress.json), [fine tracks](phase_stress_fine.json), [comparison to joint and to the finite-width step](phase_range_summary.txt). The two control designs used only local estimates of the phase and the half and full shifts. These are 5,376 additional launches on the fine mesh. The table gives geometric mean / worst over the eight verification settings per family, comparing each measured RMS to the joint choice at that same setting.

| Proposal | QA0 all tips | QA0 max | QH0 all tips | QH0 max |
|---|---:|---:|---:|---:|
| Capped range, local with advance | .89338 / .98835 | .89557 / .97518 | .94457 / .99921 | .94270 / .99772 |
| Capped range, finite width | .89343 / .98850 | .89563 / .97532 | .94454 / .99940 | .94267 / .99790 |

**At these inputs, including radial motion within the projected bounce made little difference to this design decision.** On the fine grid the two proposals' RMS values differed by at most .030% relatively on **both** measures over all settings. The restored steps differed by .0459% QA0 and .0320% QH0 or less of the common field-change budget. Changes on refinement reached .29% for the local control's raw all-tip RMS and .57% for maximum-excursion RMS. The paired local-to-finite-width ratios were more stable, changing by less than .0023%. The underlying field fits and orbit approximations are shared, and at the tightest comparison each proposal is practically tied with joint.

The local control's field-step change under quadrature refinement was below $4.5\,10^{-8}$ relatively. Its normalized solver gap was below $7.4\,10^{-8}$. Nonlinear restoration changed its length-normalized vector by up to .321%, with absolute residuals below $4.2\,10^{-12}$. Both controls reached the $E$ cap in the linear model, with predicted middle drift at 1.030 and 1.002 times joint respectively.

The [fine local design logs](phase_range_fine.txt) show about 2.1 s and 2.2 s for kernel assembly, with total times of 10.0 s and 15.5 s including fits and step selection. The [finite-width design](range_steps_fine.txt) used about 28.8 s and 38.3 s total. All use the same **previously calculated** sensitivities. Timings on a shared workstation are indicative. The small score differences and computational savings point toward starting with a constrained local phase calculation in this regime. [The signed-width argument](advance.md#why-use-the-discrete-phase) explains why that can work. [Radially changing phases](radial_phase.md) and larger widths can defeat it.
