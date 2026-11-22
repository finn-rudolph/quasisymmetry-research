Last updated 2026-11-21 19:11 by X38 (Codex)

# X38 cluster requests

## plane_closure

**COMPLETED; D1 achieved as a nominal-stage11 plane CLAIM at both primes.**
The original three-certificate merge was OPEN; the final locally authorized
conic runs return[1] at2147483647 and2147483629 and close its entire residual.
Independent actual-point identities pass. Exact scope and the excluded-locus
case split are in [../result.md](../result.md); proof in conic_closure.md.
No new cluster request was needed or registered. All runs are finished.

### Final conic calculation: completed, local replay only

Same per-prime core hashes as the plane certificates. Run sequentially from
the repository root, one heavy process at a time:

```bash
SW_MEM_GB=6 SW_TIMEOUT=1860 swarm/sw run X38 swarm/X38/conic_final.py 2147483647 --stage 11 --weights 4,2,6,4,10 --seconds 1800 --prefix swarm/X38/work/conic11_heavy_2147483647 > swarm/X38/runs/conic11_heavy_2147483647.txt 2>&1
SW_MEM_GB=6 SW_TIMEOUT=1860 swarm/sw run X38 swarm/X38/conic_final.py 2147483629 --stage 11 --weights 4,2,6,4,10 --seconds 1800 --prefix swarm/X38/work/conic11_heavy_2147483629 > swarm/X38/runs/conic11_heavy_2147483629.txt 2>&1
SW_TIMEOUT=120 swarm/sw run X38 swarm/X38/conic_point_crosscheck.py 2147483647 --prefix swarm/X38/runs/conic_point_2147483647 > swarm/X38/runs/conic_point_2147483647.txt 2>&1
SW_TIMEOUT=120 swarm/sw run X38 swarm/X38/conic_point_crosscheck.py 2147483629 --prefix swarm/X38/runs/conic_point_2147483629 > swarm/X38/runs/conic_point_2147483629.txt 2>&1
```

Each main run costs about13CPU-minutes, about1.23GiB reported peak. See the
result table for exact costs and the P1 clock discrepancy. The solver cap is
1800 monotonic seconds; wrapper1860 includes input generation and controls.
Both primes fit p<2^31 and pass planted controls. Complete original msolve
inputs are committed as runs/conic11_heavy_P.ms.gz, with their output bases
and full solver logs beside them; decompress into X38work for replay.
The nominal-stage11 conclusion does not imply finite stage10 on the full plane
or characteristic zero. A timeout, crash or empty output would be NO ANSWER.

The following sections preserve the completed residual analysis and original
cluster plan for reproduction, not instructions to resubmit completed work.

### Completed local follow-up: replay only

Prerequisite: orchestrator-supplied ignored inputs at
`swarm/X38/work/cluster_copy/P/closure.npz`, `P/ORDER/D.npz`, global manifests and
sha256.txt. Their hashes are checked against the committed merge logs. No network
or cluster access is used. From repository root, sequentially, one process at a
time, default3GB:

```bash
SW_TIMEOUT=600 swarm/sw run X38 swarm/X38/residual_analysis.py factor 2147483647 > swarm/X38/runs/residual_factor_2147483647.txt 2>&1
SW_TIMEOUT=600 swarm/sw run X38 swarm/X38/residual_analysis.py factor 2147483629 > swarm/X38/runs/residual_factor_2147483629.txt 2>&1
SW_TIMEOUT=600 swarm/sw run X38 swarm/X38/residual_analysis.py structure 2147483647 > swarm/X38/runs/residual_structure_2147483647.txt 2>&1
SW_TIMEOUT=600 swarm/sw run X38 swarm/X38/residual_analysis.py structure 2147483629 > swarm/X38/runs/residual_structure_2147483629.txt 2>&1
SW_TIMEOUT=600 swarm/sw run X38 swarm/X38/residual_analysis.py conic 2147483647 > swarm/X38/runs/conic_check_2147483647.txt 2>&1
SW_TIMEOUT=600 swarm/sw run X38 swarm/X38/residual_analysis.py conic 2147483629 > swarm/X38/runs/conic_check_2147483629.txt 2>&1
SW_TIMEOUT=600 swarm/sw run X38 swarm/X38/independent_fibre.py --include-special > swarm/X38/runs/independent_fibre.txt 2>&1
```

