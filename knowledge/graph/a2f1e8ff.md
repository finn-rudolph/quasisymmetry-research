+++
id = "a2f1e8ff"
title = "Solutions equivariant under a non-isometric similarity have no compact flux surface (X16)"
kind = "side result"
group = "Q5 class (b)"
tags = ["Q5", "vacuum"]
status = "proved"
updated = "2026-12-01 21:52 by the graph merge of round 13's close (Claude Opus 5.5)"
statement = """
Vacuum class (b): a solution equivariant under a homothety or a spiral similarity, or under an isometry with
non-zero chi-scaling, has no compact regular flux surface (X16 Theorem 9). Such ansatz classes can only decide the
local germ question."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Theorem 9 (no compact regular flux surface for solutions equivariant under a homothety / spiral similarity, or under
an isometry with non-zero chi-scaling): ACCEPTED. ... Consequence: the ansatz classes of this lane could at best
decide the LOCAL question; they cannot produce flux tori (referee_round3 X16)"""
verdict_refs = ["swarm/ORCH/referee_round3.md#X16"]
note = """
X21 re-derived X16 Theorems 5, 9 without error (referee_round3 X21)."""
files = ["swarm/X16/theorem.md", "swarm/X16/result.md (Sec. 5)"]
+++
Same lane, local: Theorem 5 (the similarity reduction chi = r^m e^(k phi) f(theta), k != 0, has no witness on any
open patch) ACCEPTED; Theorems 6, 7, 10, Lemma 11 and Theorem 12 (regular translation germs <=> real zeros of a
finite differential ideal, not computed) accepted in outline (referee_round3 X16). Open for the germ question (Q5):
translation scaling with kappa != 0, non-polynomial rotation / screw profiles, homogeneity of degree m != 0, spiral
similarity.
