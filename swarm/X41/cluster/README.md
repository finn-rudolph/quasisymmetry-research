Last updated 2026-11-22 23:55 by X41 (Codex)

# Proposed X41 parameter jobs (not registered here)

## stage10_Qc_full_source

Priority high for completing exceptional stage10 fibres. Two separate jobs,
one core,16GB,48hours each. No new local solver is launched by this request.
Run from the repository root:

    MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B swarm/X41/stage10_Qc_generic.py --case RS --seconds 172000 --tag stage10_Qc_RS_Q_cluster --replay > swarm/X41/runs/stage10_Qc_RS_Q_cluster.txt 2>&1

    MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B swarm/X41/stage10_Qc_generic.py --case JL --seconds 172000 --tag stage10_Qc_JL_Q_cluster --replay > swarm/X41/runs/stage10_Qc_JL_Q_cluster.txt 2>&1

These exact Q(r) systems retain ALL17 original normalized stage10 source
rows, the remaining degree19 parameter curve Qc(r,z), and respectively the
necessary background equations R=S=0 or J=L0=L1=L9=0. The substitution
A=-Tconstant/(16q), q=2r-3z+6, is accompanied by an explicit inverse of q*z.
No candidate low-normal equations are imposed. Six unknowns are U,V,W,B,z,
and invqz. The RS input has21 rows/30441 terms; JL has23 rows/28345 terms.
`check_stage10_Qc_inputs.py` independently checks every original-row and
background substitution in Singular, without computing a Groebner basis.
Its manifest is `runs/check_stage10_Qc_inputs.json`.

The closed degree19 fibre at r=6,p=65521 has rank-one normal equations,
leaving TWO offsets. Its full affine ideal is unit, but the original-degree
projective equations still have an infinity point. Thus that modular affine
result is NOT a Q proof; these jobs address precisely this unresolved case.

The existing certificate engine saves the complete basis, forward and reverse
source matrices, all S-pair checks, every coefficient denominator, an injected
fault rejection, and a fresh-process replay. A unit answer is further cleared
to an exact polynomial identity D(r)=sum C_i I_i. Return each final manifest
and ALL named shards, not just the stdout or solver basis. Files are packed
below2MB. A checked unit identity excludes any component dominating r on the
corresponding Qc case; roots of D and possible vertical Qc components remain
explicit exceptional fibres to analyze. The q=0 cubic and original parameter
guards are separate, retained cases.

A nonunit basis should be returned with its dimension, degree, and exact
certificate: it may reveal a new exceptional family or a residual candidate
component requiring a nonzero-offset chart. Resource interruption is not a
geometric conclusion; preserve checkpoints and request continuation.

The user has authorized sustained work and cluster requests for the all-parameter
question. These are normalized FIRST-ORDER resonance systems, not CORE10's full
nonlinear (AX)(i) system. A modular answer remains a CLAIM until independently
checked. In particular a modular unit ideal is not a characteristic-zero proof.

## sigma11_rur_newton

Priority high: explicit characteristic-zero point coordinates for the finite
constructed locus, using the returned modular algebra. One job,1core,16GB,
12hours. No new Groebner computation. Exact command from repository root:

    bash swarm/X41/cluster/run_rur_lift.sh

This resumes the committed, source-checked degree806 sign-quotient RUR at
65521^64 and doubles precision through65521^1024 (about16,384bits). It evaluates
the four actual rational original-forward core equations, checks every Newton
linear solve, transports the primitive polynomial P by the moving-modulus
formula, and verifies all four full-precision source remainders and the NEW
Jacobian inverse after every step. Exact checkpoints are saved at every
doubling, before any later failure can lose them. Output is sharded with hashes
below2MB per file. `moving_modulus_audit.md` independently checks the transport
formula and warns why the inverse must be refreshed after changing P.

The initial RUR, source vanishing, squarefreeness and Jacobian units have been
independently replayed at65521 and65519 (`modular_lifts_audit.md`). Local
calibration p->p^2 took1.2s/38MB; lifting all806 sign orbits from p^2 to p^64
took63.7s/117MB, with every source remainder zero. Local p^128 calibration is
separate and is not the checkpoint used by this command. The main exact
Q(h,g) stage10 run continues; this request avoids a competing large local run.

The driver then compares bounded rational reconstructions at precisions512
and1024. Stable rational coefficients are discovery evidence only: a complete
rational representation must subsequently pass exact Q source substitution
and the independent-prime reductions before it is called a certificate.
The p-adic subset need not a priori be defined over Q, and the rational height
is unknown, so unsuccessful reconstruction is not a negative geometric result.
The higher precision checkpoints remain useful even in that case.

Requested files: both text logs, final two checkpoint manifests and all their
listed shards, reconstruction manifest/shards, and job resource accounting.
The characteristic-zero point count is not assumed to be1612; the already
proved statement is a lower bound. A verified rational RUR would locate a
Q-defined subfamily, while exhaustiveness still requires a reverse-inclusion
or degree-upper-bound argument. If resources are exhausted, retain the latest
completed checkpoint and request continuation; do not label this no solution.

## sigma10_affine_modular_certificates

Priority medium, complementary to the ongoing exact Q(h,g) job. Request two
jobs, each1core,16GB,48hours. The exact rational liftstd run is still active
after more than80minutes of solver time, with coefficient growth. These two
finite-characteristic rational-function-field runs isolate that source of cost
and can supply basis and membership supports for a subsequent exact lift. They
are not a substitute for the Q proof and are not additional parameter slices.

Commands from the repository root, with the existing frozen helper:

    MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B swarm/X41/affine_gb.py --stage 10 --prime 65521 --order dp --seconds 172000 --tag affine10_p65521_cluster --candidate-relations --replay > swarm/X41/runs/affine10_p65521_cluster.txt 2>&1

    MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B swarm/X41/affine_gb.py --stage 10 --prime 65519 --order dp --seconds 172000 --tag affine10_p65519_cluster --candidate-relations --replay > swarm/X41/runs/affine10_p65519_cluster.txt 2>&1

