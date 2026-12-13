+++
id = "bde114cd"
title = "Resonant quasisymmetry with grad p != 0 is isodynamic (C1, C3)"
kind = "side result"
group = "Degenerate branches"
tags = ["MHS", "sym"]
status = "proved"
updated = "2026-12-12 20:08 by the graph merge of round 21 (Codex)"
statement = """
A QS equilibrium whose field strength is constant along closed field lines, with grad p != 0, is isodynamic: B =
B(P), P = p + B^2/2 (equivalently B^2 = I(psi)/T(psi)); none exists around a regular axis."""

[[evidence]]
level = "proved"
grade = "none"
verdict = """
With grad p != 0 it is isodynamic ... None exists around a regular axis. (Proved independently by C3 and C1;
refereed by P1 and P2.) (reports/quasisymmetry.tex, 'Branches closed by proof')"""
verdict_refs = ["reports/quasisymmetry.tex", "swarm/P1/NOTES.md#R14. Small-field scans"]
note = """
Refereed by P1 and P2, the round-1 referee lanes, without a grade of the four: P1's log says "C3 resonant lemma, C1
I/T lemma ...: correct" (swarm/P1/NOTES.md, R14, "REFEREE done"); P2 lists "referee work done for C3, C1"
(swarm/P2/NOTES.md, l. 4)."""
files = ["swarm/C3/lemma_resonant_isodynamic.md"]

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Pressure resonance — ACCEPTED. (X145 REVIEW, verdict 2)"""
verdict_refs = ["swarm/X145/REVIEW.md#2"]
covers = """
Isodynamicity on a single connected compact regular pressure torus with grad p != 0 and G = 0."""
note = """
This uses no extension of the QS condition to a shell. The exclusion around an axis uses the older argument."""
files = ["swarm/X145/surface.md"]
depends_on = ["caa0259d|Angular QS, resonance and common time profiles on one torus (X145)"]
+++
