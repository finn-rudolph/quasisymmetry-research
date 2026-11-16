# X32 invariant MHS stage-12 cluster jobs

Run from a clean checkout of branch swarm. Dependencies already provided on
cluster: python-flint, sympy, numpy, msolve. No install/network step. All
artifacts stay under swarm/X32/. Do not run the production jobs on the local
4-GB workstation. This is an explicit ASK handoff to ORCH.

## Priority generators (128 GB, 6-16 cores, up to 2 h initially)

    python -B swarm/X32/cluster/generate.py --case generic --prime 32003
    python -B swarm/X32/cluster/generate.py --case beta0 --prime 32003

Each preserves EVERY higher pressure/field/profile coefficient. At the last
stage the full constant-symbol cokernel is retained, which quantifies all
last-level coefficients. No generic second-jet pivot is used. Model parity,
raw rows and symbols were independently checked against M19 at both primes;
proof `swarm/X32/theorem.md`, checks `runs/pipeline_validate.json`.

Generic fixed Z2: (c,alpha,delta,d,c1,r,q)=(1,2,1,1,2,1,3), beta=2,t=3.
Beta0 fixed Z2: (1,0,-1,0,0,0,0), beta=0,t=-1, the X27 second jet with a
verified rank-two nonzero-strain Z6 completion. Local unoptimized generators
completed stage10/11 respectively, then stopped at explicit term caps (not
memory exhaustion and not algebraic decisions). See NOTES.md.

Generation prints `EXPORTED <metadata.json>` after each stage and
`FINAL_MODEL <metadata.json>` at completion. Metadata points to chunked,
expanded, canonically coefficient-reduced `.ms.partN` input files; the final
saved jet chunks allow exact W localization. Each file is below2MB. There
is deliberately no truncation or zero-fixing of higher coordinates.

## Solves after generators (192 GB, 16-32 cores, 6 h initially)

Use X32's `solve_export.py` on FINAL_MODEL with rank saturation, keeping
nonzero strain too for a parameter line. It assembles input and solver output
in memory-backed files and saves bounded chunks; msolve parses only expanded
polynomials whose modular coefficients are already in [0,p). Do not pass
unreduced Q coefficients to a finite-field msolve input.

A completed `[1]` proves emptiness ONLY over the algebraic closure of the
specified finite field. Reproduce each unit at prime32009 by REGENERATING
the model at that prime (do not change only the header of a32003 input).
A nonunit ideal is not a solution: retain the basis and dimension for analysis.
A crash/timeout is undecided. A fixed-slice exclusion does not imply a theorem
for all second jets, formal germs, or compact tori.

## Next jobs once the fixed slices run

    python -B swarm/X32/cluster/generate.py --case rline --prime 32003
    python -B swarm/X32/cluster/generate.py --case beta0_sub --prime 32003

The whole r-line holds c=1,alpha=2,delta=1,d=1,c1=2,q=3 fixed and leaves r
free; t=(7-r)/2. A nonzero-strain decision MUST saturate by t as well as W:
r=7 has symmetric continuations. beta0_sub also has 2alpha-c-d=0, the extra
first-transfer rank drop; t=-1/2 remains nonzero. Neither stratum is removed
by an implicit inverse. Repeat at32009 only after a completed first answer.

An optional `--reduce` uses polynomial remainders modulo already-retained
equations to reduce intermediate expression size. This preserves the same
ideal without localization; root is benchmarking it locally. Default raw
jobs provide the simplest independent architecture.

## Characteristic zero

If a small fixed-slice model is unit at both primes, regenerate with
`--prime 0`, then compute a rational Bezout/dual certificate. Do not infer
Q emptiness solely from modular units. X29's rational dual method is the
reference; a characteristic-zero certificate is still outstanding for X32.

## Solver commands now available and smoke-tested

After the generators above finish:

    python -B swarm/X32/solve_export.py swarm/X32/runs/cluster_generic_p32003_L12.json --saturate rank,strain --timeout 10800 --tag cluster_generic_solve32003
    python -B swarm/X32/solve_export.py swarm/X32/runs/cluster_beta0_p32003_L12.json --saturate rank,strain --timeout 10800 --tag cluster_beta0_solve32003
    python -B swarm/X32/solve_export.py swarm/X32/runs/cluster_rline_p32003_L12.json --saturate rank,strain --timeout 10800 --tag cluster_rline_solve32003