The source is the same unconditional17-row affine stage10 ideal in five
variables used by sigma10_affine_Q. Both h0 and g0 remain symbolic in the
coefficient field Fp(h0,g0). No candidate low-normal equation is imposed.
The generator audits every rational input denominator and every parameter
guard modulo p, and saves exact input/source hashes. Generation-only controls
are under runs/affine10_p<prime>_cluster.prepare.txt.

Requested outputs are the full compressed transformation certificates, both
ideal inclusions, all S-pair checks, staircase, the three candidate-membership
remainders and every coefficient denominator, followed by fresh-process replay.
The helper shards any large result into files below2MB. Preserve the manifest
and all shards, not only the console status.

A length-nine quotient with all three remainders zero proves the proposed
generic description over the stated finite-characteristic function field,
after certificate replay. Matching supports may make an exact rational lift
cheaper. It does not prove the characteristic-zero statement, a uniform guard,
or the removed denominator strata. A different dimension, degree, or remainder
requires inspecting the exact certificate. A resource interruption calls for
continuation/reformulation; it is not a geometric conclusion. No new local
heavy process is launched for this request.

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
## sigma11_candidate_plane

Priority: high. This is the full conditional stage-11 parameter plane, with all 13 distinct residual equations after the proposed low-normal formulas and the exact unit-pivot elimination of a4,...,a7. The input has only a2,a3,h,g plus one guard inverse. It avoids the E41 graph denominator and does not exclude 6h+g=0.

Request three independent jobs, characteristics 0, 65521 and 65519, submitted together. Each: 8 cores, 64 GB, 24 hours; solver budget 84000 seconds. Use the existing shell-job wrapper and these exact command strings from the repository root:

    qslib/cluster/gen_solve.sh -g "python -B swarm/X41/candidate_plane.py --p 0 --stage 11 --tag candidate11_p0" -t 84000 -j 8 -m 300 -G g2 -e 3 -l 2 -o swarm/X41/cluster/out/candidate11_p0 -- swarm/X41/runs/candidate11_p0.ms

    qslib/cluster/gen_solve.sh -g "python -B swarm/X41/candidate_plane.py --p 65521 --stage 11 --tag candidate11_p65521" -t 84000 -j 8 -m 300 -G g2 -e 3 -l 2 -o swarm/X41/cluster/out/candidate11_p65521 -- swarm/X41/runs/candidate11_p65521.ms

    qslib/cluster/gen_solve.sh -g "python -B swarm/X41/candidate_plane.py --p 65519 --stage 11 --tag candidate11_p65519" -t 84000 -j 8 -m 300 -G g2 -e 3 -l 2 -o swarm/X41/cluster/out/candidate11_p65519 -- swarm/X41/runs/candidate11_p65519.ms

All three input files have been generated and linted locally. Their variable order is zinv,a2v,a3v,h0,g0, so -e3 retains precisely h,g. All use deterministic linear algebra (-l2), since a non-unit ideal is an intended answer. The sole inverse equation is

    zinv*h*g*(g+8h)*(g+16h)*(g-2h)*(g-8h)-1=0.

The original-source guard strata remain separate questions. No E41 or 6h+g factor is inverted. The option --four-core exists only as a necessary superset; it is NOT used in these requests.

Source artifact: swarm/X41/runs/candidate_presentation.json, SHA256

    092261962af4c98afd2efba5bfd60af926cc96ef7b82bc68eb72512073b7c670.

Locally checked input hashes:

| characteristic | bytes | SHA256 |
|---|---:|---|
| 0 | 58540 | 1f49d60358c99daead016c88bbc3f1af676cc110d553a072cc08ff4a0d299759 |
| 65521 | 50349 | c7d920d85815a4620cd7581d80f0711422fc6683ca0c042e3e3a8d22e43139c5 |
| 65519 | 50324 | 94c188d7475a5d6cf69df52cfd2663526cf8e4f9ce5ac0dbbdfb868af5f8fa14 |

Controls generated but no solver launched locally:

    swarm/sw run X41 swarm/X41/candidate_plane.py --p 0 --stage 10 --point 1 6 --tag candidate10_control16
    swarm/sw run X41 swarm/X41/candidate_plane.py --p 0 --stage 11 --point 1 6 --tag candidate11_control16

The stage-10 point control should have degree nine; stage11 should be empty, consistently with turn1. The stage11 specialized input has harmless duplicate-polynomial lint warnings; all plane inputs lint OK. Metadata files record source labels, exact guards, variable order and hashes.

Interpretation:

- A zero-dimensional non-unit elimination ideal gives an explicit finite parameter container for this conditional family. Recover the a2,a3 fibres and certify the relevant ideal identities before upgrading evidence.
- A positive-dimensional elimination ideal may identify a parameter curve; certify actual fibres before interpreting a projection closure. A genuine curve of conditional solutions is also a curve in the original normalized resonance system on the stated guard chart.
- A unit ideal excludes this conditional family on the guard chart. Exclusion of the full original resonance locus still requires proving necessity of the three low-normal formulas.
- Resource interruption is a scheduling signal: retain inputs and logs and escalate resources. It is not a mathematical result and does not end the lane.

This job is useful independently of the ongoing generic Q(h,g) computation. Its mathematical applicability to ALL resonances is gated by the separate necessity argument; work on that argument and the original guard strata continues while these jobs run.
## stage11_conditional_norms — optional, lower priority

This request retains the direct norm route as a cross-check and parameter-container computation. The higher-priority request is sigma11_candidate_plane in CANDIDATE_PLANE_REQUEST.md, which avoids the large E41 graph factor.

Two independent jobs, indices 0 and 1: each 1 core, 32 GB, 24 hours, shell timeout 84000 seconds. FLINT is used with its default single thread. Run from the repository root through the orchestrator's shell-job wrapper:

    timeout --kill-after=60 84000 bash -c 'python -B swarm/X41/norm_stage11.py --index 0 --monitor-seconds 86400 && python -B swarm/X41/stage11_norm_check.py --index 0'

    timeout --kill-after=60 84000 bash -c 'python -B swarm/X41/norm_stage11.py --index 1 --monitor-seconds 86400 && python -B swarm/X41/stage11_norm_check.py --index 1'

