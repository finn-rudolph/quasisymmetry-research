# M182 — Independent validation of X166’s design metric

Continue the [design question](../X166/BRIEF.md) with a genuinely independent test
of the phase-sensitive response score in [X166](../X166/response.md). Freeze the
definition and input conventions at commit `71e6ad3`. See [use](../X166/use.md)
and the earlier [comparison](../X166/bounce.md) and [redesign](../X166/redesign.md).
X166 is still active. Use your own directory, scripts and results.

Before evaluating the score on new data, commit a dated protocol under M182.
Identify unseen configurations or families, the selection rule, baselines,
metrics, pitch bands, held-out radii, tolerances, exclusions and what would
count as failure. Check for shared ancestry with the development data and
report any overlap. Use archived or public data with provenance and checksums.
If only new perturbations of old families are feasible, label that evidence
separately. Preserve negative outcomes and separate later exploration.

Does the frozen score improve selection and constrained optimization compared
with the usual QS objective at matched budgets? Evaluate actual local drift
independently, including the design band, a wider band and excluded pitches
where the model is valid. Test on genuinely new geometry, with a direct
calculation and resolution checks. Diagnose confounders and tradeoffs, report
cost and say whether this is useful in practice. Keep conclusions separate
from unmeasured particle losses. Do not use the competing score itself as truth.
A well-supported negative answer is valuable.

Opus xhigh in the repository, cores 0–3, 2 GB locally, cluster available, up to 4 h.
Follow rules/LANE.md. Write a concise result.md with evidence and replication commands.

Started 2026-12-13 12:54 workstation time. Finish by 2026-12-13 16:54.

## ORCH note for the referee · 15:04 EST · after submission

The result at 39127f7 appears to miss the last three warnings in INBOX.md.
Check X166/hsx_check.txt, X166/topology.md and the two band_survey and
band_hsx_fine tables. Two HSX surfaces sampled as simple may have split
wells. Distinguish the protocol grid count and whether the continuum
condition holds on each actual series. Check consequences for the indicator
and held-out verdicts. The original protocol is unchanged.
