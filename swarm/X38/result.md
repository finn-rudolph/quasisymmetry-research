Last updated 2026-11-21 10:16 by X38 (Codex)

# X38 result: closure costed; two-prime plane campaign registered

The requested continuation beyond D3 is complete: closure is measured, a sound
global certificate check is implemented, and **X38/plane_closure** was registered
through `swarm/sw ask` at **11-21 10:12**. The request reserves **120 single-core
hours**, including about **9 hours for four resultants**, with both primes together.
Submission belongs to the orchestrator; no job was submitted by X38.

**No X38 plane is decided yet, so D1 has not been achieved.** This is a concrete,
gated campaign that can decide the nominal-stage11 h=3 plane if its certificate
cover closes. Common curves or genuine residual certificate points remain explicit
open branches. `cluster/README.md` contains commands, resources, gates and meanings.
The previous smaller-certificate results are preserved below.

## Established results and evidence

All modular mathematical conclusions below remain **CLAIM**, unrefereed. Arithmetic
identity checks are exact in the stated finite fields. Written lemmas have complete
proofs in `theorem.md`, but have not been refereed. No assertion over Q follows from
the modular computations.

| Formulation on (h,g,s)=(3,-7+2t,2+11t) | Learned support | Selected square size | Denominator degree | Evidence |
|---|---:|---:|---:|---|
| Prior CORE10, ordinary lift | 6585 | 4577 | reported 3805 / 3751 | `PRIOR_ART.md`; projection caveat below |
| CORE10, wp(2,4,1,3,2,1) lift | 2888 | 2274 | 3376 | first prime; `runs/l10_wp_degree9000.txt`, `runs/l10_wp_verify.txt` |
| Stage 11, ordinary lift | 3042 | not pursued | not measured | `runs/l11_nat_support.txt`; reverse and degree-sorted lifts give the same count |
| Stage 11, wp(2,1,3,2,4,1) lift | 1462 | 1083 | 1823 | first prime; `runs/l11_wp_degree.txt`, `runs/l11_wp_verify.txt` |
| Stage 11, wp(2,1,3,2,5,1) lift | 1206 | 1000 | **1583 / 1591** | **both 2147483647 and 2147483629**, two column orders; full coefficient identities pass |
| Same, third order degasc_r7 | 1206 | 1000 | 1589 | first prime; `runs/l11_third_degree.txt`, `runs/l11_third_verify.txt` |
| First best section, zero target columns removed | 844 | **844** | same section on checked lines | two off-diagonal point checks and exact identities on g=101,102 lines |

The 13 stage-11 weights tested are recorded in `runs/l11_w*_support.txt`; learned
support sizes range from 1206 to 4973. Only the two selected weighted formulations
were taken through denominator reconstruction. A smaller support count alone is not
a proven lower denominator degree. Stage 11 serves the analytic-field implication of
Theorem 1; its results do **not** establish the finite stage-10 statement.

The decisive line checks are `runs/l11_best_verify.txt`, `l11_best_rev_verify.txt`,
`l11_p2_verify.txt`, and `l11_p2_rev_verify.txt`: all 902 active coefficient rows
satisfy the polynomial identity, with 844 / 842 nonzero cofactors. No non-pivot
equations were discarded. Each degree reconstruction uses two independent random
projections and checks every numerator tail. These are not independent exporters;
the stage-11 source is M60's refereed core construction. The separate CORE10 special-line
writer is used for the boundary checks below.

## What the shared factors mean

For the two best orders, the line gcd has degree **17** at both primes:

    s^9 g^5 (g-6)^2 (g+12), restricted to the tested line, up to a nonzero constant.

The third order preserves this gcd at the first prime. Files: `runs/l11_best_gcd.txt`,
`runs/l11_p2_gcd.txt`, `runs/l11_three_gcd.txt`. This is a statement about line
restrictions, not a proof of the complete common-curve locus in the plane.

Full support matrices have 1057 rows and 1206 columns. At (h,s)=(3,17), both primes give:

| g | rank A | rank [A|1] | Meaning at this sampled fibre |
|---:|---:|---:|---|
| 6 | 987 | 988 | **This support cannot express 1**, regardless of pivot choice |
| -12 | 998 | 998 | A fibre expression exists; rank drops from the sampled generic rank 1000 |

Files: `runs/special_2147483647_6_rank.txt`, `special_2147483647_-12_rank.txt`, and the
corresponding `2147483629` files. Consistency at g=-12 does not establish a regular
local certificate when rank drops; `theorem.md` section 4 gives an explicit counterexample.

Both entire special lines (3,6,t) and (3,-12,t), t != 0, are `[1]` with CORE10 at
**the same two certificate primes**, in 5.2–5.6 s and about 0.10 GB. This is a
two-prime, one-writer CLAIM, not an exact result over Q. Logs: `runs/wline_P_G.txt`.
Thus failure of the learned support is distinguishable from failure of the polynomial ideal.

Three exact algebraic observations have complete written proofs in `theorem.md`:

