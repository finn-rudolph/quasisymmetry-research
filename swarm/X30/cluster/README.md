# X30: unresolved all-eta generic coefficient problem

This is a prepared external-compute handoff. No cluster job has been submitted.
The local lane used one process, cores6--11 and at most4GB. Its corrected
generic msolve run ended with native rc=-11 at299s; this is no mathematical
decision. `../result.md`, when present, is the final evidence summary.

## Mathematical target and scope

Decide the retained base, first-harmonic and doubled-harmonic quadratic P5
equations about a unit circular base, stellarator symmetry, nonzero eta and
nu, pure mode2 first curvature/torsion variation, and particular beta branch.
Use x=nu^2, y=eta^4, w=eta^2*tau1/nu. Physical data require x,y>0.
The main h chart uses the nonzero guard

    x*y*(2y-1-w)*(2y-2-w)*(y-1-w)*[x(y-1)(3y-2w)-y].

All first profile data have already been eliminated exactly. The input has
six variables(sat,h,p,w,x,y), seven equations, and a fully expanded saturation.
The source and independent reduction audit are `../runs/generic_h.json.gz`,
`../generic_h_export.py` and `../audit_generic_h.py`. The exact-Q solver input
is `../runs/generic_h.ms`. A positive-dimensional or finite complex necessary
set is not a real axis, and no truncated formal point is an exact field.

The lower D1/D2/D3 divisors have separate Q exclusions. Z=0 is a separately
retained chart. The pressure-leading E=y-1-3w divisor is also explicitly split
in the module reduction. Do not discard these charts by a generic division.

## Direct modular job from a clean repository checkout

The committed input `../runs/resume_generic_full_safe32003.ms` is already
reduced coefficientwise modulo32003. Its `.coefficient_audit.json` records
the source hash, exact reduction and independent literal roundtrip. Use this
safe input, not the large unreduced integers with only a changed characteristic.
The installed msolve reader has a documented counterexample for that pattern:
`../resume_generic_parser_issue.md`.

On an allocated cluster node with msolve available, from the repository root:

    bash swarm/X30/cluster/run_generic.sh

Alternatively run the complete five-minor generic module formulation:

    bash swarm/X30/cluster/run_generic.sh module

This uses `../runs/resume_generic_minors_safe32003.ms`, four variables and
six equations,1.64MB. It retains original g and E!=0 in the saturation.
All five modular determinants were computed with exact fraction-free
division; the90 source matrix coefficients and five polynomial dictionaries
were independently checked, and105 scalar determinant comparisons passed.
Those scalar comparisons are sample checks, not a full multivariate
determinant-identity certificate. The local safely reduced solve timed out
at90s. A second run capped600s ended with native rc=-11 after283.52s,
at about109000 rows and206000 columns, without a basis or decision.
Its E=0 complement is retained separately in
`../resume_generic_review.md` and cannot be discarded from the full problem.

The script uses the allocated SLURM CPU count, a three-hour timeout, and saves
small logs/status/answer files under `swarm/X30/cluster/runs/`. The scheduler's
memory allocation controls memory; no local4GB override is attempted here.
Choose the node allocation externally. The script refuses to launch without
SLURM_JOB_ID, to avoid accidentally running this uncapped job on the swarm host.

Expected successful output is either a completed basis/leading ideal or a
solver diagnostic. A finite-field unit ideal is a CLAIM; a Q exclusion needs
an exact independently checkable certificate. If a finite-field zero remains,
evaluate it directly in the input and retain the guard values. Do not infer
characteristic-zero existence merely from finite-field points.

## Smaller exact formulations

`../resume_generic_review.md` proves a15-by6 coefficient-module reduction on
E!=0 and a10-by4 reduction on E=0 with its additional pressure-leading
complement retained. The scripts `../resume_generic_determinants.py --batch`
and `../resume_generic_E0module.py --minors` export necessary minor equations.
Their outputs and completed/failed local probes are indexed in NOTES/result.
Only invert the stated guard factors. A kernel vector of the module need not
have the required monomial form, so a nonempty minor ideal is inconclusive;
an independently certified empty necessary ideal would exclude its chart.