The generator script is not an msolve job: it computes exact FLINT multivariate resultants Res_a2(P,R_i), strips only recorded old guards and graph factors, and retains the complete expanded norms. There is no ad hoc address-space cap. An independent bounded bash monitor records RSS and VmPeak to runs/stage11_norm<index>.monitor.txt every ten seconds, ending at process exit or its stated deadline.

Inputs:

- runs/graph_stage11.json, SHA256 ff981fc5577c53b524c7f67c2c157a136a9e584d4849ca8f4bc3b1899b89f35b;
- P is the degree-nine a2 eliminant;
- R0 and R1 are distinct degree-eight remainders from D[0,0,7] and D[6,0,1], each 3011 terms, coprime as polynomials in Q[h,g,a2].

The local norm attempt reached the actual resultant calculation, then exceeded a temporary baseline-plus-170MiB virtual-memory increment. That increment has been removed. This is a resource escalation, not a mathematical outcome. The main lane's long generic computation remained active; no competing full-memory norm run was launched locally.

Outputs per index:

- runs/stage11_norm<index>.poly.txt, or its gzip/chunked form: the full norm;
- runs/stage11_norm<index>.json, or gzip/chunks: removed parameter factors with exponents, scalar, remaining norm and any factorization;
- runs/stage11_norm_check_<index>.json: eight independent modular Sylvester determinant checks at four parameter pairs and fresh primes 1000000007,1000000009, plus checks of the known-factor division and an intentional corrupted constant;
- monitor text.

Compression/chunking occurs only after retaining the content hash. Files larger than 1.9MB are gzip-compressed; if necessary the gzip stream is split into 1.8MB parts. The checker reads these bundles without depending on a single oversized committed file.

Once both jobs have completed and passed their sample checks, run this dependent postprocessor (1 core, 32GB, up to 24h):

    timeout --kill-after=60 84000 python -B swarm/X41/stage11_norm_check.py

It repeats the independent determinant checks and computes the exact gcd of the two stripped parameter norms. The checker itself passed a local planted-polynomial self-test: exact gcds, modular determinants and deliberate corruption rejection (runs/stage11_norm_check_selftest.txt).

Interpretation:

- Constant stripped gcd implies their common parameter zero set is finite on the stated guard chart. It is only a container: the two norms can vanish at different roots of P.
- A nonconstant gcd gives a possible shared parameter curve, not proof of a common P-root or an actual resonance curve.
- The old D factors, 6h+g and E41 are separately retained exceptional charts. Removed graph factors do not become actual exceptional-parameter claims.
- The family remains conditional until necessity of the low-normal formulas is established. Every ideal implication and guard therefore retains this qualification.
- A timeout or memory limit triggers resource escalation, not a mathematical conclusion or lane termination.

Do not register this optional request automatically if the smaller full conditional plane resolves the needed projection first.

## sigma11_ratio_Q

Priority high for the FULL unconditional model. Resources: 1 core, 32 GB,
48 hours. This replaces the two symbolic coefficient parameters h,g by the
single ratio parameter r=g/h, with the scale z=1/h^2 retained as an unknown.
Run through the orchestrator's shell_job.sbatch from the repository root:

    MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B swarm/X41/scaled_generic_gb.py --model full --order dp --seconds 172000 --tag sigma11_ratio_full_Q --replay > swarm/X41/runs/sigma11_ratio_full_Q.txt 2>&1

The input is all44 unconditional rows of runs/scaled_affine11.json.gz plus
z*invz-1, over Q(r), with unknowns(S,R2,R3,A,B,z,invz). No low-normal candidate
is imposed. The prepared input has three chunks of1720707,1633371,1059325bytes;
all paths are repository-relative. The generator rechecks every scaled source
guard against r*(r+8)*(r+16)*(r-2)*(r-8), and retains the original case table.

The driver imports the frozen affine_gb.py certificate helpers without editing
that file. It saves the monic basis G, matrices T,U with I*T=G and G*U=I,
checks every S-pair, and requires a deliberately corrupted identity to fail.
If G=[1], it takes the least common multiple D(r) of all coefficient
DENOMINATORS in T, verifies that each divides D, constructs C=D*T, and then
checks the actual polynomial identity

    D(r)=sum_i C_i(r,S,R2,R3,A,B,z,invz)*I_i

in a fresh polynomial ring over Q, with r as a polynomial variable. Every
coefficient denominator of C is checked to be a rational scalar. The complete
certificate is replayed in a fresh process. Large artifacts are gzip-compressed
and chunked below1.8MB; manifests retain original and chunk hashes.

Expected outcomes:

- Checked unit certificate with nonzero D: all full normalized stage11
  resonances on the source chart lie over the finitely many roots of D(r).
  This gives a finite collection of ratio lines g=r*h, not a finite set of
  parameter pairs. Each remaining ratio fibre and every original guard line
  still needs examination. Denominator roots may be certificate artifacts.
- Nonunit basis: retain both ideal-inclusion certificates, its dimension and
  finite length when applicable. This diagnoses generic-ratio solutions over
  an algebraic closure; it does not by itself give a real solution. No FGLM is
  attempted, and no unit conclusion is inferred from a partial basis.
- Resource limit: retain the exact formulation and partial artifacts, then
  extend memory/time or use structural simplification. No mathematical
  conclusion follows from the limit.

Case table: h=0 is outside this ratio chart; r=0 is g=0 outside AX; ratios
-16,-8,2,8 are the original removed guard lines. They have separate original-J
inputs in runs/guard11_*. The condition z!=0 is enforced explicitly; z=0
corresponds to no finite h. Real reconstruction additionally requires z>0;
over an algebraic closure every nonzero z has two lifts h with h^2*z=1.
The extra r=-6 and E41 graph guards are NOT imposed in this formulation.

