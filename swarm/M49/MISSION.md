Last updated 2026-11-19 04:11 by the orchestrator (Claude Opus 5.5)

# M49: measurement for condition (O) at O*, and a second engine for (c); time box 1.5 h (round 8)

You are lane M49 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Prior-art check: `swarm/M46/REVIEW.md` (written
19 Nov by an Opus xhigh referee with full context; its "Open ends" define this lane, so no separate check). Read also
`swarm/M46/theorem.md` (Lemma E, Theorem 1, Theorem 2, condition (O)), `result.md`, `NOTES.md` and its scripts
(`dualmult.py`, `tk.py`, `reduce3.py`), `rounds/R8/cluster_out/M43_CORE10/` (the symbolic stage-10 core), `KNOWLEDGE.md`
K53, K41, K47, and `rounds/R8/STATUS.md` row (AX)(i).

## Question

Generic validity of (AX)(i) is reduced (M46, refereed) to condition (O): the embedded length L of the stage-10 system at
the boundary orbit O*(p) is constant (= 17) for generic p = (h0, g0, s0) near p0 = (1, -2, 3/2). A proof means
exhibiting dim D_7(I(p)) >= 38 over Q(h0, g0, s0): 38 dual functionals (kernel vectors of the degree-7 Macaulay matrix
M_7(p) of the reduced system at O*(p), 3 free variables, 120 columns), rational in p, checked by substitution as a
polynomial identity. Whether that is feasible depends on the degree D in p of those vectors.

## What to do

1. Measure D: compute the reduced row-echelon kernel basis of M_7 at O*(p) mod a large prime at about 100 points on each
   of two random lines through p0; reconstruct the entries rationally in the line parameter t; report their numerator
   and denominator degrees (and whether the pivot pattern is constant along the lines; where it changes, the points).
2. If D <= about 30: write the cluster request (dense 3-variate modular interpolation, C(D+3, 3) points, and an exact
   flint verification of M_7(p) K(p) = 0 as a polynomial identity) with a generator script in your directory and
   resource estimates; post it with `swarm/sw ask`. If D is much larger: record (O) as a CLAIM with the measured D and
   stop.
3. The second engine for (c) (CORE10 rests on one engine): specialise G_sym (`coresym_L10.json.gz`) on M42's referee line
   and compare with M42's `core_line` at a few points (about 60 s per point); report agreement or the first difference.

## Deliverable and stop

`swarm/M49/result.md`: D on both lines (with the data), the decision (cluster request or CLAIM), and the (c) check.
Stop after the three steps or after 1.5 h, whichever comes first.

## Practical

Model: Fable, effort max. Cores 8-11; 3 GB per run; one heavy run at a time. Write only inside `swarm/M49/` (copy M46's
scripts). msolve only through `qslib.msolve` or `swarm/sw run`. Cluster requests: `rules/LANE.md` (`swarm/sw ask`).
