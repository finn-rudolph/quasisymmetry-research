Last updated 2026-11-21 09:42 by X38 (Codex)

# X38 result: smaller certificates; the plane remains undecided

Deliverable **D3**, a measured and scoped limitation with a costed, unsubmitted campaign
draft. No plane of (AX)(i) was decided, no all-parameter reduction was established, and
no cluster request was registered. The useful outcome is a substantially smaller
stage-11 certificate formulation and a sharper interpretation of its exceptional factors.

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

## Measured cost and remaining limitation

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

About 1409 vertical lines imply **8.6–9 core-hours per order and prime**. Three orders
and two primes suggest **52–55 core-hours for curve recovery**, versus the prior
rough estimate of 2700. The other orders' coordinate degrees are not yet measured;
the draft reserves 70–80 core-hours and requires those calibrations before allocation.
This estimate excludes closure. Resultants can still have degree around 2.5 million,
and the unmodified M57 evaluation code would materialize several arrays of tens of GB.

This is the scoped negative: the tested improvements lower n substantially but leave
curve degrees in the thousands, and do not provide a locally completed plane decision
or a calibrated closure. It is **not** a lower bound for every certificate, and I4
is **not** declared dead. `cluster/README.md` gives one costed draft with commands,
resources, gates, and outcome interpretations; it is explicitly **not submitted**.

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
checker asserts characteristic and series-dimension agreement. `plane_samples.py`'s assembled output is explicitly
an interpolation CLAIM: sampled full-line identities do not by themselves prove a
global bivariate identity without a justified degree bound or reconstructed cofactors.

Principal replay: `bash swarm/X38/reproduce.sh`. Tools are `probe.py`,
`plane_samples.py`, `validate_tools.py`; all Python is run through `swarm/sw run X38`.
Large regenerable systems and series remain ignored under `work/`; committed evidence
is the small text logs and denominator files in `runs/`. A read-only index audit found
all 136 source/evidence files tracked and below 2 MB (`runs/record_check.txt`).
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
cheap because one polynomial parameter is handled by series; a plane adds roughly
another 1400 line reconstructions and then a much larger common-zero problem.

**New ideas / unexplained observations:** test support consistency before calling a
common factor intrinsic; prune target-unused pivot columns; exploit the g=-4h
projection degeneracy without assuming it is an affine obstruction. It remains
unexplained why the g=-4h simple pole persists in both orders although the fibre
support is consistent, and why the best stage-11 weights reduce n and d by these amounts.

Open: a full plane decision, the actual bivariate common-factor locus, a small
rectangular-module certificate, a calibrated closure, all-parameter reduction, h=0,
and exact characteristic-zero certificates. I1 is being investigated by M63; the
stage-9 norm route was not repeated. `theorem.md` also corrects the brief's finiteness
inference: a fixed affine line can miss an entire curve, even off the guards.
