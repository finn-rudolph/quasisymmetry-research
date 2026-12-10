+++
id = "e1fcfded"
title = "M155's certificate checker check.py (format M155/1, commit 3357330)"
kind = "tool"
group = "Checkers"
tags = ["tool", "cert", "N"]
status = "proved"
supersedes = ["dc6ef8d6|M155's certificate checker check.py (format M155/1, commit 4534478)"]
updated = "2026-12-09 21:00 by the graph merge of round 19 (Claude Opus 5.5)"
statement = """
`swarm/M155/check.py` at commit 3357330 (format M155/1, `swarm/M155/FORMAT_M155.md`; the checker accepted at 4534478
with M172's `pivot` guard): M152's checker extended by twisted jets (clause T), first-exponent charts with D_shift and
minors (clause P), a genericity check of the chart coordinates, a precision cut and an alias rule. In first-exponent
charts it rejects normalize and the dilation split unless the exponent symbol has weight 0, and rejects identity at
any depth; a symbolic leading value must be fresh (no constant, no earlier series' leading value). For the 23
certificates stored in `swarm/M152/cert/` and `swarm/M155/cert/`, a PASS proves the certificate's conclusion at every
place of the given chart form, under the printed assumptions; the normal form remains a hand step. Not for arbitrary
certificates: wrong certificates PASS through a `define` that re-chooses a variable a target or rho still uses, a
`divide` that reads a hypothesis key whose polynomial a pivot changed, and a dilation whose weight rule misses an
inverse symbol occurring only in hypotheses."""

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
Accepted at commit 4534478 for every certificate; M172 REVIEW verdict 6b restricts it to the stored ones (the entry
below). The fixes of M155-a: X1 (normalize, dilation with an exponent of nonzero weight), X2 (identity closing a
branch of a first-exponent chart), X3/X4 (a shared or constant leading value) each fail at their own rule; the
referee's 9 probes and 7 new probes N1-N7 behave as required (four rejected at the right rule, three legitimate ones
PASS), so the rules are not too strict."""
files = ["swarm/M155/check.py", "swarm/M155/FORMAT_M155.md", "swarm/M155/review/addendum_exploits_m155.txt",
         "swarm/M155/review/addendum_exploits_m155a.txt", "swarm/M155/review/addendum_controls_m155.txt",
         "swarm/M155/review/addendum_m152_regression.txt"]
depends_on = [
  "e6534b44|python-flint",
  "225e0b22|M152's certificate checker check.py (format M152/1, commit 3357330)",
]

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
The gap is real and reachable through the certificate format; the change is needed | ACCEPTED; The guard ... in pivot
closes X93's gap, in both checkers | ACCEPTED; ... Reruns: 11 + 12 certificates PASS, identical up to timings;
controls 84/84, 84/84, 67/67 | ACCEPTED (M172 REVIEW, verdicts 1-5); Rejected: pivot was not the only such gap. ...
Three wrong certificates PASS with both checkers of 7bc7a6c ... Does any stored certificate use them? No. ... All 11
probe runs FAIL, each at its intended guard or at M172's guard. All 34 certificate runs PASS: 11 M152 certificates
under each candidate, 12 M155 certificates under M155's. ... So none of the 23 uses a pattern that the three guards
forbid. This rests on one engine, python-flint, with the certificates' own data, which is the setting in which the
graph accepted them (verdict 6b)"""
verdict_refs = ["swarm/M172/REVIEW.md#Verdicts"]
engines = "python-flint"
note = """
The pivot guard as in [[225e0b22|M152's certificate checker check.py (format M152/1, commit 3357330)]]; the referee's
probes and the candidate run cover both checkers. One probe (`exponent_redefined`) proves "no first non-integral
exponent" in a first-exponent chart from no equation at all. `FORMAT_M155.md` l. 59-62 ("each equation of a branch
... vanishes at the actual point (leading data, rho, amplitudes a != 0, inverses)") omits `define`, which can move rho
or an amplitude (M172 REVIEW, Errors)."""
files = ["swarm/M172/result.md", "swarm/M172/review/run_candidate.txt", "swarm/M172/review/define_scan.txt",
         "swarm/M172/review/define_target_probe.txt", "swarm/M155/work/check_all_m155.txt"]
depends_on = ["e6534b44|python-flint"]
+++
- Open: as for [[225e0b22|M152's certificate checker check.py (format M152/1, commit 3357330)]] (M172 REVIEW, open
  questions 1-2; M155's `minors` with lincomb-named [rho] rows is one more step to compare with X93's Lean checker).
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
