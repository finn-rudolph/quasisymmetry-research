+++
id = "edee85c6"
title = "Vacuum fields with B.grad|B| = 0 are symmetric (C7)"
kind = "side result"
group = "Degenerate branches"
tags = ["vacuum", "sym"]
status = "proved"
updated = "2026-12-12 20:05 by the graph merge of round 21 (Codex)"
statement = """
A harmonic chi with grad chi . grad |grad chi|^2 = 0 on a connected open set is a x_3 + b or a(phi + lambda x_3) +
b; so a vacuum field with B.grad|B| = 0 is symmetric, with no closed-line or compactness hypothesis."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
R31. Referee: C7 resonant_vacuum_lemma.md: ACCEPTED at the level "hand parts + logic verified, certificate rerun"
... Reran ph_proof.py: 26 PASS lines, nothing else. Not audited: that each PASS line of ph_proof.py encodes the
stated identity (script not read). Independent support: C3 proves the same statement by a different route (leaf
constraint + stacking) (swarm/P1/NOTES.md, R31)"""
verdict_refs = ["swarm/P1/NOTES.md#R31. Referee", "reports/quasisymmetry.tex"]
note = """
P1, the round-1 referee lane (its referee log); reports/quasisymmetry.tex ('Three vacuum classes', (i)) records the
same. The certificate's encoding was not audited: ACCEPTED at that level only."""
files = ["swarm/C7/resonant_vacuum_lemma.md"]

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
ACCEPTED ... In a nested filling $G\\equiv0$ alone suffices for the field conclusion without any definite label or
C7. (X140 REVIEW, verdict 4)"""
verdict_refs = ["swarm/X140/REVIEW.md#4. Integer"]
covers = """
A smooth nested filling about a closed axis, giving B = c grad(phi)."""
note = """
Section 6 is independent of the open-set classification. See also [[4a452c08|A vacuum orbit with G = g(F) and zero
rate (X140)]]."""
files = ["swarm/X140/moment.md"]
+++
C7 (ii) (formal vacuum families on a solid torus with triple-product QS are rigid motions to all orders) and (iii)
(the Weierstrass class, [[2e5d241d|No tested published exact non-symmetric equilibrium is even weakly QS (W)]]) are
in the same report item.