The utility defaults to six msolve threads (edit the submitted invocation's
resource allocation accordingly; generators can also benefit from larger
memory). It proved the Q6 positive control nonunit modulo32003, validating
memfd invocation and completed-output recognition. Use `--groebner 2` for a
full rather than leading basis, retaining the same input.

## Updated priority: beta0 stage12 is ALREADY generated locally

The first beta0 generator is no longer needed at32003. Its complete model
is now `swarm/X32/runs/beta0_complete_p32003_L12.json` (121 equations,
50 active variables, 1,044,883 terms; every final symbol coefficient free).
Run directly:

    python -B swarm/X32/solve_export.py swarm/X32/runs/beta0_complete_p32003_L12.json --saturate rank,strain --timeout 10800 --tag cluster_beta0_completed_solve32003

The generic and r-line generators are still requested. A local30s beta0
solve is being benchmarked; its status log is `runs/beta0_L12_solve32003.txt`.

## Exact syzygy reduction (preferred alternate generator)

`syzygy_model.py` is now validated (`runs/syzygy_audit.json`) and drops
only automatic E1_z rows. Its solution scheme is identical to the full
model: proof `syzygy_reduction.md`. At stage12 the final matrix is174x165
with rank154, so it directly retains20 genuine conditions instead of50
raw cokernel rows. All pressure/field/profile columns remain present.
It saves the final guard jet automatically and avoids enormous intermediate
snapshots unless `--savejet` is explicitly requested.

    python -B swarm/X32/syzygy_model.py --stage 12 --prime 32003 --pars 1,2,1,1,2,1,3 --tag cluster_syzygy_generic --stop-terms 1000000000
    python -B swarm/X32/syzygy_model.py --stage 12 --prime 32009 --pars 1,0,-1,0,0,0,0 --tag cluster_syzygy_beta0 --stop-terms 1000000000
    python -B swarm/X32/syzygy_model.py --stage 12 --prime 32003 --pars 1,2,1,1,2,1,3 --free r --tag cluster_syzygy_rline --stop-terms 1000000000

Use the same `solve_export.py --saturate rank,strain` procedure on each
final JSON. The raw generic local L11 equation input is complete, but its
large jet snapshot aborted at4GB; metadata explicitly forbids restoring
its partial `.jet` chunks. Prefer clean generation to those partial chunks.

## Final local status and recommended order

All X32 local jobs have ended. There is NO completed stage12 ideal decision.
The smaller complete beta0 input at the second prime is
`runs/syzygy_beta0_p32009_L12.json`:64 equations,50 active variables,
538,076 terms before localization. Its30s solve and the300s solve with
`--pair-cap 100` both timed out. The longer run ended atdegree7 with about
19,600 pending pairs and matrices around38,000 x219,000. This is an
algebraic work backlog, not an exclusion or positive solution.

Priority1, solve the already generated smaller model with more memory:

    python -B swarm/X32/solve_export.py swarm/X32/runs/syzygy_beta0_p32009_L12.json --saturate rank,strain --threads 16 --pair-cap 100 --timeout 10800 --tag cluster_beta0_small32009

Priority2, clean generation and solution of the GENERIC syzygy stage12
model (commands above). Local stage11 completed, but stage12 assembly
hit4GB; request at least128GB for generation and192-256GB for the solve.
Priority3, the complete r-line with both guards, then beta0_sub. The shifted
W-2/3 representation is mathematically valid for all real rank-two points
of beta0_sub but computationally worse; raw/syzygy generation is preferred.

The solver supports `--threads N` up to the inherited affinity, default6;
`--pair-cap N` is optional and changes solver strategy only. For a completed
unit, regenerate at the other prime, then obtain a genuine rational
certificate. Neither matching modular units nor equation counts prove
characteristic-zero emptiness. For a nonunit basis, retain all components
and distinguish real from complex solutions.

At local closure, no X32 launch was recorded in ORCH/cluster/JOBS.md.
The ASK and subsequent concrete-model updates are already on the bulletin.