Optional lower-priority CONDITIONAL companion, only if separately scheduled:

    MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B swarm/X41/scaled_generic_gb.py --model conditional --order dp --seconds 172000 --tag sigma11_ratio_conditional_Q --replay > swarm/X41/runs/sigma11_ratio_conditional_Q.txt 2>&1

This uses all13 rows of runs/scaled_conditional.json plus z*invz-1 in
(A,B,z,invz), still over Q(r). Its certificate would bound only the branch
satisfying the candidate low-normal formulas until necessity is proved.

Local validation was limited to generation and tiny planted controls. The unit
control produced and verified D=r-3; the nonunit control correctly returned
dimension1. Both passed exact certificate checks, injected-error rejection and
fresh-process replay: runs/ratio_unit_smoke.txt and ratio_nonunit_smoke.txt.
No actual scaled model was solved locally by this request's author.

## sigma11_hzero_q

Priority high among original guard-line jobs. Resources: 1 core, 16 GB,
48 hours. Run from the repository root through the orchestrator's shell job:

    MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B swarm/X41/guard_generic_gb.py --line hzero --order dp --seconds 172000 --tag sigma11_hzero_Q --replay > swarm/X41/runs/sigma11_hzero_Q.txt 2>&1

The exact source is runs/hzero_affine_probe.json.gz, SHA256
f3c4a6a276ddb1fae37384ec7f73dcf3edae697b0a909eeeda7b3f5725e9aa72.
It has 37 equations in (S,N,a2v,a3v) over Q(tau), with h=0,g=tau!=0,
S=v_s1v and N=v_ni2, and v_s0=1 throughout. The prepared input is one
629601-byte chunk, runs/sigma11_hzero_Q.input000.sing. Its portable driver,
verifier and manifest were generated locally without solving this model.

This model specializes the ORIGINAL saved J11 before normal elimination.
Four subsequent background pivots solve a4,a5,a6,a7 with coefficients
384,-7680*tau,368640*tau,-10321920*tau^2. Every division is by a rational
scalar or a power of tau, so no further point on this punctured line is
discarded. In particular this is not a specialization of a generic chart
that had already divided by h. The original free tail is retained in the
source metadata: a8 is free, and the remaining normal ni8 is free with
reconstruction. A homogeneous v_s0=0 tail kernel exists on h=0; this job
answers normalized existence and must not be interpreted as full column
rank there.

The new driver uses affine_gb.py's certificate and hardened process helpers.
It stores a basis G and matrices T,U with I*T=G and G*U=I, verifies every
S-pair and deliberate-error rejection, and saves all coefficient denominators.
If G=[1], it forms the monic polynomial D(tau), the lcm of all coefficient
denominators of T, and checks the polynomial identity

    D(tau)=sum_i C_i(tau,S,N,a2v,a3v)*I_i

over Q[tau,S,N,a2v,a3v], with every coefficient denominator of C checked
to be a rational scalar. It replays the certificate in a fresh Singular
process. Fatal allocation/restart logs, missing markers, incomplete identities
or incomplete denominator clearing are rejected even if the process exits 0.
Artifacts larger than 1.8MB are compressed and chunked; hashes allow exact
fresh-process restoration and replay.

Interpretation: a checked unit identity confines normalized h=0 resonances
to the finite set of nonzero roots of D(tau). Constant D proves no normalized
resonance on the punctured line. A nonconstant D is only a container, and
its root fibres remain separate tasks. A nonunit answer is retained with
dimension and, when zero-dimensional over Q(tau), vector-space length;
it gives a generic incidence diagnosis without asserting a real point.
Timeout or memory exhaustion is no mathematical outcome and requires
resource escalation. No FGLM is attempted on a positive-dimensional result.

Validation: tiny planted unit and dimension-one controls passed exact
identities, fault injection and fresh-process replay in
runs/guard_unit_smoke.txt and runs/guard_nonunit_smoke.txt. The unit control
independently checked D=tau-3. No actual h=0 model was solved locally by
this request's author. The driver also accepts the other four original
guard-line residual models; those are not requested here and do not yet
include additional background-pivot reduction.

## sigma11_guard_lines_q

Priority after sigma11_hzero_q. Four independent original guard lines, each
1 core, 16 GB, 48 hours. Schedule separately; no local full-model run is
requested. The new guard_affine_gb.py entry point reuses the hzero certificate
engine without changing its file and selects the further reduced exact line
models. Commands from the repository root:

    MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B swarm/X41/guard_affine_gb.py --line g_m16 --order dp --seconds 172000 --tag sigma11_g_m16_Q --replay > swarm/X41/runs/sigma11_g_m16_Q.txt 2>&1
    MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B swarm/X41/guard_affine_gb.py --line g_m8 --order dp --seconds 172000 --tag sigma11_g_m8_Q --replay > swarm/X41/runs/sigma11_g_m8_Q.txt 2>&1
    MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B swarm/X41/guard_affine_gb.py --line g_2 --order dp --seconds 172000 --tag sigma11_g_2_Q --replay > swarm/X41/runs/sigma11_g_2_Q.txt 2>&1
    MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B swarm/X41/guard_affine_gb.py --line g_8 --order dp --seconds 172000 --tag sigma11_g_8_Q --replay > swarm/X41/runs/sigma11_g_8_Q.txt 2>&1

Every model starts by specializing the original J11 at (h,g)=(tau,c*tau),
then performs only parameter-unit normal pivots and background pivots for
a4,a5,a6,a7. The sole hypothesis is tau!=0, and v_s0=1 is retained.
No candidate low-normal formulas are imposed. The new reductions are
guard_affine_lines.py with runs/guard_affine_lines.txt; the light exact
arithmetic completed in under eight seconds and 48 MB total peak RSS.

