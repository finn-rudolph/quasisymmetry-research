+++
id = "ec89daa4"
title = "M50's own core and CORE10 generate the same ideal (M62)"
kind = "side result"
group = "Exporters and engines"
tags = ["AX", "engine"]
status = "proved"
updated = "2026-11-21 10:02 by the referee of M62 (Claude Opus 5.5)"
statement = """
M50's core (e50 with its own c-jet pivot rows, then M50's Singular elimination swarm/M50/elim_line.py; 19
polynomials, swarm/M50/runs/elim_sym.core.out, sha256 415b9ca9) and the 19 polynomials of CORE10 generate the same
ideal of R[s1v, s2v, nr2, nr3, ni2], R = Q[h0, g0, s0][1/(h0 g0 s0)]; so do their stage-9 parts (7 and 5
polynomials)."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
ACCEPTED (proved, relative to (A1), the code checks of verdict 5, M50 REVIEW v3 and the CORE10 log). It holds over R_e
as well (referee's addition) (M62 REVIEW, verdict 6)"""
verdict_refs = ["swarm/M62/REVIEW.md#6"]
note = """
The lane proved it over R[1/(8h0 - g0)] (lemma_pivot.md, Corollary). Over R: M50's only non-monomial content, 8h0 - g0
in raw row D[0,3,0] = (8h0 - g0) D[0,0,1], leaves a duplicate (referee, `swarm/M62/review/own_d030.py`). Stage 9: pass
10 touches no stage-9 row (referee's pass-9-only run). M50's core is git-ignored; it regenerates from git
byte-identically (`swarm/M62/review/rerun.sh`)."""
files = ["swarm/M62/lemma_pivot.md (Corollary)", "swarm/M62/REVIEW.md (verdict 6)", "swarm/M62/review/referee_log.txt"]
depends_on = [
  "a4731932|Pivot independence of unit-pivot eliminations (M62)",
  "73a41666|CORE10",
  "4031ca90|e50",
  "8da8c3b8|qexp",
  "a2adde55|M62's identity checkers",
  "8940ea6a|Singular",
]
+++
Consequence: OCERT's verifier on M50's own core (M62 prior test T1) checks another generating set of the same ideal;
the chain of [[fc3ae9bc|(AX)(i) generic validity]] does not need it.
