+++
id = "dbf359bd"
title = "Torus identities and low-order identities in u give no sign (M4, P2, C6)"
kind = "side result"
group = "Q5 class (b)"
tags = ["Q5", "MHS"]
status = "open"
updated = "2026-12-05 22:40 by the graph merge of round 16 (Claude Opus 5.5)"
statement = """
At symmetric seeds with C != 0 a flux-torus identity adds nothing to local rigidity at the linear level, and no
identity of differential order <= 2 in u gives a sign or a vanishing (the obstruction sits at about the 8-jet). Only
geometric scalars are periodic on a torus: quantities built from x_psi (b_psi) are only quasi-periodic."""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
Section 3, rigidity on one flux surface for C != 0 at symmetric seeds: exact computations at nine seeds plus a
turning point (CLAIM, one run reproduced) ... The conclusion that at the linear level about symmetric seeds with C
!= 0 a torus identity can add nothing to local rigidity follows from Section 1 and these runs. ... Verdict on lead
4: DEAD at the linear level (moot), as M4 says (referee_round3 M4)"""
verdict_refs = ["swarm/ORCH/referee_round3.md#M4"]
covers = "symmetric seeds with C != 0 (nine seeds and a turning point, exact mod p)"
note = """
Section 4 (same verdict): the retraction of "kappa cannot vanish on a torus" is correct: b_psi is only
quasi-periodic, and kappa = 0 on a torus gives one scalar condition on the shear."""
files = ["swarm/M4/identity.md"]

[[evidence]]
level = "CLAIM"
grade = "none"
verdict = """
there is no sign or vanishing from first-order identities alone (P2 `identities.md`, I4). ... The obstruction is not
visible in any identity of differential order <= 2 in u (I5, 'What does NOT follow at low order (failed attempts,
for the record)')"""
covers = "identities of order <= 2 in u (P2, C6)"
note = """
P2's own record of failed attempts (P2 also refereed round 1), not a proof; no referee grade. The old knowledge base
(K15) listed it as "proved + record of failures"."""
files = ["swarm/P2/identities.md (I4, I5)"]
+++
Not shown: nonlinear identities on class-(b) backgrounds (referee_round3 M4: they would need O_2 or class-(b) jets).
Reopen with an identity built for class-(b) jets or a multiplier search at order >= 8.
On the axis (round 16, the R16 strategy's P2): the weak signed form at critical points of k has nothing below derivative
order 5 of the level-5 integrals ([[43a6f663|No signed identity at critical points of k below order 5 of the level-5
integrals (M140)]]); an identity with a structured multiplier (lifts of M126's (S4.1), (LM) to level 5) was not
tested, so "reopen with a multiplier search" still has no answer on the axis (M140 REVIEW, What it answers, Important).