| line | c | distinct rows | retained unknowns over Q(tau) | source |
|---|---:|---:|---|---|
| g_m16 | -16 | 43 | u_s1v,u_nr2,u_nr3,a2v,a3v | runs/guard_affine_g_m16.json.gz |
| g_m8 | -8 | 44 | u_nr2,u_nr3,u_ni2,a2v,a3v | runs/guard_affine_g_m8.json.gz |
| g_2 | 2 | 51 | u_s1v,u_s2v,u_ni2,u_ni3,a2v,a3v | runs/guard_affine_g_2.json.gz |
| g_8 | 8 | 45 | u_nr2,u_nr3,u_ni2,a2v,a3v | runs/guard_affine_g_8.json.gz |

All four concrete inputs, Singular drivers and manifests have been generated
under runs/sigma11_g_*_Q.*. Each uses one source chunk below 1.8 MB. Manifests
retain the exact source hashes, background pivot equations, original normal
pivots, omitted variables and free directions. The same denominator-cleared
unit certificate, fresh replay, fatal-log rejection and chunking contract
as sigma11_hzero_q applies. Each checked unit certificate bounds that line's
possible normalized resonances by the finite roots of D_c(tau); these fibres
remain to be classified. A nonunit basis, timeout or memory limit has the
same carefully limited interpretation as in the preceding request.

## sigma11_regular_plane

**Priority:** preferred replacement for the still-requested
`sigma11_candidate_plane` when scheduling candidate-point location. Keep the
older frozen inputs and outputs as a comparison. This request does not replace
the full affine/ratio necessity jobs, which ask a different question.

**Three independent jobs:** Q,65521,65519; each 8 cores,64 GB,24 hours.
Use exact linear algebra (`-l 2`), pair cap300, solver timeout84000 seconds.
From repository root:

    qslib/cluster/gen_solve.sh -g "python -B swarm/X41/regular_plane.py --p 0 --tag regular11_p0" -t 84000 -j 8 -m 300 -G g2 -e 3 -l 2 -o swarm/X41/cluster/out/regular11_p0 -- swarm/X41/cluster/inputs/regular11_p0.ms

    qslib/cluster/gen_solve.sh -g "python -B swarm/X41/regular_plane.py --p 65521 --tag regular11_p65521" -t 84000 -j 8 -m 300 -G g2 -e 3 -l 2 -o swarm/X41/cluster/out/regular11_p65521 -- swarm/X41/cluster/inputs/regular11_p65521.ms

    qslib/cluster/gen_solve.sh -g "python -B swarm/X41/regular_plane.py --p 65519 --tag regular11_p65519" -t 84000 -j 8 -m 300 -G g2 -e 3 -l 2 -o swarm/X41/cluster/out/regular11_p65519 -- swarm/X41/cluster/inputs/regular11_p65519.ms

The five variables are `zinv,a2v,a3v,h0,g0`; eliminating the first three
retains the parameter plane. There are five equations: F,G,H1_new,H2_new,
g0*zinv-1. No h, ratio,6h+g or E41 guard is imposed. The generator uses
`qslib.msolve.write_input` and rejects failed strict lint. Input and source
certificate hashes are in the adjacent `.meta.json` files.

The exact construction is documented in `regular_reconstruction.md`.
`runs/candidate_regular.json` gives all background/normal maps with only
g denominators. `candidate_forward.py` substitutes them into the ORIGINAL
87-row J11. `runs/candidate_forward_reduce.json` gives polynomial identities
for every row, with precisely H1_new,H2_new as the nonzero remainders.
Every solution of these five input equations therefore constructs an actual
normalized original-J11 resonance. Full necessity of the low-normal formulas
is still unproved; the input describes the constructed family, not allSigma11.

This model also removes a hidden boundary artifact. The old conditional
stage-11 residuals satisfy, modulo F,G,

    H_old = h0^2*H_new/960.

The old four-equation core consequently acquires an artificial h0=0
component. The new original-forward residuals retain the true constraints
there. Exact multipliers are in `runs/candidate_compare.json`.

**Requested outputs:** complete solver logs, input hash, characteristic,
dimension and degree, eliminated parameter ideal, and enough coordinate data
to reconstruct every finite point. Preserve any rational univariate
representation or full basis available. The purpose is to LOCATE the finite
constructed parameter set, following the structural finiteness work, rather
than merely observe a generic unit ideal. If a positive-dimensional component
is reported, retain it and its guard status for diagnosis; do not discard it.

Characteristic-zero msolve output is evidence until a polynomial/quotient
certificate is replayed. Verify candidate coordinates against the four source
polynomials and the exact original-J forward identities. Modular agreement
at two primes is a control, not a Q classification. A unit answer over Q
would contradict the already certified simple Hensel resonance and must
trigger source/solver diagnosis rather than an exclusion claim.

**Local preparation only:** Q and both-prime full inputs plus the mod37
point(1,19) control are generated and linted. No full plane solver is launched
locally by this request. The known control has (a2,a3)=(13,33) modulo37.
Resource stops are scheduling interruptions and require continuation or
rescheduling, not a mathematical "no answer" result.

## sigma11_T_actualnorm4

**Priority:** continue the exact T-branch scalar elimination after the
local light-work scheduling limit; this is complementary to the active
generic necessity and constructed-plane jobs.

**One job:**1 core,16 GB,12 hours. From repository root, with the pinned
project Python environment:

    timeout 43000s env MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python -B swarm/X41/scaled_offset_T_actualnorm.py --row 4 --resume-target --rss-mb 15000 --seconds 42800 > swarm/X41/runs/sigma11_T_actualnorm4_cluster.txt 2>&1

The exact target is already concrete and must be resumed, not recomposed.
`runs/scaled_offset_T_actualnorm4_target.manifest.json` names two binary
parts, of1500000 and635102 bytes. Concatenate them in manifest order,
verify each part and the assembled SHA256, then gzip-decompress and parse
JSON. The assembled hash is

    87635ca5b46e78c8719482b39d95b25a29aba473d4ff289e6fd5bbb7e2bd71ef

The driver performs this verification itself and verifies every source
coefficient-file hash retained in the target. Source files are
`runs/scaled_offset_T_compact.json.gz`,
`runs/scaled_offset_T_compact_row0.json.gz`, and
`runs/scaled_offset_T_compact_row4.json.gz`. Required Python helpers are
`scaled_offset_T_norms.py` (bounded output serialization) and
`affine_reduce.py` (exact polynomial parsing). All are under swarm/X41.

