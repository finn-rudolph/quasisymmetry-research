+++
id = "a2adde55"
title = "M62's identity checkers"
kind = "tool"
group = "Checkers"
tags = ["tool", "engine"]
status = "proved"
updated = "2026-11-21 10:02 by the referee of M62 (Claude Opus 5.5)"
statement = """
M62's two checkers of exporter and core identities: swarm/M62/chk_flint.py (python-flint, own text parser) and
swarm/M62/chk_sing.py with tosing.py (standard library; Singular does every identity). Mode a1 (an e50 dump against a
qexp export): every qexp row is a unit of Q[h0, g0, s0][1/(h0 g0 s0)] times a distinct e50 row of the same stage, and
every other e50 row is a unit times a qexp row of lower or equal stage. Mode a2 (a core against CORE10): equality up
to sign, stage by stage, bijective off CORE10's C_14 = (2h0 - g0) C_2, with the same pivots."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = "ACCEPTED as checkers of these identities (exact) (M62 REVIEW, verdict 3)"
verdict_refs = ["swarm/M62/REVIEW.md#3"]
note = """
No shared code; shared design (dump regex, formats, greedy same-stage pairing, duplicate rule), judged sound. Faults:
the lane's 16 + 2 and the referee's 5 (a syntax error, a change inside the ideal, a non-unit multiple, a CORE10-side
coefficient, C_14), all detected; the referee's 2 controls (a unit multiple, a true duplicate) pass by design."""
files = ["swarm/M62/chk_flint.py", "swarm/M62/chk_sing.py", "swarm/M62/tosing.py", "swarm/M62/review/referee_faults.py"]
depends_on = ["e6534b44|python-flint", "8940ea6a|Singular"]
+++