Each prime's factor stage takes about44s and584MiB; the complete conic-based
fibre check takes about5.3s and171MiB. Native calibration, already completed,
is `residual_analysis.py fibres 2147483647 --ids 1 5` under the same wrapper:
degree1649 took246s/571MiB. Do not repeat it simply to bypass the old2000-degree
gate: the structural shortcut has already checked every factor exactly.

The shortcut requires the exact conic, its substitution identities, squarefree
resultant residual and no leading drops; every hypothesis is checked. Its proof
is [../residual_theory.md](../residual_theory.md). Genuine common denominator
points mean this cover is OPEN; they do not establish jet existence. A failed
hypothesis means the shortcut cannot be used, not an empty fibre.

The earlier90-second CORE10 experiment is preserved as conic10.py. It timed
out atP1; the subsequently authorized stage11 conic follow-up above succeeds
atboth primes. The earlier timeout is not a negative mathematical result.

### Original registered plan (completed)

Original priority: medium. **Registered11-21 10:12 as X38/plane_closure**;
subsequently submitted and completed by the orchestrator, as recorded in JOBS.
Reserve **120 single-core hours**, up to32 concurrent sampler tasks, and60GB scratch.
This superseded the unregistered curve-only draft. At registration the plane
was not decided; its final two-prime stage11 status is recorded above.

Target: nominal stage11 on **h0=3, g0*s0!=0**, primes **2147483647 and2147483629**.
Three fixed sections: degasc,degasc_rev,degasc_r7 of the wp(2,1,3,2,5,1) support.
Success serves the analytic-field implication of Theorem1 on this plane; it does
not prove finite stage10, h0=0, all parameters, or characteristic zero. Modular
outcomes remain CLAIMs until the required referee/independent check.

### Measured closure and full budget

The cheapest method measured here is actual bivariate gcd, then two resultants
eliminating s, geometric-grid convolution evaluation in bounded chunks, exact
interpolation, univariate gcd, and exact extension-field fibre checks. No shear
or giant dense evaluation array is needed. This is not a claim to beat every
possible F4 or direct multivariate-resultant implementation.

| Measurement | Result | Evidence in X38 |
|---|---|---|
| Complete real M57 curves, stripped degrees161/223/217 | Resultant degrees31535/30725, gcd g^2389, both requested primes | runs/closure_M57_p1_pair0.txt, closure_M57_p1_pair1.txt, closure_M57_p1_merge.txt, closure_M57_p2.txt |
| Dense target rectangle, total1591, s-degree1100, g-degree1400, block8192 | Evaluation pair14.803s + scalar resultants14.019s; full pair estimate2.238h | runs/closure_actual_budget.txt |
| Same rectangle bivariate gcd,1,128,906 terms/curve | 6.44s including construction; benchmark peak357MiB | same |
| Interpolation at2,500,000 nodes | 76.57s, peak1.99GiB | runs/closure_scaling_large.txt |
| Streamed844x1100 numerator vectors,34 validation lines | 6.04min/1400 training lines,241MiB buffer | runs/closure_actual_budget.txt |
| 1433x1433 Vandermonde,1100 RHS columns | Setup3.51s, solve2.25s | same |
| Retained actual certificate line, N2300 | 34.68 CPU-s,34.82 wall-s,1.25GiB peak; all902 rows pass | runs/sample_v104_retained.txt |
| Full first-section preparation | Bidegree1398/1093,844 columns, original entry g-degree bound20 | runs/campaign_prepare_p1_degasc.txt |
| Dense fibre gcds, s-degree1100/g-degree1400, extension degrees8/32/128/256 | Degree256:6.78s and174MiB; actual common-root control stays OPEN | runs/fibre_bench.txt |

For eliminated degrees m,n and total degrees dA,dB the rigorous bound is

    B = min(n*dA + m*dB - m*n, n*deg_g(A) + m*deg_g(B)).