The target contains the500-term cubic P(beta,r,z), the scalar equation
L+delta*Q=0 obtained from original row0 after removing delta!=0, and the
exact identity

    Q^3*G4(delta=-L/Q)=parameter_unit*S4.

S4 has46805 terms and degrees17,119,85 in beta,r,z. Only already inverted
parameter factors were removed, and the exact parameter_unit is retained.
The requested result is the FULL unstripped resultant

    N4(r,z)=Res_beta(P,S4).

Its vanishing is a necessary parameter condition for this scalar chart.
The original parameter guard is
z*r*(r+8)*(r+16)*(r-2)*(r-8), with the additional chart factor
q=2r-3z+6. The scalar coordinate guard Q!=0 and the nonzero kernel-direction
condition remain separate. The cubic-leading coefficient Lambda(r,z) is
written to the result but is not inverted by this direct resultant.
Its vanishing, q=0, Q=0, U=0 and matrix rank-one cases must remain in the
subsequent case table. The alternative kernel chart is documented in
`scaled_offset_T_family.md`; no chart factor is silently saturated here.

**Requested outputs:** full log, `.status.json`, norm JSON or its manifest
and ALL chunks, source/driver hashes, coefficient and leading-factor
metadata. Every compressed chunk is at most1.5 MB. A nonzero N4 gives one
necessary curve condition, not finite Gamma11 by itself; it must be combined
with another independent original-row condition and chart analysis. A zero
resultant is a substantive exact dependence to preserve and diagnose.
A resource interruption remains scheduling evidence only and requires
rescheduling or a different certificate; the driver exits nonzero unless
its requested norm completes.

**Local validation:** the composed target was saved exactly before the
resultant crossed the200 MB light scheduling scope at13.8 seconds. This
was not a mathematical result. The resumed-target smoke control verifies
the actual chunk/source hashes and independently computes
Res_beta(beta^3-2,beta+1)=3 in0.12 seconds. A deliberately corrupted
assembled hash is rejected by the same loader. Evidence:
`runs/scaled_offset_T_actualnorm4_smoke.txt`,
`runs/scaled_offset_T_actualnorm4_smoke.json.gz`, and
`runs/scaled_offset_T_resume_check.txt`. No competing heavy local norm is
running. Norm7 is not part of this request because its concrete eliminated
target has not yet been prepared.

## RUR serialization recovery for sigma11_rur_newton

Python3.12 defaults to4300 decimal digits for integer/string conversion, while k1024 residues have4933 digits. The original submitted driver is preserved. If job30126901 hits this serialization limit, use `bash swarm/X41/cluster/run_rur_lift_safe.sh` with the SAME onecore16GB12h resources. This wrapper sets PYTHONINTMAXSTRDIGITS=0, resumes completedk512 when present (otherwisek64), and runs graph plus derivative-denominator reconstruction. Preserve completed checkpoints and return their manifests and all parts. A serialization failure changes no mathematical conclusion.

## sigma11_module_Q

Priority: high structural supplement to the ongoing unconditional stage-10
calculation. Request **one core, 16 GB memory, 48 hours**. Singular standard
bases and the retained transformations are single threaded. No generic solver
has been run locally. The fixed `(r,z)=(6,1)` calculation is a calibration, not a
substitute for this two-parameter coefficient-field calculation.

From the repository root, execute the already generated, hash-locked input:

```sh
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python -B swarm/X41/module_gb.py --execute-generated \
  --tag module_Q_generic_v2 --allow-generic --seconds 171000 --rss-mb 14000 \
  --replay > swarm/X41/runs/module_Q_generic_v2.cluster.txt 2>&1
```

The 171000-second budget includes the fresh-process replay. The RSS monitor
applies to the Singular child, below the 16 GB allocation. It also responds to
termination signals and treats fatal Singular messages as certificate failure,
even if Singular returns exit code zero. A resource interruption is an
incomplete computation, with no mathematical interpretation.

Input generation, if a clean checkout needs it before submission, is:

```sh
python -B swarm/X41/module_gb.py --generate-only --tag module_Q_generic_v2 \
  --seconds 171000 --rss-mb 14000
```

Do not regenerate over an existing manifest. The committed generator output is
`swarm/X41/runs/module_Q_generic_v2.manifest.json`, with source, checker, compute,
resume, and replay scripts under the same prefix. All paths in scripts and
manifests are repository-relative. Every retained artifact is below 1.8 MB;
larger certificates are streamed into gzip chunks with exact byte hashes.

The input is the **unconditional necessary module** generated by the fourteen
independently replayed cubic linear consequences in
`runs/scaled_offset_module_cubic.json.gz`, viewed as columns in a 3 by 14 matrix
over `Q(r,z)[A,B]`. Source row identifiers and the complete source hash chain
through `scaled_offsets_full`, `scaled_affine11`, and `affine11` are retained.
No product multiples were added to the original row-combination certificate.
Its original parameter guard is `z*r*(r+8)*(r+16)*(r-2)*(r-8)`; there is no
background `C` division. Source provenance is independently checked in
`scaled_cubic_module_audit.md` and `runs/check_scaled_offset_module_cubic.json`.

The driver computes a module standard basis with `liftstd`. It retains and
checks `M*Forward=Basis` and `Basis*Reverse=M`; the reverse transformation comes
from direct polynomial module division, whose remainder and identity multiplier
are checked. It tests every same-component S-pair, verifies quotient dimension
and finite length by a separate count of standard monomials, and explicitly
exports every 3 by 3 minor of the returned small presentation. It retains every
coefficient denominator in source, basis, both transformations, and Fitting
minors. Fault injection must be rejected. A separate Singular process replays
the algebra without computing another standard basis.

Expected possibilities:

