+++
id = "deae1a77"
title = "Off-round stage-9 axis rank drops in class T (X79)"
kind = "side result"
group = "Q6 exceptional data"
tags = ["sym", "MHS"]
status = "proved"
updated = "2026-12-03 21:15 by the record's referee of round 15's close (Claude Opus 5.5)"
statement = """
For every a, d > 0 there is an analytic member of class T ([[54ffed61|Exceptional tokamaks: E_all = E_15, and
exceptional iff an actual non-Killing V(B) germ (X79)]]) with axis Hessian diag(a, d) and stage-9 axis rank <= 672 (a
truncated invariant shear through degree 8). The explicit member with (a, d) = (1, 2) has axis Jacobian nullities 59,
64, 68 at L = 9, 10, 11 and is regular at stage 11. So axis rank 673 at stage 9 is not necessary for regularity, and the
axis drop locus is not the round stratum."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Off-round stage-9 axis drops ... Grade: ACCEPTED (exact) for the (1, 2) member; accepted in outline for all (a, d). ...
This refutes the brief's working hypothesis (BRIEF.md part 1, BRIEF_NOTES "drop set is the round stratum") (X79 REVIEW,
verdict 5)"""
verdict_refs = ["swarm/X79/REVIEW.md#5. Off-round stage-9 axis drops"]
covers = "the explicit member with (a, d) = (1, 2)"
note = """
The lane's X18 ranks at two primes and its exact meridional rank over Q (rerun); independently the referee's engine,
from the normalized flux only (own Cauchy-Kovalevskaya solver): dim V_8, V_9, V_10 = 24, 25, 25 at 40009 and 40031, i.e.
nullities 59, 64, 68 by the strain form. Rank over Q >= 672 from the primes and <= 672 from the exact jet."""
files = ["swarm/X79/axis/design.md", "swarm/X79/review/core/t3_design.txt"]
checked_by = ["96de3ac4|X18's stage-L criterion in strain form: dim ker J_L = 4L - 1 + dim V_(L-1)(B) (X79)"]

[[evidence]]
level = "proved"
grade = "accepted in outline"
verdict = """
Grade: ACCEPTED (exact) for the (1, 2) member; accepted in outline for all (a, d). ... The general construction (two 2x2
determinants -168d^2, -672ad^2) I read; X18 ranks at (a, d) = (3, 1) and (2, 5) are also 672 at both primes (X79 REVIEW,
verdict 5)"""
verdict_refs = ["swarm/X79/REVIEW.md#5. Off-round stage-9 axis drops"]
files = ["swarm/X79/axis/design.md", "swarm/X79/review/core/rerun_design_other_ad.txt"]
+++
A brief's working hypothesis ("the drop set is the round stratum", from random-line scans) is refuted; nothing in the
graph stated it. Random-line scans cannot see a drop family fixed by data of degrees 5-8 (X79 REVIEW, Important).
Inverse design against a proposed finite criterion is the cheap test before a brief adopts it.
