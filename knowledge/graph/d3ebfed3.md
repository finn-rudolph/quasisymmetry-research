+++
id = "d3ebfed3"
title = "MHS stage-L conditions in strain form (X24)"
kind = "lemma"
group = "Q5 class (b)"
tags = ["Q5", "MHS"]
status = "proved"
updated = "2026-12-01 22:13 by the record's referee of round 13's close (Claude Opus 5.5)"
statement = """
MHS one-system with C0 != 0, a'/a = (C' - D)/C, T = sym grad(u/a), A = DB, P = p + |B|^2/2: on Z_(L-1), [Phi]_(L-4)
= 2[a(2 grad P . div T + 2 B . grad(T : sym A) + 2 T : A A^T)]_(L-4), linear in the strain T of u/a(p)."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
MHS strain form (C0 != 0, a'/a = (C' - D)/C, T = sym grad(u/a), A = DB, P = p + |B|^2/2): [Phi]_{L-4} = 2[a(2 grad P
. div T + 2 B . grad(T : sym A) + 2 T : A A^T)]_{L-4} on Z_{L-1}: ACCEPTED (symbolic identity reproduced)
(referee_round3 X24)"""
verdict_refs = ["swarm/ORCH/referee_round3.md#X24"]
files = ["swarm/X24/strain_check.py"]
+++
The criterion: [[0ef8be38|MHS stage-L conditions are the Taylor coefficients of Phi (M19 Lemma 1)]]; vacuum analogue:
[[37032579|Delta(u.grad F) is linear in the strain and vanishes on V(B) (M21 Lemma A)]]. With pressure the right
non-symmetry guard is the strain of u/a(p), not of u (referee_round3 X24).
