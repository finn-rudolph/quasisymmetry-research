Last updated 2026-11-21 09:36 by X38 (Codex)

# plane_certificates — costed draft, NOT registered or submitted

Priority: medium, after the round's structural explanation lanes. This is the D3 handoff,
not a claim that a plane has been decided. No X38 cluster job is pending.

## Target and measured improvement

Plane h0=3, g0 s0 != 0, nominal stage 11; primes 2147483647 and 2147483629.
The stage-11 conclusion serves the analytic-field implication of Theorem 1, but does not
prove the finite stage-10 assertion. Use M60's symbolic core, specialized after elimination.

Weighted point lift wp(2,1,3,2,5,1) in (s1v,nr2,nr3,ni2,ni3,tt): 1206 cofactor
columns, pivot rank 1000. Pruning the degasc section leaves 844 columns. The generic
line certificate degrees are 1583/1591 for degasc/degasc_rev at both primes;
degasc_r7 gives 1589 at the first prime. The first two full identities pass at both primes.
The coordinate degrees of the SAME degasc pivots are (deg_g,deg_s)=(1398,1093).

Full sample calibration: `runs/sample_v101.txt`, including core conversion, series,
two independent projections, every numerator tail, exact full-line coefficient identity,
and atomic output: 21.76 s wall, 21.98 s CPU, 1,307,296 KiB peak RSS. The series alone
is 11.90 s. Every sample is a polynomial identity on an entire vertical line, not a
point-value-only fit. The sampler is restart-safe and rejects inconsistent manifests.

## Resource estimate and limits

- First order/prime: 1409 vertical lines give ten spare lines above degree 1398.
  At 21.98 CPU-seconds each, approximately 8.60 core-hours. Two horizontal checks add
  less than two minutes. Use N=2300 on vertical lines, N=3000 on horizontal lines.
- Three orders and two primes: approximately **52 core-hours** if the other two orders
  have similar coordinate degrees and timing. This is an estimate, not a measured total.
  Reserve **70–80 core-hours for curve recovery**, including repeats and calibration.
  Re-measure coordinate degrees before allocating each other order; stop/re-estimate
  if deg_g exceeds 1600, deg_s exceeds 1300, or per-line time exceeds 40 seconds.
- Each array task: **1 core, 2 GB, 10 minutes**, eight vertical lines sequentially.
  First order: 177 tasks; do not queue all six order/prime groups at once (256 queued
  jobs is the project limit). Tasks write independently and skip verified completed data.
  These are consumed-CPU estimates. The commands below use the lane runner for local
  replay; on the cluster the orchestrator must use its cluster Python launcher with
  scheduler-assigned affinity and one thread, not the lane runner's fixed cores 8–11.
  If four cores are reserved per mostly single-core task, allocated core-hours are
  four times the CPU estimate. No cluster-affinity changes are made by this lane.
- Assembly: initially 1 core, 4 GB, 30 minutes/order/prime. This bound is an estimate;
  only the interpolation algorithm's planted control has run, not a 1409-line assembly.
- **Closure is NOT included in this cost.** A generic-coordinate resultant can have
  degree about 1583*1591=2,518,553 before known factors are stripped. M57's unmodified
  `res_modp.py` materializes evaluation arrays: one 2.5-million by 1600 int64 array is
  about 32 GB, with several copies. It is unsuitable for a local 3 GB replay. Chunked
  evaluation or a new elimination method needs its own calibration after curves exist.
  Do not represent 52 core-hours as the cost of a completed plane proof.

One order/prime is below the brief's roughly 20-core-hour local threshold; the entire
campaign is about 52 core-hours before closure. Using the D3 stop option, this lane
hands back the calibration instead of starting one part of a closure campaign whose
total cost and final algorithm are still unresolved. This does not declare I4 dead.

## Rebuild and calibrate

From the repository root, with all outputs inside X38:

```bash
bash swarm/X38/reproduce.sh
```

This reconstructs the raw/core files, the two-prime certificates, coordinate-line
degrees, special-line unit checks, and the first pruned sampler input. All Python runs
through `swarm/sw run X38`. Large regenerable files remain in `swarm/X38/work/`.

