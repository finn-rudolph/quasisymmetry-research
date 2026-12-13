# X166 reading and reproduction guide

Start with [the design assessment](result.md). Each note gives its assumptions and links its evidence. All new mathematical deductions await external review. Floating-point results are internally checked numerical claims. References to independent verification in earlier rounds apply only to those earlier results.

## Calculations to try on other equilibria

| Quantity | Required data | Calculation |
|---|---|---|
| Suitability of a single well over a pitch band | Transform and signed Boozer strength on a surface | [Crossing count](topology.md), [well_count.py](well_count.py) plus metric.py, [example](example.json) |
| Which pitches to include | Same data and one desired central fractional height | [Adaptive interval](topology.md#which-heights-can-be-used-on-every-phase), [well_band.py](well_band.py) plus the preceding files |
| Drift in a chosen pitch band, $D_{\rm lin}$ | Transform and signed Boozer strength on one surface, regular projected well | [Instructions](use.md), [metric.py](metric.py), [example input](example.json), [output](example.txt) |
| Mirror shifts with local phase advance, $D_{\mathrm{advance}}$ | Same local data, projected radial derivatives, shear and vacuum particle inputs | [Instructions and error claim](advance.md), [advance.py](advance.py) plus metric.py, [example input](annulus.json), [output](advance_example.txt) |
| Mirror shifts, $D_{\rm tip}$ | Vacuum longitude, spectra and transform across an annulus, particle and launch data, number of bounces | [Instructions](mirror.md), [mirror.py](mirror.py) plus metric.py, [example input](annulus.json), [output](annulus.txt) |

All take full toroidal indices. The last three return gradients that keep the backgrounds fixed. Each user must provide their own equilibrium and its sensitivities for design optimization. The synthetic examples require no M13 data, source cache, compiled kernels or orbit files.

## Theory by question

* **What does minimizing the two-term metric measure?** [Primary comparisons](practice.md), [two-term identity and pressure](diagnostics.md), [winding](helicity.md).
* **When is finite-order breaking forced?** [Fixed smooth disk](core.md), [refining the statement for reoptimized vacuum fields using field-line data](tracing.md), [reduced period](period.md), [ordinary strength errors](strength.md), [area moments at resonant return](area.md).
* **Can a field-only fit reject a design?** [Lower bound](tracing.md#1-field-line-data-without-a-fitted-surface), [helicity via a mean transform](target.md), [section action](action.md).
* **Can bounce averaging hide the leading error?** [Drift measure](drift.md), [first variation and pitch lemma](response.md), [stability under changing disks](stability.md), [cancellation examples](controls.md), [angle at a reversal](precession.md).
* **Does width wash out the obstruction?** [Flux equations](orbit.md#equations-and-internal-checks), [fixed-disk theorem](orbit_order.md), [finite-horizon response](tip.md), [two spectra invisible to per-surface norms](radial_phase.md), [large-count limits and nonlinear error](horizon.md).

## Replaying numerical choices

Use the commands in each linked note from the repository root, one job at a time. The names below identify the relevant stages in dependency order. A rerun may change small rounding errors and timings. Each stage's numerical claims use the committed evidence, even if a later comparison selects only a subset.

1. [Pilot and source tables](pilot.md) explain the two vacuum families. All experiments draw on the same [source inputs](source_tables.json), [metadata](trace.py) and [evaluator](sources.c). The original four [paths](decision.md) use these inputs. The [line fit](lsfit.md), [pre-screen](prescreen.md), [harmonic comparator](waveform.md), [action](action.md) and [local drift](bounce.md) tests on these paths use the same physical flux per path.
2. [Constrained steps](redesign.md#replay) train on three radii per starting field, then test four other radii. For optimization reruns retain the two scratch arrays from the fine step with the cache flag. The commands are in the replay section, SHA-256 in [the log](redesign_steps_fine.txt). The arrays are regenerated locally. Reading proposals or tracking already restored designs needs no cache.
3. [Angle and restoration](second.md) use the fine linear steps. The precession comparisons before restoration and the two reversal steps are available first. Then [tip](tip.md#3-training-and-checks) uses the same cached sensitivity basis. [Range](transfer.md#new-steps) reuses that basis on multiple launches. Merge the restored step files as specified there to obtain [the collection](all_restored.json) for later tests. The angle comparisons **after** restoration use this collection.
4. [Orbits](orbit.md#reproduction) examine the nominal launch, [transfer](transfer.md) tests other settings, [physical space](euclidean.md) checks the model against direct source integration, and [local controls](phase.md) separate the effect of precession from orbit width. These compare finite trajectories. They do not use the final particle positions to choose the tested steps.

[M182's separate test](../M182/result.md) concerns the [frozen local drift calculation](../M182/PROTOCOL.md) only. The [crossing-count comparison](topology.md#checks-on-synthetic-data-and-public-equilibria) reuses M182's public inputs to challenge a sampling assumption, with [specific HSX witnesses](topology.md#direct-four-root-witnesses-in-hsx) and a [pitch margin derivative](topology.md#a-differentiable-limit-on-a-design-step). [X167's accepted result](../X167/REVIEW.md#L87) concerns smooth pressure equilibria on which only a subset of the tori are required to have exact QS.

### Interpreting runs

Outputs are under this directory. For data files the text log usually shares the JSON stem. Audit files printed by the included Python scripts recompute statistics from the committed JSON. Timing fields are observations on a shared machine. The large training cache is omitted by design. A different source, new torus solver, different reference radius or a change in angular conventions can alter both spectra and scores. Convergence of one numerical integral is insufficient for any physical conclusion.

Run the [local evidence audit](audit_links.py) with the following command. It checks local links, Markdown heading targets, Python and JSON syntax, file sizes and the recorded SHA-256 hashes when the optional cache is present. The [saved output](links.txt) records these checks. It does not test external URLs or verify arguments.

~~~sh
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/audit_links.py
~~~