Measured law: **(B+1)/8192 times measured block cost, plus interpolation**.
Representative B=2,290,200: four resultants total about**9 core-hours**, reserve12.
The expensive kernel was measured at target dimensions; only the number of blocks
is extrapolated. Complete real M57 closure validates the assembled method; full-size
interpolation memory was measured directly. This was the pre-campaign estimate; the recovered curves and resultants now exist.

The old52–80-hour recovery estimate used a22-second sample without retained archives.
The current34.68 CPU-s/sample implies approximately**82 core-hours** for6x1419 lines.
Preparation conservatively estimates from its37.44-second calibration. Reserve100
hours for recovery/preparation/validation,12 for resultants,8 for remaining checks
and retries. Timings depend on the machine. Four allocated cores per single-thread
job would quadruple allocated core-hours; request **one core per process**.

### Deterministic identity gate

`campaign.py` retains full verified numerator vectors. For the measured section,
1399 training lines define g-polynomial interpolants;20 validation lines suffice
because every original coefficient-matrix entry has g-degree<=20. The reducer
checks EVERY numerator coefficient, uses the same denominator normalization,
aligns Taylor centers, checks the denominator fit and a second horizontal line.
Residual degree<=1418, with1419 distinct full-line identities, gives a genuine
bivariate polynomial identity. Proof: `../closure_theory.md`.

Archives are about3.7MB/line before compression, approximately5.3GB/section or32GB
for six. Reserve60GB including scratch and checkpoints. Reduction streams them;
it never materializes all bivariate cofactors. Large artifacts remain in ignored
`swarm/X38/work/`. The additional validation count is recomputed for every section.

### Commands and resources

Run from the repository root. Driver: `swarm/X38/cluster/plane_campaign.sh`.
Locally it invokes only `swarm/sw run X38`. **Only the orchestrator on the cluster**
sets `X38_SCHEDULER=1` inside a Slurm job. That mode requires SLURM_JOB_ID, uses the
scheduler's Python/affinity, and fixes thread counts to1; it does not pin cluster
jobs to workstation cores8–11. Return small sanitized logs through the usual
cluster-output workflow. No lane submits jobs or accesses the cluster.

1. **Bootstrap/calibrate: both primes together**, two jobs, **1core,4GB,30min** each.
   Raw data/core/support and each order's pruned structure/plan are regenerated in
   separate prime directories. Never reinterpret one prime's residues at the other.

   ```bash
   bash swarm/X38/cluster/plane_campaign.sh bootstrap 2147483647
   bash swarm/X38/cluster/plane_campaign.sh bootstrap 2147483629
   ```

   Inspect six `work/plane_campaign/P/ORDER/plan.txt` files. Gates: g-degree<=1600,
   s-degree<=1150 for this budget, sample<=50s, sum of calibrated sampling
   estimates<=100core-hours. The script's wider1300-degree rejection threshold
   is not permission to exceed the measured budget's1150 gate.
   Re-cost before widening gates. N is chosen from BOTH numerator/denominator
   degrees, at least2300; the initial calibration stays atN2700. Every later line
   still checks reconstruction certainty, all tails, and the entire identity.

2. **Recovery:** each order/prime gets **1core,3GB,10min** array tasks, eight lines
   sequentially per task. INDEX=0..ceil((train+extra)/8)-1 from its plan:178 tasks
   (indices0..177) for the measured section. Submit both primes in each wave.

   ```bash
   bash swarm/X38/cluster/plane_campaign.sh block 2147483647 degasc INDEX
   bash swarm/X38/cluster/plane_campaign.sh block 2147483629 degasc INDEX
   ```

   Replace INDEX with array index; repeat for degasc_rev and degasc_r7. Queue at
   most64 indices/prime/wave (128 tasks), concurrency<=16/prime, respecting other
   lanes and the256-total-job limit. Missing indices block reduction. Completed
   samples are skipped only after D/N hashes and immutable core/basis checks.
   Singular normalization/rank samples stop the gate; rebuild the plan with fresh
   nodes rather than silently dropping a line or changing its pivot basis.

3. **Global validation/assembly:** after all section samples, **1core,4GB,1h**
   per section, primes together. Repeat for all three orders.

   ```bash
   bash swarm/X38/cluster/plane_campaign.sh reduce 2147483647 degasc
   bash swarm/X38/cluster/plane_campaign.sh reduce 2147483629 degasc
   ```

   Required: D.npz and global_identity.txt with GLOBAL_POLYNOMIAL_IDENTITY_PASS,
   matching D/core/basis hashes, residual bound and sufficient distinct lines.
   Missing data or a failed comparison means NO ANSWER.

