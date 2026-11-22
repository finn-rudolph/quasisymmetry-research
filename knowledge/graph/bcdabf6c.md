+++
id = "bcdabf6c"
title = "rank C <= 26 at every jet (M70)"
kind = "lemma"
group = "Q2 invariant jets"
tags = ["AX"]
status = "proved"
updated = "2026-11-22 14:46 by the referee of M70 (Claude Opus 5.5)"
statement = """
In M40's model (M56's Q-model of M40's engine), the linearised odd matrix C(y) (28 x 30: the odd conditions of
stages 4-9 against the odd kernel coordinates of levels 3-8) has rank at most 26 at every jet y and every (h, g, s).
Kernel vectors: e(o8_0) (a zero column); a basis of ker B8, B8 the parameter-only 3 x 5 block of the rows 19, 20, 23
on o8_1..o8_5 (rank 3); and x = (2h + s, s, 6s, -20s, 6s) on o7_0..o7_4, annihilated by the other eight rows that see
level 7 (their parameter-only 8 x 5 block has all 5 x 5 minors identically zero), extended by a level-8 vector y with
B8 y = -(rows 19, 20, 23 on o7_0..o7_4) x."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
(S1) rank C <= 26 at every jet and every (h, g, s) ... ACCEPTED (exact, computer-assisted, on M56's Q-model of M40's
engine) (M70 REVIEW, verdict 1)"""
verdict_refs = ["swarm/M70/REVIEW.md#1"]
note = """
The four vectors checked as C k = 0 over Q[jet, h, g, s] (rankC_cert.py, rerun); the referee: all 56 5 x 5 minors of
A7 expanded to zero by sympy, M40's engine mod 33554393 (not a CRT prime) equal to the Q-model in all 521 odd entries,
rank C = 26 at random points (25 at h = 0). Second engine (CLAIM, mod p): JetSys gives rank C = 26 at 16
F_p-rational stage-9 jets of 8 slices and 25 at 4 jets over h = 0 mod 31 (comparable only at stage-9 jets)."""
files = ["swarm/M70/rankC_cert.py", "swarm/M70/runs/rankC_cert.txt", "swarm/M70/review/ref_rankC.py",
         "swarm/M70/review/ref_rankC.txt", "swarm/M70/review/ref_jetsys.py", "swarm/M70/review/ref_jetsys.txt"]
depends_on = ["388e24d8|M40's engine", "e6534b44|python-flint", "da8923c5|sympy"]
+++
- Closes the gap of M56 REVIEW verdict 2: [[b7c9bea6|At the non-rigid real jets v is not in Pi (M56)]].
- The odd analogue of K45's free even directions (odd 3 + 1, even 4 + 1). The rest of C: [[e5f61417|Odd core N of
  M40's model (M70)]].
