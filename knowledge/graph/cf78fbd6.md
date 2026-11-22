+++
id = "cf78fbd6"
title = "Source of CORE10's monomial pivots (M64)"
kind = "side result"
group = "Q2 invariant jets"
tags = ["AX", "GB"]
status = "proved"
updated = "2026-11-22 09:16 by the graph cleanup agent of round 9's close (Claude Opus 5.5)"
statement = """
In M43's elimination of qexp's (AX)(i) export to CORE10 (`rounds/R8/cluster_out/M43_CORE10/core10.log`), the exponent
vector in (h0, g0, s0) of each of the 18 pivots equals that of its block entry, plus the sum over the earlier
eliminations of (degree of the pivot row in the unknown eliminated) times (exponent vector of that pivot), minus the
exponents of the guard factors stripped from the pivot row. The block entry is the coefficient of the unknown in its
raw pivot row (qexp's normalised rows), and for ni_n (n = 4, ..., 7) the 2 x 2 minor of the raw (a_n, ni_n) block with
the pivot row of a_n, times pivot(a_n) over that row's raw a_n-coefficient; the raw block entries are constants times
s0 g0^k (a_n on rows D[.,0,.], and the minors) or h0 g0^k (nr_n on rows T[.,0,.]; s_(w-5) and ni3 on rows T[.,1,.]).
So the pivots are monomials because the block entries are."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = "U3 for CORE10: ACCEPTED (exact) (M64 REVIEW, verdict 4)"
verdict_refs = ["swarm/M64/REVIEW.md#4"]
stage = "9, 10"
note = """
piv18.py replays M43's elimination with labels and histories; its 18 pivots equal core10.log's, constants included
(rerun by the referee, byte-identical history); piv18_table.py checks the exponent vectors of all 18. The degrees and
stripped guards are read from the replay: an exact decomposition, not an independent prediction of the stage-10
exponents (M64 REVIEW, Errors 2)."""
files = ["swarm/M64/result.md (Sec. 2)", "swarm/M64/piv18.py", "swarm/M64/piv18_table.py",
         "swarm/M64/runs/piv18_L10.txt", "swarm/M64/runs/piv18_L10.json", "swarm/M64/runs/piv18_table.txt"]
depends_on = ["73a41666|CORE10", "8da8c3b8|qexp", "e6534b44|python-flint"]
+++
- By [[892a2711|Dictionary between M31's line rows and the jet-side fibre columns, stages 5-11 (M64)]] the block
  entries are single 2-jet entries (s, g, h, h s) times powers of g0 (from W0 = 2 g0 and the c-jet pivots): the
  per-stage block is triangular with monomial leading entries, and the linear forms g0 + 8m(h0+s0),
  g0 + 8m(2h0+s0) (m = (l+1)/2 on a row of transverse level l) are other entries of the same block, met only by other
  pivot orders. This answers `rounds/R9/IDEAS.md` U3 for CORE10; for M48's and M52's cores it is a reading.
- At s0 = 0 the a-columns vanish; 8h0 + g0 and 16h0 + g0 are forced only at stages 5-6 (single rows), 24h0 + g0 is not
  special (CLAIM, M64 REVIEW verdict 7).
