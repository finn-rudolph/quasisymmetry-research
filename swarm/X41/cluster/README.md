Last updated 2026-11-22 16:40 by X41 (Codex), parameter-input assistant

# Proposed X41 parameter jobs (not registered here)

The user has authorized sustained work and cluster requests for the all-parameter
question. These are normalized FIRST-ORDER resonance systems, not CORE10's full
nonlinear (AX)(i) system. A modular answer remains a CLAIM until independently
checked. In particular a modular unit ideal is not a characteristic-zero proof.

## sigma11_plane_dp

Two separate jobs, one at each prime 65521 and 65519. Resources per job: 16 cores,
128 GB, 24 hours; exact linear algebra (-l 2), pair cap300. Priority high. Run from
the repository root through the orchestrator's shell_job.sbatch. Commands:

    qslib/cluster/gen_solve.sh -g 'python -B swarm/X41/parameter_inputs.py --stage 11 --prime 65521 --family plane --tag sigma11_plane_p65521' -t 84000 -j 16 -m 300 -G g2 -l 2 -o swarm/X41/cluster/out/sigma11_plane_p65521 -- swarm/X41/cluster/inputs/sigma11_plane_p65521.ms

    qslib/cluster/gen_solve.sh -g 'python -B swarm/X41/parameter_inputs.py --stage 11 --prime 65519 --family plane --tag sigma11_plane_p65519' -t 84000 -j 16 -m 300 -G g2 -l 2 -o swarm/X41/cluster/out/sigma11_plane_p65519 -- swarm/X41/cluster/inputs/sigma11_plane_p65519.ms

The generator uses the exact stored reduction, all rows through stage11, the
normalization v_s0=1 and one inverse of the squarefree product of all removed
parameter factors. Variables are three low normals, a2..a7, inverse, h0,g0.
The metadata records actual written variables and any coordinates the writer
drops. The expected generic guard is

    h0*g0*(g0+8*h0)*(g0+16*h0)*(g0-2*h0)*(g0-8*h0) != 0.

Use plain dp FIRST, with no -e10: if the resulting quotient is finite, convert
its completed basis to an elimination/shape order using FGLM after the F4 run.
The direct -e10 alternative is reserved for a returned positive-dimensional
basis whose parameter projection needs a block order. Metadata gives the exact
elimination count after any unused-variable removal.

Expected answer and implications:

- Nonunit finite algebra: explicit candidate resonance backgrounds and parameter
  pairs on this guard chart modulo the chosen prime. Recover the parameter
  projection, compare the two primes, then seek Q equations/certificates and
  higher-stage or quadratic exclusion over the exceptional pairs.
- Unit ideal: no normalized first-order resonance on this guard chart modulo p.
  It does not settle the characteristic-zero statement or a removed guard line.
- Positive-dimensional basis: inspect the dimension and parameter projection;
  do not infer a finite Gamma11 from the earlier census.
- Resource limit: retain all logs, extend time/memory or reformulate; not a
  negative mathematical result. No additional automatic campaign is authorized
  by this proposal.

## Inputs and controls

parameter_inputs.py writes strict inputs through qslib.msolve.write_input and
fails closed on nonunit coefficient denominators or identically zero guards
modulo the chosen prime. There is NO denominator37 primitive-model workaround.
The accompanying JSON records source/input hashes, parameter map, guard factors,
variable order, dropped coordinates, Kummer map and the projection scope.

Known exact point control: (h0,g0)=(1,6), stage10 has the nine constructed roots
of runs/shape_1_6.json; stage11 excludes them. The stored reduction's fixed-point
msolve answer has vdim9 at stage10, and a unit at stage11, but completeness/unit
assertions are solver CLAIMs unless separately certified. To generate these
small controls with the same pipeline (no run is performed by the generator):

    python -B swarm/X41/parameter_inputs.py --stage 10 --prime 65521 --family point --base 1,6 --tag sigma10_point_p65521
    python -B swarm/X41/parameter_inputs.py --stage 11 --prime 65521 --family point --base 1,6 --tag sigma11_point_p65521

A decisive plane answer must be checked against an independent exporter or
original-J reduction. The saved reduced system's historical scalar row
normalizations are not replayed by this input generator; its metadata says so.
The raw source mode provides a distinct unreduced polynomial presentation:

    python -B swarm/X41/parameter_inputs.py --source original --stage 11 --prime 65521 --family plane --quotient-top --tag sigma11_original_plane_p65521

This uses only g0!=0 plus h0!=0 for the exact top-coordinate product quotient.
It may be larger; use it for selected answer checks and guard work before a
second expensive plane computation.

## Guard charts: do not specialize the divided generic chart

For each c=-16,-8,2,8 the line g0=c*h0 must use the ORIGINAL saved Jacobian,
specialized before any elimination. Example c=-8:

    python -B swarm/X41/parameter_inputs.py --source original --stage 11 --prime 65521 --family line --base 0,0 --direction 1,-8 --quotient-top --tag sigma11_gminus8h_p65521