1. M46's boundary curve C2 projects birationally after forgetting N3 except at g=-4h,
   where that projection has degree two (hg(g+16h) != 0, characteristic != 2,3).
2. At g=2h, the weighted cone representative of C4 specializes into C1 when s != 0;
   it exits the nr2 chart, not the projective boundary.
3. With fixed supports and pivots, rescaling jet variables and rows by guard-supported
   units preserves every non-guard denominator factor and its multiplicity.

The first two facts describe geometry at the observed factors. They do not prove
that the geometric changes cause the certificate poles. The third excludes ordinary
monomial rescaling as a pole-removal mechanism under its stated fixed-support hypotheses.

## Recovery and deterministic global identity

For the same best pivot section on h=3, coordinate-line degrees are **1398 in g** and
**1093 in s** (`runs/l11_g_degree.txt`, `l11_s_degree.txt`; full identities also pass
in `l11_g_verify.txt` and `l11_s_verify.txt`). Rebinding preserves the
pivot columns and rows; selecting new pivots on each line would not measure one
bivariate section.

The restartable sampler with n=844 took 21.60 and 22.98 s internally on g=101 and
g=102, including conversion, N2300 series, independent projections, all tails, and
the exact full-line identity. Peak RSS was about **1.25 GiB**. The first external
timing was 21.76 s wall / 21.98 s CPU. See `runs/sample_v101.txt`, `sample_v102.txt`,
and the small denominator/manifest files in `runs/calibration/`. The verified restart
skips completed work (`runs/sample_v102_restart.txt`).

The resumed campaign retains all numerator vectors. The current isolated sample
costs **34.68 CPU-s /34.82 wall-s** at N2300, peak1.25GiB, with all902 rows checked
(`runs/sample_v104_retained.txt`); a separate retained sample also passes
(`runs/sample_v103_retained.txt`). The earlier52–80-hour estimate is superseded:
approximately **82 core-hours** for six1419-line curves under current measurements,
with preparation/repeats included in the request's100-hour recovery allowance.
Other orders still need their coordinate-degree and timing gates at both primes.

**Exact arithmetic, unrefereed proof:** interpolate the FULL normalized numerator
vectors at L training g-values, then compare their interpolants with independently
verified vectors at a additional values, where a bounds g-degree of every original
coefficient-matrix entry. The residual has g-degree<=L-1+a and vanishes identically
on L+a distinct lines, so it is the zero polynomial. No degree assumption about the
unknown true rational numerator is needed. `closure_theory.md` gives the proof,
including normalization and Taylor-center alignment. For the measured section,
L=1399 and a=20, hence1419 lines suffice (`runs/campaign_prepare_p1_degasc.txt`).

`campaign.py` implements this deterministic gate using streamed arrays, followed by
denominator assembly. The34-extra-line stress calibration takes about6min and241MiB
for1400 training lines; the actual20-extra-line case is smaller. A1433x1433
Vandermonde solve with1100 RHS columns takes2.25s after3.51s setup. Evidence:
`runs/closure_actual_budget.txt`. These are cost measurements, not an X38 plane proof.

## Closure: cheapest method measured and calibrated law

Use actual bivariate gcds first. Strip only guarded axes and the independently
closed entire lines g=6,-12. Compute two resultants eliminating s; if an anchored
pair shares a curve but the triple does not, try linear mixtures and verify their
coprimality. Evaluate on geometric grids by polynomial convolutions in small
chunks, skipping leading-degree drops. Interpolate the formal Sylvester resultant
using the rigorous bound

    B = min(n*dA + m*dB - m*n, n*deg_g(A) + m*deg_g(B)),

where m,n are eliminated degrees and dA,dB total degrees. Take the resultant gcd;
test every remaining projection factor over its extension field. A nonconstant
gcd of all three fibre polynomials, after removing powers of s, remains OPEN.
Projection collisions alone are not common points. Complete proofs and scope are
in `closure_theory.md`; implementation is `closure.py`.

**CLAIM, exact modular replay:** complete M57 certificate curves of stripped degrees
161/223/217 give resultant degrees31535/30725 and gcd g^2389 at **both** requested
31-bit primes. The first prime also passes separate pair jobs and saved-resultant
merge. Files: `runs/closure_M57_p1_pair0.txt`, `closure_M57_p1_pair1.txt`,
`closure_M57_p1_merge.txt`, `closure_M57_p2.txt`. This reproduces an actual smaller
closure, not merely synthetic degrees.

**Measured cost / heuristic extrapolation:** at total degree1591, eliminated
degree1100 and retained degree1400, a dense8192-point block takes14.803s for both
evaluations plus14.019s for scalar resultants. The bound is2,290,200. The measured
law is (B+1)/8192 times block cost, plus interpolation: **2.238h/resultant**, about
**9h for four**, reserve12. The kernel is measured at target dimensions, so the
extrapolation is in number of blocks. A dense1,128,906-term bivariate gcd takes6.44s.
Evidence: `runs/closure_actual_budget.txt`. Earlier degree64–1600 scaling and
dense-vs-geometric comparisons are in `runs/closure_scaling.txt` and
`runs/closure_scaling_large.txt`.