4. **Resultants:** four jobs, PAIR=0,1 at each prime, **1core,4GB,3h** each.
   Both primes together. All three global manifests must identify the SAME core
   and h=3 plane. Inputs, leading-degree tests and interpolation bounds are checked.
   Before release, inspect the actual recovered total degrees: require each
   formal resultant bound B<=2,600,000 and eliminated degrees<=1150. A sampled
   diagonal degree is not a proof of the full total degree. Re-cost if this gate
   fails; the implementation computes its bound from the recovered arrays.

   ```bash
   bash swarm/X38/cluster/plane_campaign.sh resultant 2147483647 0
   bash swarm/X38/cluster/plane_campaign.sh resultant 2147483629 0
   bash swarm/X38/cluster/plane_campaign.sh resultant 2147483647 1
   bash swarm/X38/cluster/plane_campaign.sh resultant 2147483629 1
   ```

   Only s=0,g=0 and g=6,-12 are stripped: excluded or ENTIRE fibres already closed
   at both requested primes (`../runs/wline_P_G.txt`). A common bivariate curve
   stops OPEN before resultants. Shared pair factors with triple gcd1 trigger up
   to8 linear mixtures, each checked coprime. This avoids computing zero resultants.
   Leading-degree-drop nodes are skipped. The exact bound+1 nodes establish the
   interpolation;20 extra checks alone would not suffice.

   Blocks checkpoint atomically with input hashes. A preemption/3h timeout is
   NO ANSWER; rerunning reuses valid blocks. Pair completion is not plane closure.
   Outputs: closure_R0.npz, closure_R1.npz, `.pair0/` and `.pair1/` caches.

5. **Merge/fibres:** two jobs together, **1core,4GB,1h** each.

   ```bash
   bash swarm/X38/cluster/plane_campaign.sh merge 2147483647
   bash swarm/X38/cluster/plane_campaign.sh merge 2147483629
   ```

   A resultant gcd supported on g=0,6,-12 closes immediately. Otherwise, for
   residual degree<=2000, factor it and compute all three curve gcds over EVERY
   extension field, removing only powers of s. Genuine nonzero fibre roots remain
   OPEN. Degree>2000 is a resource gate, not impossibility. Return explicit residual
   factors/extension degrees on OPEN or timeout; do not test rational points only.
   The dense benchmark is near linear through extension degree256 (6.78s there),
   making the2000-total-degree gate plausible within1h. This is a measured estimate,
   not a worst-case factorization guarantee; the timeout remains a NO ANSWER gate.

### Outcomes and audit

- Six global identities plus CLOSURE PASS at BOTH primes, together with the
  already-closed special lines, give a two-prime nominal-stage11 plane CLAIM.
  A referee must audit source reduction, interpolation proof, hashes and closure.
- A shared curve or genuine common D-fibre is an exception of this certificate
  cover, not an exhibited jet solution. Another support/certificate or original-jet
  fibre F4 is needed. This unmeasured follow-up is NOT hidden in120 hours and cannot
  be reported as D1 completion.
- Failed reconstruction, validation, factorization or resource gates mean NO ANSWER
  for that branch. Preserve evidence and re-cost; never infer emptiness.

Controls: `../runs/campaign_controls.txt` verifies a planted global identity,
vertical factors, shifted centers, a rejected numerator fault, projection collisions,
true common points and extension points. `../runs/closure_controls.txt` compares
scalar resultants with independent Python-integer Euclidean arithmetic at both31-bit
primes and Singular at65521, and tests degree-drop and checkpoint handling. Singular's
resultant backend rejects31-bit primes; this limitation is recorded explicitly.
Replay the complete analogue with `bash swarm/X38/replay_closure.sh`.
`../runs/closure_gate_controls.txt` exercises both shared-pair mixture branches,
saved-resultant merge, and rejection of certificates from different ideals.

The original campaign gated both primes together and is now complete. X38
submitted no cluster jobs itself. No X38 request remains pending.