- Dimension zero, conjecturally length 3: identify the exact generic rank-drop
  background support from the small basis/Fitting minors, then compare it with
  the candidate `T=0` and cubic `B` equations. All coefficient denominator curves
  remain separate cases until handled. This is a necessary-module conclusion;
  full original resonance equations must still be imposed on its support.
- Dimension one or two: retain the certified positive-dimensional module
  support; this refutes the proposed finite generic support for these fourteen
  consequences alone. It does not prove a resonance component exists.
- Zero quotient: these fourteen necessary linear equations force zero offsets
  over the generic parameter field. Additional parameter denominator loci are
  still open cases.
- Resource interruption: preserve partial matrices and rerun with increased
  resources. A four-vector basis reached on the fixed calibration is not a
  completed certificate without its identities and checks.

The basis and forward transformation are written immediately after `liftstd`.
If both are present in an interrupted manifest, resume at reverse division:

```sh
python -B swarm/X41/module_gb.py --execute-generated --resume-lift \
  --tag module_Q_generic_v2 --allow-generic --seconds 171000 --rss-mb 14000 \
  --replay > swarm/X41/runs/module_Q_generic_v2.continuation.txt 2>&1
```

If interruption occurred before both files were completed, rerun the original
command. Existing output hashes are verified before reuse. A completed result
can be independently replayed with `--verify-only --tag module_Q_generic_v2`
and appropriate `--seconds/--rss-mb`. Return the manifest, all files listed in
its `artifacts`, and the cluster stdout file; retain both initial and continuation
stdout if applicable. Do not include account names or home-directory paths.

If the fixed calibration needs completion separately, it can use the same
resources and runner without generic-field authorization:

```sh
python -B swarm/X41/module_gb.py --fixed 6 1 --tag module_fixed_6_1_cluster \
  --seconds 171000 --rss-mb 14000 --replay \
  > swarm/X41/runs/module_fixed_6_1_cluster.txt 2>&1
```

This optional continuation is lower priority than the generic request. It starts
from the same source columns at the exact rational specialization; the two
bounded local runs were interrupted before exporting a complete forward lift.

Tiny exact tests have passed and replayed for finite length 3, positive
dimension 1, and zero quotient. The original first smoke parser failures and the
fixed calibration's 120-second resource interruption are retained; none is
interpreted as a mathematical result. Current calibration details are in
`module_certificate.md`.

## sigma11_rank_cover9

Onecore16GB12h, structural supplement. Exact command from repository root:

    timeout 43000s env PYTHONINTMAXSTRDIGITS=0 MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python -B swarm/X41/generic_rank_cover.py --resultant-index 9 --light-mb 0 > swarm/X41/runs/generic_rank_cover_resultant_9_cluster.txt 2>&1

The two necessary polynomials are the audited short K and the anchored maximal minor on rows0,1,9 of the fourteen-column cubic module, with only original parameter units divided. K and the minor are cubic inB; the minor is divisible by the known linear-A factorT. Compute the FULL exact resultant inA,r,z and retain allT and other factors, leading coefficients and source hashes. Source preparation is committed in runs/generic_rank_cover_minors.json.gz; driver regenerates the same polynomial data from audited source files. The output uses bounded gzip shards with hash manifests. Return complete log, generated minors, resultant checkpoint and all parts.

A nonzero resultant is a necessary finite-A cover candidate, not full rankdrop equivalence or a parameter projection theorem. A zero resultant is exact dependence to diagnose. The local auxiliary200MB scope was exceeded during GMP allocation while the main6GB generic run occupied the heavy slot; this is solely a resource interruption. The main and existing cluster jobs continue. A separate leading-coefficient-only determinant proof is being developed without expanding the entire resultant. Drivers and source inputs are frozen after registration.

## sigma11_T_actual_plane

Priority: actual point location on the independently proved finite nonzero-offsetT branch. Three separate jobs, characteristics0,65521,65519; EACH8cores64GB25h, solver84000s, exactlinearalgebra/paircap300. Commands fromrepositoryroot:

    qslib/cluster/gen_solve.sh -g "python -B swarm/X41/T_point_inputs.py --prime 0" -t 84000 -j 8 -m 300 -G g2 -e 7 -l 2 -o swarm/X41/cluster/out/T_actual_plane_p0 -- swarm/X41/cluster/inputs/T_actual_plane_p0.ms

    qslib/cluster/gen_solve.sh -g "python -B swarm/X41/T_point_inputs.py --prime 65521" -t 84000 -j 8 -m 300 -G g2 -e 7 -l 2 -o swarm/X41/cluster/out/T_actual_plane_p65521 -- swarm/X41/cluster/inputs/T_actual_plane_p65521.ms

    qslib/cluster/gen_solve.sh -g "python -B swarm/X41/T_point_inputs.py --prime 65519" -t 84000 -j 8 -m 300 -G g2 -e 7 -l 2 -o swarm/X41/cluster/out/T_actual_plane_p65519 -- swarm/X41/cluster/inputs/T_actual_plane_p65519.ms

Variables areparam_inv,chart_inv,U,V,W,A,B,r,z. Eliminatefirst7, retainr,z. Everyoneofthe44unconditional originalshiftedstage11 rows isimposed, plus14independentlycertified linearconsequences,T=0 andtwoRabinowitsch equations. Theguard is z*r*(r+8)*(r+16)*(r-2)*(r-8)*q*Lambda*cross_U*U !=0. Hereq=2r-3z+6, Lambda isthecompactcubic-leadingcoefficient, andcross_U isthe ACTUAL V,W minor of the firsttwo module rows. U istheactual nonzerooffset, not a freelychosen kernel normalization. No candidate low-normal equalities or four-core converse are imposed. Guard factors,sourcehashes andprecise inputtermcounts areinruns/T_actual_plane_p*.json.

The uncompressedstrict input islargerthan2MB, sostoredpreparation uses--pack-input andkeeps .ms.gz under2MB. Thecluster generatorcommand deliberatelyomits--pack-input andcreates thefullinput ephemerally; linting andeveryrationaldenominatorcheckrun beforemsolve. Generatorcost isabout10seconds/152MB. Thetwo inversevariables keep theguardfactorization smaller; there isno F4SAT.

