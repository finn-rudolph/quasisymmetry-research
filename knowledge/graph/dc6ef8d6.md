+++
id = "dc6ef8d6"
title = "M155's certificate checker check.py (format M155/1, commit 4534478)"
kind = "tool"
group = "Checkers"
tags = ["tool", "cert", "N"]
status = "proved"
supersedes = ["b5a0c4ca|M155's certificate checker check.py (format M155/1)"]
updated = "2026-12-07 22:40 by the graph merge of round 18 (Claude Opus 5.5)"
statement = """
`swarm/M155/check.py` at commit 4534478 (format M155/1, `swarm/M155/FORMAT_M155.md`): M152's checker extended by
twisted jets (clause T), first-exponent charts with D_shift and minors (clause P), a genericity check of the chart
coordinates, a precision cut and an alias rule. In first-exponent charts it rejects normalize and the dilation split
unless the exponent symbol has weight 0, and rejects identity at any depth; a symbolic leading value must be fresh (no
constant, no earlier series' leading value). A PASS proves the certificate's conclusion at every place of the given
chart form, under the printed assumptions; the normal form remains a hand step."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
X1-X4 now fail closed. Each fails at its new rule, not at a later step. ... No regression. The 12 certificates PASS.
The lane's controls are 70/70 [ok] with all 12 certificates. ... M152's 11 certificates: ALL PASS. M152's 20 referee
exploits FAIL for the same reasons as before. ... The checker's grade changes from "accepted in outline" to ACCEPTED
(verdict 3) (M155 REVIEW, addendum, Summary); The checker "M155/1" at commit 4534478 is ACCEPTED (addendum A5)"""
verdict_refs = ["swarm/M155/REVIEW.md#Addendum (round 18)", "swarm/M155/REVIEW.md#A5. The checker's grade"]
engines = "python-flint"
note = """
The fixes of M155-a: X1 (normalize, dilation with an exponent of nonzero weight), X2 (identity closing a branch of a
first-exponent chart), X3/X4 (a shared or constant leading value) each fail at their own rule; the referee's 9 probes
and 7 new probes N1-N7 behave as required (four rejected at the right rule, three legitimate ones PASS), so the rules
are not too strict. M152's 83 controls were not rerun (the fixes touch only first-exponent charts and leading values,
which M152 does not use; the lane reports 83/83)."""
files = ["swarm/M155/check.py", "swarm/M155/FORMAT_M155.md", "swarm/M155/review/addendum_exploits_m155.txt",
         "swarm/M155/review/addendum_exploits_m155a.txt", "swarm/M155/review/addendum_controls_m155.txt",
         "swarm/M155/review/addendum_m152_regression.txt"]
depends_on = ["e6534b44|python-flint", "eb941ee0|M152's certificate checker check.py (format M152/1)"]
+++
**Disputed (9 Dec, round 19; the orchestrator, `rules/ORCH.md`, A lane's life 7).** "A PASS proves the
certificate's conclusion" fails for arbitrary certificates: after M172's `pivot` guard (7bc7a6c, merged 3357330),
three wrong certificates still PASS (`define` re-choosing a target's variable, `divide` reading the hypothesis key,
the dilation's weight rule missing inverse symbols in hypotheses). It holds for the 23 stored certificates: all PASS
a copy with three more guards that rejects the probes. `swarm/M172/REVIEW.md` ("Relation to the graph"; verdict 6b),
`swarm/M172/review/run_candidate.txt`. Resolution at the round's close.

- Certificates checked by it: rows 1-2 of (N)'s algebraic core, [[c398917b|(R5) for algebraic orbits (X75)]]
  (alternative 1 at h_F != 0, alternative 3); M158's rerun of all 13 curve certificates (with M152's `curve_ii_full`)
  passes it (M158 REVIEW verdict 5).
- Limits of the format (M158 REVIEW verdicts 7, 9): the raw W11 is not expressible (a basic row is a canonical row or
  D(y) - D_y, and 32 D_e = c d t W11 modulo C3, so W11 would need a division by c d t); there is no "fan" chart kind.
  Such a kind must compute the faces itself from the canonical rows, check the cover (sub-charts for identically zero
  primaries; full exponent space or the plane reduction; its own box), check the cross-chart step, store decision
  certificates with the guards inside, and state its clauses (rational exponents, delta != 0, the h_F normalization).
- Cosmetic (addendum A4): `cert/alt3_finite.json`'s case_split still cites the first-exponent chart as "PASS, all
  residues"; no conclusion depends on it.
