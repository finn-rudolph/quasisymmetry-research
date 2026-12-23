+++
id = "7fddd6ff"
title = "Congruent lines on a closed-line force-free quasisymmetric shell force a rotation"
kind = "lemma"
group = "One flux surface"
tags = ["MHS", "QS", "sym"]
status = "proved"
updated = "2026-12-23 09:11 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
Let B be smooth, nowhere zero and force-free on a shell of nested compact regular tori of a smooth first integral,
with all lines closed and a chart X(s,sigma,tau), X_tau = B/|B|^2, of common period in tau. Let every torus be angular
QS with nonconstant strength and one primitive helicity. If on each torus the lines are congruent as parametrized
curves, X = g(s,sigma) Y(s,tau) with smooth Euclidean motions g, then the QS generator is up to sign one fixed
rotation throughout the shell, it commutes with B, and curl B = lambda B with lambda constant on every torus. The
congruence holds automatically if all lines are circles. No analyticity and no axis are assumed."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
R3. Congruent lines on a QS band in class K force a rotation: ACCEPTED ... R2. Every circle-line QS band in K has
congruent lines, hence is symmetric: ACCEPTED (M302 REVIEW, Verdicts)"""
verdict_refs = ["swarm/M302/REVIEW.md#Verdicts", "swarm/M302/REVIEW.md#Relation to the graph"]
note = """
In the line marking the helicity is (0,±1), so the generator is the rotation on a subshell, and [[22ddbfcd|Propagation
of a fixed rotation across an angular interval]] carries it to the whole shell (Errors 5)."""
files = [
  "swarm/M302/proof.md",
  "swarm/M302/code/circles.txt",
  "swarm/M302/code/congruent.txt",
  "swarm/M302/review/raw_chart.txt",
]
depends_on = [
  "22ddbfcd|Propagation of a fixed rotation across an angular interval",
  "93bf8dad|Selection of angular QS circles in a force-free one-turn product",
]
+++
It answers, in this class, what forces a rotational subinterval on a transverse rational band ([[3899a3d5|Angular QS
throughout an interior shell of a filled equilibrium]]). Planar lines whose speed profile slides along one shape
reduce to circles if the turning number is nonzero (accepted in outline). Lines of varying shape:
[[118c0c49|Closed-line quasisymmetric shells whose lines change shape along the torus]].
