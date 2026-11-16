# X32 final result: pressure-invariant jets, two proofs, unresolved stage12 decision

**Status: finished locally with a documented computational impasse. All local
runs have ended.** The nonzero-normalized-strain invariant MHS stage12
variety is not decided. No nonsymmetric field, formal solution, compact
nested tori, or general nonexistence theorem is claimed.

## Setting and evidence

Use X27's invariant normal form with B0=e_z, p0=0, dp0=e_x,
(c,alpha,delta,d,c1,r,q), c=C(0)!=0, d=D(0), c1=C'(0),
beta=delta+1 and

    2t=c(2alpha-c-d)+q-r+delta+(c1-d)/c.

The normalized strain is H_xy=H_yx=t with other entries zero. Let
F=|B|², G=B.grad F and W=B0.(grad F cross grad G). The solvers localize
by W and t explicitly; W is never assigned an arbitrary value. Every
higher pressure, field and profile coefficient remains free.

LEMMA below means a complete characteristic-zero proof. Modular models
and solver reports are exact finite-characteristic computations, not
real or rational emptiness proofs. Finite jets do not establish fields.

## Established

1. **LEMMA: the complete real zero-strain second-jet stratum survives.**
   Every real second jet in this normal form with c!=0,t=0 has an analytic
   stellarator-invariant Euclidean-symmetric MHS continuation. If delta!=0,
   the continuation can be chosen rank-two. Arbitrary low profile data and
   beta=0 are included. This proves existence of a continuation; it does
   not propagate strain vanishing from a point or classify all extensions.
   Complete Killing/Grad-Shafranov/Cauchy-Kowalevskaya proof:
   `zero_strain_theorem.md`; independent audit: `zero_strain_audit.md`.

2. **LEMMA: exact pressure-degenerate compatibility and a real boundary
   exclusion.** At the fixed second jet
   (c,alpha,delta,d,c1,r,q)=(1,1/2,-1,0,0,0,0), let
   A=p_xyy(0)/2 and K=(B_y)_yy(0)/2. Every invariant stage5 completion
   satisfies

       P=W²-12WA+40WK+64K²-3W+8A-32K+3=0.

   Independently from the original M19 equations, on the complete stage4
   family, Phi_z-Phi_y=P/2 exactly. At W=2/3,
   P=64(K-1/24)²+4/3>0, so that REAL boundary has no stage5 jet.
   The identity uses no W inverse. No whole-second-jet or complex exclusion
   follows. Proof: `beta0_sub_boundary.md`; original-row exact certificate:
   `beta0_sub_certificate.py`, `runs/beta0_sub_certificate.txt` (PASS2.54s).

3. **LEMMA/TOOL: exact invariant polynomial reduction with complete tails.**
   Clearing F in E1 and Q preserves the finite-stage ideal because F0=1.
   The full constant symbol retains every invariant coefficient, including
   both highest profile coefficients. Constant/unit pivots are explicitly
   recorded. `theorem.md` gives the equivalence proof; `mhs_model.py` and
   `symbol.py` implement it. Exact-Q generic and beta0 Z6 charts have24
   coordinates at fixed second jet; adding six second-jet parameters and
   C0 reproduces M19's31.

4. **LEMMA/TOOL: exact removal of automatic curl rows.**
   For E1*=F E1 and Q*=F Q,

       F div E1* = -Q* +(grad F-grad p).E1*
           +(FC+F²D)E2 +(F C'+F D+C+F²D')E3.

   Induction reconstructs omitted E1*_z coefficients with positive z
   exponent from retained rows and lower equations. No branch is lost.
   Stage12 becomes174rows/165columns, rank154, kernel11, with20 genuine
   conditions instead of50 raw cokernel rows. Proof and implementation:
   `syzygy_reduction.md`, `syzygy_model.py`.

## Completed stage12 models and actual solver outcomes

The total-pressure-critical fixed second jet is
(c,alpha,delta,d,c1,r,q)=(1,0,-1,0,0,0,0), beta=0,t=-1.
It is X27's second jet with a verified rank-two nonzero-strain Z6 completion.
All higher coefficients are unrestricted in these models.

| Field | Completed model | Size before guards | Outcome |
|---|---|---|---|
| F32003 | `runs/beta0_complete_p32003_L12.json`, full rows |121 equations,50 active variables,1,044,883 terms, degree9 |W*t localized msolve timed out30s; no basis |
| F32009 | `runs/syzygy_beta0_p32009_L12.json`, exact syzygy reduction |64 equations,50 active variables,538,076 terms, degree9 |30s timeout; then300s timeout with100-pair batches; no basis |

