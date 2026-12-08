+++
id = "b5a0c4ca"
title = "M155's certificate checker check.py (format M155/1)"
kind = "tool"
group = "Checkers"
tags = ["tool", "cert", "N"]
status = "superseded"
updated = "2026-12-07 22:40 by the graph merge of round 18 (Claude Opus 5.5)"
statement = """
`swarm/M155/check.py` (format M155/1, `swarm/M155/FORMAT_M155.md`): M152's checker extended by twisted jets (clause T),
first-exponent charts with D_shift and minors (clause P), a genericity check of the chart coordinates, a precision cut
and an alias rule. It passes M152's eleven certificates and controls. A PASS proves the certificate's conclusion at
every place of the given chart form, under the printed assumptions, except in first-exponent charts that use normalize
or the dilation split with an exponent symbol of nonzero weight, or end a branch with identity (fail-open); the normal
form remains a hand step."""

[[evidence]]
level = "exact"
grade = "accepted in outline"
verdict = """
Checker "M155/1" (check.py, FORMAT_M155.md): accepted in outline. What holds. M152's certificates and controls ... The
11 M152 certificates PASS. M152's referee exploits ... all 20 FAIL ... The lane's controls. With all 12 certificates
...: 61/61 [ok] ... X1: normalize (and the dilation split) are allowed in first-exponent charts with rho of nonzero
weight ... X2: in a first-exponent chart a branch may end with identity ... None of the 12 certificates uses
normalize, dilation or identity in a first-exponent chart ... So X1 and X2 do not touch verdicts 4-6. Missing for
ACCEPTED: fix X1 and X2 (and preferably X3/X4); add X1-X4 to controls_m155.py (M155 REVIEW, verdict 3)"""
verdict_refs = ["swarm/M155/REVIEW.md#3. Checker"]
engines = "python-flint"
note = """
Accepted in outline: two fail-open rules in the new first-exponent charts (X1: normalize/dilation with an exponent of
nonzero weight; X2: a branch closed by identity), used by no certificate. The referee re-derived every equation of all
12 certificates in an own engine from the M146 row files, so the results it checks do not rest on it alone."""
files = ["swarm/M155/check.py", "swarm/M155/FORMAT_M155.md", "swarm/M155/review/exploits_m155.txt"]
depends_on = ["e6534b44|python-flint", "eb941ee0|M152's certificate checker check.py (format M152/1)"]
+++
- Certificates checked by it: rows 1-2 of (N)'s algebraic core, [[c398917b|(R5) for algebraic orbits (X75)]]
  (alternative 1 at h_F != 0, alternative 3).
- Superseded by [[dc6ef8d6|M155's certificate checker check.py (format M155/1, commit 4534478)]]: M155-a closed X1-X4
  at their own rules (M155 REVIEW, addendum A5).
