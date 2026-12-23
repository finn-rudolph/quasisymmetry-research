+++
id = "302edcec"
title = "Closed-line selections with a curvature zero on the axis"
kind = "lemma"
group = "Angular fillings"
tags = ["MHS", "QS"]
status = "proved"
updated = "2026-12-23 09:11 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
In the setting of [[8a15f37d|Closed-line force-free fields with tori shrinking to the axis are weakly quasisymmetric]]
the axis curvature has a zero exactly if the differentials of |B| along the flow span rank one at a core point. Then
the linearized return is ±identity, the transported curvature is c cos(nt + t_0) with n odd for the return -identity,
so its zeros are simple and equally spaced, and the selected tori are thin of an odd order d >= 3: r_i = O(R_i^d) for
the least and largest distances from the axis."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Theorem A(1) ... ACCEPTED ... P=±I; c=c_0 cos(nt+theta_0) ... ACCEPTED ... Odd d>=3 ... r_i=O(R_i^d) | ACCEPTED (M301
REVIEW, verdicts 9, 10a, 10b)"""
verdict_refs = ["swarm/M301/REVIEW.md#Verdicts", "swarm/M301/REVIEW.md#Relation to the graph"]
note = """
Further conditions on torsion along the axis are accepted (R1-R3) or accepted in outline with the referee's repair
(R4). That the waveform coordinate is a homeomorphism is not established."""
files = ["swarm/M301/rank_one.md"]
depends_on = ["678feb40|Angular tori shrinking to the axis: axis strength, classes and curvature zeros"]
+++
Referee CLAIM: rank one holds exactly if B.u vanishes on the axis. Planar closed curves satisfying the known axis
conditions exist numerically.