The two representations define the same original fixed-second-jet problem
in their respective fields. The equations are not claimed independent.
The final full symbol/cokernel existentially quantifies every final-level
coefficient. Final saved X entries above level3 are placeholders for memory
reduction, NOT zero constraints; only the low entries are saved for guards.

Solver evidence: `runs/beta0_L12_solve32003.status.json`,
`runs/beta0_L12_solve32009.status.json`,
`runs/beta0_L12_long32009.status.json`. The longer run stopped atdegree7
with about19,600 pending pairs and matrices around38,000 x219,000.
There is **no modular emptiness claim at either prime**, and no
characteristic-zero whole-second-jet unit certificate.

## Validation and negative results

- `runs/pipeline_validate.json`: independent original-M19 comparison of
  ALL rows and every symbol column at stages3,6,12 at both primes, plus
  six exact-Q chart specializations. All pass.
- `runs/low_chart_audit.txt`: generic, beta0 and generic W-chart cleared
  rows through Z6 vanish identically over Q. `runs/syzygy_audit.json`
  additionally checks all original Q6 rows, arbitrary off-shell syzygy
  reconstruction at both primes, and the actual stage12 symbol.
- `runs/validate_controls.txt`: X27's rational beta0 Z6 and two exact
  rank-two t0 polynomial controls pass every original row; each stage12
  control checks1794 rows. Proofs: `pressure_foundations.md`.
- Generic second jet (1,2,1,1,2,1,3), beta=2,t=3: raw L11 arithmetic
  completed, but its snapshot exceeded4GB. The syzygy model completed
  L11 (27 equations,26 active variables) and then exceeded4GB constructing
  L12. No generic stage12 model or exclusion was completed locally.
- Ordinary quotient reductions helped only modestly. Early full Groebner
  reductions on (1,0,1,0,0,0,1) completed L7 unchanged; L8/L9/L10 each
  timed out30s. Original equations were retained after failures.
- The complete W!=0 chart reached exact-Q L10 on beta0_sub, then a term
  cap. Adding the rigorously allowed real factor W-2/3 worsened expression
  growth: L9 had833,543 equation terms and7,026,593 jet terms, degree34.
  Its equation input completed, but the full snapshot exhausted memory.
  The affected metadata forbids restoring partial snapshots.
- The r-parameter path runs through exact-Q Z6 without inverting t:
  `runs/rline_Q6.txt`. The complete stage12 line is a cluster generator,
  not a completed elimination or family-wide exclusion.
- `runs/artifact_audit.json/.txt`: provenance audit passed for all eight
  solver records; input/output/source hashes verified, literal modular
  input audits retained, and every checked artifact was below2MB
  (largest1,500,000bytes). A descriptive metadata clarification is
  explicitly accounted for. No active local execution remains.

## Reproduction and handoff

Run Python ONLY through `swarm/sw run X32`; write logs under X32/runs.
The small audits are `validate_controls.py`, `pipeline_validate.py`,
`low_chart_audit.py`, `beta0_sub_certificate.py`,
`syzygy_model.py --check`, and `artifact_audit.py`.

`solve_export.py` prepares exact W/t localization without slicing other
coefficients, expands all polynomials, reduces coefficients BEFORE modular
msolve input, records hashes, and requires a completed matching-field answer.
It supports bounded threads and pair batches. Every input is chunked below2MB.

**Next meaningful work requires the cluster:** `cluster/README.md` gives
concrete commands and outcome interpretation; `cluster/generate.py` provides
standalone clean-checkout generators. Priority is the already-completed
smaller beta0 model at32009, then generic syzygy stage12, then the r-line
(c,alpha,delta,d,c1,q)=(1,2,1,1,2,3), t=(7-r)/2, with BOTH guards.
At r=7 symmetric germs exist, so an unguarded line cannot be empty.
The additional beta0_sub stratum is also packaged.

ASKs and model updates were posted through swarm/sw. No X32 launch was
recorded in `swarm/ORCH/cluster/JOBS.md` at closure; the handoff is requested,
not falsely reported running. A completed modular unit would need another
prime and a genuine Q/real certificate. Nonunit bases would need component
and real-locus analysis. All-second-jet exclusion, a whole-slice Q certificate,
formal integrability, and the compact-torus question remain open.

I have no further promising local route after the documented model, quotient,
localization and solver variants under4GB. This is a partial research result
and explicit handoff, not a solution of the original equilibrium problem.