Full interpolation at **2.5 million nodes** was directly measured:76.57s and
**1.99GiB**, eliminating the old tens-of-GB array obstacle. Dense fibre checks
with s-degree1100/g-degree1400 and extension degrees8,32,128,256 pass in the planted
no-common-root cases; degree256 takes6.78s,174MiB, while an actual common root stays
OPEN (`runs/fibre_bench.txt`). The campaign limits residual projection degree to2000;
factorization/time failures are NO ANSWER, not a theorem.

There is no claim that this method beats every untested F4 or direct multivariate
resultant algorithm. Actual full X38 curves, their total degrees and common locus
are still unknown. Resource and correctness gates precede each expensive phase.

## Controls, corrections, and reproducibility

The inherited `prior/padedeg.py` recreates its RNG for every weight, so its alleged
two random projections are scalar multiples of one sum. Its reported scalar degrees
are not independently confirmed common-denominator degrees. X38's new probes fix this.
M53's reconstruction has the same equal-weight pattern, but additionally checks each
numerator; verified prior certificates are not invalidated by this observation.

`runs/tool_controls.txt` records: opposite poles whose sum cancels are detected;
interpolation recovers a planted bivariate curve including vertical factors, with
ten spare lines and another horizontal restriction; a +1 numerator fault changes 64
coefficient rows and is rejected; a zero denominator is explicitly rejected. The
checker asserts characteristic and series-dimension agreement. `plane_samples.py`
alone still gives interpolation evidence. The new `campaign.py reduce` supplies
the full numerator-vector checks and residual degree bound needed for a global identity.

`runs/campaign_controls.txt` passes a planted global identity with vertical factors
and different Taylor centers, rejects a +1 numerator fault despite an updated file
hash, distinguishes projection collisions from common points, and checks genuine
quadratic-extension points. The first run exposed a python-flint modulus-context
API error; it was fixed, and the failed log remains in
`runs/campaign_controls_initial.txt`.

`runs/closure_controls.txt` compares scalar resultants with an independently written
Python-integer long-division engine at BOTH31-bit primes, and Singular at65521;
degree-drop handling and checkpoint replay also pass. Singular's resultant backend
rejects characteristics>=2^29 (`runs/closure_controls_singular_limit.txt`), so no
31-bit Singular check is claimed. `runs/closure_gate_controls.txt` covers both
coprime-mixture branches, saved-pair merge and rejection of mismatched core manifests.

Principal prior replay: `bash swarm/X38/reproduce.sh`. Smaller full closure replay:
`bash swarm/X38/replay_closure.sh`. New drivers: `campaign.py`, `closure.py`, and
`cluster/plane_campaign.sh`; cost/control scripts are committed alongside them.
All local Python was run through `swarm/sw run X38`.
Large regenerable systems and series remain ignored under `work/`; committed evidence
is the small text logs and denominator files in `runs/`. Final read-only index audit:
**165 source/evidence files tracked**, none missing or oversized
(`runs/record_check.txt`). Shell driver syntax checks pass.
No package or network use.

## What this says about the structure

**Exact, unrefereed:** the fixed-support denominator ideal is the annihilator of the
constant coefficient class in the matrix cokernel. A chosen square section can have
many extra poles. Guarded diagonal rescaling does not remove those poles; changing
the equations, support, or section can.

**Measured / heuristic:** stage 11 and a weighted point lift substantially reduce
the certificate support. Most denominator degree remains dependent on the selected
section. The two shared non-guard factors behave differently at the fibre level;
the coincidence with boundary geometry is suggestive, not an explanation. A line is
cheap because one polynomial parameter is handled by series. The plane adds about
1400 line reconstructions; the measured common-zero closure is now cheaper than
curve recovery. Global verification can use finite interpolation identities rather
than storing the entire multivariate cofactor tensor.

**New ideas / unexplained observations:** test support consistency before calling a
common factor intrinsic; prune target-unused pivot columns; exploit the g=-4h
projection degeneracy without assuming it is an affine obstruction. It remains
unexplained why the g=-4h simple pole persists in both orders although the fibre
support is consistent, and why the best stage-11 weights reduce n and d by these amounts.

Further new ideas: geometric convolution evaluation avoids the large dense
Vandermonde arrays; streamed validation exploits the low degree of original matrix
entries; coprime mixtures avoid zero anchored resultants without a shear. Actual
common curves/points after three certificates remain unexplained until recovery.

Open: a full plane decision, the actual bivariate common-factor locus, a small
rectangular-module certificate, all-parameter reduction, h=0,
and exact characteristic-zero certificates. I1 is being investigated by M63; the
stage-9 norm route was not repeated. `theorem.md` also corrects the brief's finiteness
inference: a fixed affine line can miss an entire curve, even off the guards.

Pending: **X38/plane_closure**, REQ11-21 10:12, not submitted by this lane. If the
cover has genuine residual points or curves, closing the original jet ideal there
needs another certificate/support or a separately costed F4 step. This is not
silently included in the120-hour request. No local run remains active.
