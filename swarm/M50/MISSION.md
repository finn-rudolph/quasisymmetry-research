Last updated 2026-11-19 05:33 by the orchestrator (Claude Opus 5.5)

# M50: a second engine for hypothesis (c) of generic validity of (AX)(i); time box 2 h (round 8)

You are lane M50 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Prior-art check: `swarm/M49/REVIEW.md` (an Opus
xhigh referee with full context, 19 Nov; its "Open ends" define this lane, so no separate check). Read also
`KNOWLEDGE.md` K38, K40, K57; `swarm/M43/REVIEW.md` (how (c) was restated: a triangular elimination with pivots
non-zero at p0; s6v free); `rounds/R8/cluster_out/M43_CORE10/` (`core10.log`: the 18 pivots in order;
`coresym_L10.json.gz`: the core), `swarm/M43/cluster/core10_sym.py`, M31's exporter `qexp` (as used by M42/M43), and
`rounds/R8/STATUS.md` row (AX)(i).

## Question

Generic validity of (AX)(i) at stage 10 over Q is proved given (c) (M42, M43, M46, M49 + OCERT, refereed). (c) says:
the stage-<=10 system of (AX)(i) in the M31 model eliminates triangularly in the order of `core10.log` (14 stage-9
unknowns, then a7v, ni7, nr7, s5v), each pivot a constant times a monomial in (h0, g0, s0), leaving the 19 polynomials
of the core in (s1v, s2v, nr2, nr3, ni2) (s6v free). It rests on one engine: the M31 exporter `qexp` plus one
elimination code; M49's rerun used the same code (K57). Both OCERT verifiers read this core, so (c) is also the common
mode of the certificate.

## What to do

1. An independently written exporter of the raw stage-<=10 (AX)(i) conditions (K38 style: build the fields from the
   jet coordinates, compute the residuals of the defining PDEs directly in Cartesian coordinates; or another model with
   a written coordinate map to M31's variables). Do not import `qexp`, `qslib.engines` or M31/M42/M43 code for this
   leg; reading their docs to fix conventions is fine.
2. At 3 random rational parameter points p (and p0 = (1, -2, 3/2)): compare your raw ideal with `qexp`'s raw ideal
   (equal ideals: mutual reduction with Gröbner bases mod a large prime, or over Q if cheap; or equal row spaces where
   the conditions are linear in the top jets).
3. On one line through p0 (e.g. p0 + t(2, 3, 5), the line M49 used): an independent elimination in Singular (from your
   exporter's conditions, CORE10's pivot order) that checks that every pivot is a constant times a monomial in
   (h0, g0, s0) on the line and that the resulting polynomials generate the same ideal as CORE10's 19 restricted to the
   line (or are proportional to them).
4. Tool hygiene asked by the referee: a hash check for `swarm/M46/m46lib.py`'s `load_core` cache against the cluster
   file. Write it as a patch proposal in your result (do not edit M46's files).
If step 1 is out of reach in the time box, say precisely why and what the cheapest independent route is (e.g. a
symbolic cluster job).

## Deliverable and stop

`swarm/M50/result.md` (and `theorem.md` if there is a proof): agreement or the first difference, with evidence levels.
Stop after the steps or after 2 h, whichever comes first.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 8-11; 3 GB per run; one heavy run at a time. Write
only inside `swarm/M50/`. msolve only through `qslib.msolve` or `swarm/sw run`; Singular installed. Cluster requests:
`rules/LANE.md` (`swarm/sw ask`).
