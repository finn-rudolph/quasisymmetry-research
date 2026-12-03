+++
id = "1de2d8ff"
title = "(AX)(i) on four lines (M60)"
kind = "finite statement"
group = "(AX)(i)"
tags = ["AX", "vacuum"]
status = "partial"
part_of = "73f54d5f|(AX)(i)"
updated = "2026-12-02 20:30 by the graph merge of round 14's close (Claude Opus 5.5)"
statement = """
(AX)(i) at stage 10 on the lines (t, -7, 2), (3, t, 2), (3, -7, t) and (3 + 5t, -7 + 2t, 2 + 11t): no jet at any
point with h0 g0 s0 != 0."""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = "CLAIM (M60 v1-3, v5)"
verdict_refs = ["swarm/M60/REVIEW.md#1-3", "swarm/M60/REVIEW.md#5"]
stage = "10 (also stage 11)"
primes = "both primes"
engines = "weighted F4; CORE10"
note = """
Weighted; CORE10 at both primes; stage 11. Second cores: M60's and M50's on (t,-7,2) (both primes); on the generic
line M60's (both) and M50's (65519). No K64 control at the decided weights (out of reach) (M60 v2, v5)."""
depends_on = ["73a41666|CORE10", "7ec0b7a5|M60's weighted F4", "cf2727dc|msolve"]
checked_by = ["4031ca90|e50"]

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Lines: J_10(3, 6, s0) = J_10(3, -12, s0) = J_10(3, -7, s0) = J_10(1, -2, s0) = {} for every complex s0 != 0, complex
jets included ... ACCEPTED (exact, computer-assisted), relative to M119's presentation (M123 REVIEW, verdict 2)"""
verdict_refs = ["swarm/M123/REVIEW.md#2"]
covers = "the line (3, -7, t)"
stage = "10"
note = """
Identity DEN * t^5 = sum NUM m F_j over Z (F_j M119's numerators on the line, the factor t divided out where it
divides), joint degree 46 in weights (8, 6, 4, 4, 2 | t 1). Certificates on the cluster (not in git), checked by the
lane's two programs in the jobs and by the referee's refcheck.py in REFCHK (job 31074269). 29964 rows, DEN 307 kbit;
sha256 c5ba1950.. (3m7s)."""
files = ["rounds/R13/cluster_out/M123_LINES/", "rounds/R13/cluster_out/M123_REFCHK/"]
requests = ["M123/LINES", "M123/REFCHK"]
depends_on = ["3ba63c5c|M119's stage-10 presentation (alg_jets.py; gen_full.py's numerators)",
              "920606a2|M123's family certificate tools (affcert.py, dixon_wide.c; refcheck.py)"]
checked_by = ["5ce237b1|M119's referee's direct T/D engine (direct_engine.py)"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
The six coordinate lines are [1] mod 65521 and 65519 (msolve, guard t; lane/evidence/msolve_lines.txt). CLAIM (two
primes) (M123 REVIEW, verdict 7)"""
verdict_refs = ["swarm/M123/REVIEW.md#7"]
covers = "the line (3, t, 2)"
stage = "10"
primes = "65521, 65519"
engines = "msolve on M119's presentation (lane and referee)"
files = ["swarm/M123/lane/evidence/msolve_lines.txt", "swarm/M123/review/logs/msolve_lines_referee.txt"]
depends_on = ["3ba63c5c|M119's stage-10 presentation (alg_jets.py; gen_full.py's numerators)", "cf2727dc|msolve"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
Three of M60's four lines [1de2d8ff] now lie in planes decided at two primes. (3, -7, s0) was already exact. ...
[1de2d8ff]: add an evidence line: "(3, g0, 2) lies in the plane 2h0 = 3s0, and (h0, -7, 2) in 2g0 = -7s0. Both planes
are decided at stage 10 mod 65519 and 65521 (M123 CONES), [CLAIM | two primes]." (M123 REVIEW, Addendum 2026-12-01:
CONES, Short answer, Section 3)"""
verdict_refs = ["swarm/M123/REVIEW.md#Addendum 2026-12-01: CONES"]
covers = "the lines (3, t, 2) (in the plane 2h0 = 3s0) and (t, -7, 2) (in the plane 2g0 = -7s0)"
stage = "10"
primes = "65519, 65521"
engines = "msolve master -g 1 -l 44 on M119's presentation (cone families)"
files = ["rounds/R13/cluster_out/M123_CONES/"]
requests = ["M123/CONES"]
depends_on = ["997e8979|(AX)(i) at stage 10 on nine planes through the origin, mod two primes (M123)"]
+++
The meeting point (3, -7, 2) is exact (M123 REVIEW verdict 3; on a ray of [[5be0037f|(AX)(i) at stage 10 on eight lines
through the origin (M123)]]). No exact run finished on (t, -7, 2), (3, t, 2) or the general line (M123's LINES hm72,
3g2, M60gen; `rounds/R13/JOBS.md`). The general line is the only one of the four not in a plane decided mod p: its
plane 41 s0 = 81 h0 + 23 g0 ran out of memory at both primes (M123 REVIEW, Addendum, Section 4).