Here h0=tau and g0=-8*tau; g0!=0 already forces h0!=0. The exact top product allows
a8=0 without changing existence of a normalized kernel. The analogous commands
replace direction1,-8 by1,-16,1,2,1,8 and use distinct tags. These are separate
jobs only when the orchestrator accepts their priority and concrete inputs.

At h0=0, the product quotient is NOT available:

    python -B swarm/X41/parameter_inputs.py --source original --stage 11 --prime 65521 --family line --base 0,0 --direction 0,1 --tag sigma11_hzero_p65521

This keeps the normal tail and every background coordinate. If the writer drops
unused normal directions, the metadata records them explicitly: dropping a free
coordinate preserves existence of normalized resonances, but an injectivity or
rank statement must include that coordinate. The remaining g0=0 chart is outside
(AX) and is not a requested case. Guard-line intersections with g0!=0 are covered
by the original-source line systems rather than divided generic formulas.

## Weighted/Kummer alternative and exact limitations

--weights accepts name=positive_integer pairs and substitutes each original
coordinate by the indicated power of the new coordinate. The extension is finite
free, so emptiness and unit-ideal status are preserved exactly over an algebraic
closure, even if the prime divides a weight. A finite quotient length multiplies
by the product of the weights of retained variables. This is the required small
control for a weighted result. The generator reports whether every nonparameter
unknown occurs in some weighted top form; --require-cover enforces this rule.

Keep h0,g0,tau at weight1 when the parameter projection itself is wanted. If a
parameter receives a larger weight, the retained output coordinate is a root
coordinate and the recorded power map must be applied before interpreting Gamma.
Do not read the degree of that covering space as the degree of the original
resonance locus. No weight vector is recommended until the support probe has
measured coverage and a point-control length.

A line identity over Q from a modular generic-point lift remains a promising
alternative (K65): fixed cofactor supports, two distinct column-order families,
exact polynomial D(t)=sum C_i(t,x)F_i(t,x), and explicit treatment of every zero
of the common denominator. Kummer weighting can lower that support, but a
rescaling within fixed support does not remove non-guard denominator factors.

## sigma10_affine_Q

Priority high. One exact generic-fibre certificate job over Q(h0,g0), using the
unconditional five-variable affine reduction. Resources: 1 core, 16 GB, 48 hours.
Singular's standard-basis algorithm is single-threaded here. Run from repository
root through the orchestrator's shell_job.sbatch:

    MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B swarm/X41/affine_gb.py --stage 10 --prime 0 --order dp --seconds 172000 --tag affine10_Q_cluster --candidate-relations --replay > swarm/X41/runs/affine10_Q_cluster.txt 2>&1

The generator and source are swarm/X41/affine_gb.py and
swarm/X41/runs/affine10.json.gz. There are 17 distinct input rows in
(vs1,vr2,vr3,a2v,a3v), with h0,g0 in the coefficient field. A prepared input is
runs/affine10_Q_cluster.input000.sing, but the command regenerates it from the
source, records both hashes and avoids stale certificate outputs.

The driver computes G=liftstd(I,T), normalizes G to be monic, and retains the
forward identity I*T=G. It computes and retains U with G*U=I, checks both matrix
identities and every Buchberger S-pair, and deliberately corrupts one matrix
entry to require rejection. It records the generic dimension, standard-monomial
basis when zero-dimensional, and all rational-function coefficient denominators.
It also reduces the three candidate low-normal formulas from
parameter_structure.md Section 1 without imposing them, retaining their exact
remainders and representation G*V=P-R. The completed certificate is replayed in
a fresh Singular process without another GB computation.

Expected results and implications:

- Dimension0, quotient length9, all three candidate remainders zero: exact
  generic-fibre membership and length evidence supporting equality with the
  conditional two-variable family. The saved identities enable independent
  verification. Factor every recorded denominator before asserting finite
  flatness over a parameter open set; this open set may be smaller than the
  source guard chart. Every removed parameter locus remains a separate case.
- Nonzero candidate remainder: the proposed formula is not in the computed
  ideal over Q(h0,g0), once the certificate passes. Do not infer nonvanishing on
  the reduced variety without checking radical membership.
- Different finite length, positive dimension, or the unit ideal: retain the
  full certificate and inspect the formulation before interpreting geometry.
  No FGLM operation is attempted in positive dimension.
- Timeout or memory exhaustion: no mathematical conclusion. Preserve status
  and partial artifacts, raise the appropriate resource, or use the reduced
  formulation's structure. Optional later finite-field fallback uses the same
  driver with --prime65521, a fresh tag, and a separately authorized job.

All large completed artifacts are gzip-compressed and, if needed, split into
files below1.8MB with hashes in runs/affine10_Q_cluster.manifest.json. The script
also generates a standalone verifier; --verify-only restores chunked artifacts
and replays it. Outputs remain CLAIMs until the recorded certificate has an
independent arithmetic check or referee re-derivation. Two planted members and
one planted nonmember passed the optional-probe smoke and fresh-process replay
in runs/affine_gb_probe_smoke.solver.txt and .replay.txt.