First order/prime horizontal anchors:

```bash
SW_TIMEOUT=600 swarm/sw run X38 swarm/X38/plane_samples.py sample \
  swarm/X38/work/core11.pkl swarm/X38/work/l11_best_pruned.st \
  swarm/X38/work/campaign/2147483647/degasc h2 --axis g --fixed 2 --N 3000
SW_TIMEOUT=600 swarm/sw run X38 swarm/X38/plane_samples.py sample \
  swarm/X38/work/core11.pkl swarm/X38/work/l11_best_pruned.st \
  swarm/X38/work/campaign/2147483647/degasc h3 --axis g --fixed 3 --N 3000
```

For task index `x38_task` in 0..176, run the following sequential eight-line block
(the final task stops after line index 1408). The orchestrator sets the task index;
these are commands for its array wrapper, not an instruction for a lane to access a cluster.

```bash
for x38_offset in 0 1 2 3 4 5 6 7; do
  x38_j=$((8 * x38_task + x38_offset))
  [ "$x38_j" -le 1408 ] || break
  x38_a=$((101 + x38_j))
  SW_TIMEOUT=600 swarm/sw run X38 swarm/X38/plane_samples.py sample \
    swarm/X38/work/core11.pkl swarm/X38/work/l11_best_pruned.st \
    swarm/X38/work/campaign/2147483647/degasc "v${x38_a}" \
    --axis s --fixed "$x38_a" --N 2300 || exit 1
done
```

Assembly (the second horizontal line is an independent restriction check):

```bash
SW_TIMEOUT=1800 swarm/sw run X38 swarm/X38/plane_samples.py assemble \
  swarm/X38/work/campaign/2147483647/degasc/h2.D.txt \
  swarm/X38/work/campaign/2147483647/degasc \
  swarm/X38/work/campaign/D_degasc_2147483647.npz \
  --anchor 2 --check-horizontal \
  swarm/X38/work/campaign/2147483647/degasc/h3.D.txt 3
```

For each other order, first run `probe.py struct` with that order on the matching
prime's support; use `probe.py prune --other` on a fresh off-diagonal line; rebuild
the pruned struct. Reuse its exact pivot indices on every sampled line (the sampler
does this). Use `core11_p2.pkl`/`l11_p2.json`/`l11_p2.supp` for the second prime.
Do not interpret one prime's modular representatives at the other prime. The
`degasc_r7` third order must still be calibrated at the second prime before its array.

## Gates, interpretation, and work after recovery

1. A failed Pade bound, nonzero numerator tail, or nonzero full coefficient residual
   invalidates that sample. Never turn a timeout or missing file into a curve datum.
2. If a normalization value vanishes, replace that vertical line by a fresh g value.
   If spare coefficients or the second horizontal check fail, stop and diagnose
   specialization cancellation or underestimated degrees; do not continue to closure.
3. Successful assembly is a **CLAIM from interpolation**, not a full bivariate
   certificate. Exact identities on finitely many lines alone do not prove the global
   identity without a valid degree bound. Reconstruct/check the cofactor identities
   (preferably in streamed batches) or supply deterministic rational-degree bounds
   before promoting evidence. This is an explicit remaining engineering/proof task.
4. Compute actual bivariate common factors. A small gcd on the tested diagonal line
   does not exclude other curves (theorem.md section 5). Known vertical lines g=6,-12
   are `[1]` with CORE10 at the same two primes (`runs/wline_P_G.txt`); g=0,s=0 are
   outside the plane's domain. All other shared curves/points require closure.
5. Strip only verified factors, use a generic linear coordinate change when needed
   to obtain constant leading coefficients, then calibrate streamed resultants and
   their gcd. Residual points, including extension-field points, need exact slice tests.

Possible outcomes: three validated certificates with no common zero off the closed
lines decide this one plane mod p; a shared new curve or residual points produce a
smaller explicit subproblem; failed interpolation/rank checks mean this fixed support
or degree model is insufficient. Neither successful recovery nor a timeout decides
all parameters, h0=0, or anything over Q.