Expectedanswers: aunitideal excludes ONLY thisactualT chart inthestatedcharacteristic; modularunitisCLAIM, andQunitrequires acheckedexactidentity. A nonunit eliminationbasis givesfiniteactualparameter candidates onthischart; retain coordinategraphs,RUR andfullbasis so ALLsourceequations canbeindependentlyreplayed. Ifpositive-dimensionalfibresoccur, computeparameterprojection separately andretainfibreinformation; theprovenparameterfiniteness doesnotautomaticallyassertzero-dimensionalincidence. Returnedactualpoints mustbecheckedforreal/ellipticlocation andnonlinearobstruction. A solverresourceinterruptionisnot a mathematicalresult; preserve outputs andreschedule.

Returnfull logs,inputhashes,answerfiles,projectiondimension/degree, andanyRUR/coordinate data. Thecases q=0,Lambda=0,U=0,cross_U=0 andoriginalguardsremainseparate; thisrequest doesnotpurporttocoverthem. Actual44-rowinputs distinguish itfromthe necessary4-equationT model, whichhasnoestablishedconverse.

## sigma11_norm9_exact

Priority: exact constructed parameter location/completeness after the FULL
normalized Gamma11 finiteness theorem has been independently checked. One
job,1core32GB25h. This complements the local6GB exact reconstructed-coordinate
verification; it does not duplicate the old four-variable Q Groebner job.
From repository root, execute the ten fixed-lambda determinant jobs in order:

```sh
timeout 84000s env PYTHONINTMAXSTRDIGITS=0 MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 bash -c '
set -e
for value in 0 1 2 3 4 5 6 7 8 9; do
  python -B swarm/X41/constructed_norm_exact.py --lambda-value "$value" > "swarm/X41/runs/constructed_norm_exact_lambda${value}_cluster.txt" 2>&1
done
'
```

The frozen exact source is `runs/constructed_matrix_content.json.gz`, derived
from `runs/constructed_scaled_matrices.json.gz` and the independently checked
global free-nine basis/obstruction matrices (`candidate_basis_audit.md`). The
driver uses exact bivariate fraction-free Bareiss division, retains every
division remainder check, and compares three fresh exact scalar determinants.
It only divides actual parameter factors r,r+6,r-2, recording every identity.
Every checkpoint uses bounded gzip shards with hashes. The small two-by-two
swap/rank-drop tests pass in `runs/constructed_norm_exact_selftest.txt`.

Write K1,K2 for the two integer9-by9 input matrices. They differ from genuine
multiplication matrices only by explicitly audited row/column factors that
are units on z*r*(r+6)*(r-2)!=0. Therefore the ten equations

    det(K1+j*K2)=0, j=0,...,9

characterize existence of a SHARED constructed stage11 background exactly:
the determinant pencil has degree at most9 in j and vanishes identically if
and only if all ten values vanish. This remains true at nonreduced background
fibres. Each determinant can be divided separately by its proved r,r+6,r-2
factors without changing the common zero set on this chart. Raw determinants
are nevertheless retained so coefficient interpolation remains possible.

Exact assignment bounds are r-degree<=183,z-degree<=56. Modular interpolation
at65521 suggests actual r-degree182 and further chart content, but those are
CLAIMs until the exact calculations prove them. The resulting ten exact
parameter polynomials can be solved in only(r,z), with an explicit inverse
for the retained parameter guard, and used for an exact finite-integral-model
upper bound. They are not merely two separate norms that can vanish on
different background sheets. The separately proved h=0,g=2h,g=-6h exclusions
retain the complement of this constructed chart. Full noncandidate points
remain separate from this request.

Return every completed `constructed_norm_exact_lambda*.json.gz`, all named
parts, and the ten stdout files. If one determinant reaches a resource limit,
keep earlier completed checkpoints and resume that lambda with more memory
or time; do not infer vanishing, emptiness, or degree from the interruption.
Drivers and this compact source are frozen after registration.

## sigma10_hzero_unit_certificates

Priority high: complete the ORIGINAL stage10 resonance classification on the
entire h=0,g!=0 line. Two independent jobs, one per nonzero-offset chart U,V,
each1core16GB12hours. Both charts returned the unit ideal over Q and two
primes in about0.6seconds; the requested exact source combinations certify
that conclusion, rather than relying on the solver. A local Singular lift
reached1GB after304seconds and was interrupted only by the auxiliary scheduling
allowance. It has not exhausted a full main/cluster budget.

Commands from repository root:

    PYTHONINTMAXSTRDIGITS=0 MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python -B swarm/X41/hzero10_unit_certificate.py --chart U --rss-kb 14500000 --seconds 43000 > swarm/X41/runs/hzero10_unit_U_cluster.txt 2>&1

    PYTHONINTMAXSTRDIGITS=0 MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python -B swarm/X41/hzero10_unit_certificate.py --chart V --rss-kb 14500000 --seconds 43000 > swarm/X41/runs/hzero10_unit_V_cluster.txt 2>&1

The frozen inputs runs/hzero10_extra_U_p0.ms and ...V... contain all12 exact
original normalized stage10 residuals plus inv*z*U-1 or inv*z*V-1, where
z=g^-2 and U,V are invertibly shifted/scaled low normals. The source is
original J_L10 specialized BEFORE reduction; only rational/g units were
removed. Union of the two charts covers every noncandidate point. If both
identities I*C=1 pass, all h=0 stage10 resonances satisfy the candidate low
formulas for every g!=0. The exact zero-offset source link and free-tail
reconstruction are separate checked gates. A nonunit basis contradicts the
discovery and must be investigated; any resource interruption is not a
mathematical result and requires continuation/reformulation.

Retain the JSON manifests, all compressed row-multiplier parts, full solver
and monitor text logs, generated Singular scripts, and resource accounting.
Every completed multiplier is sharded below2MB. Independent fresh-process
source multiplication and source/scaling replay follow on return.
