+++
id = "6aa2ca0d"
title = "(AX0)(i) fails at stage 9 (exceptional curve)"
kind = "finite statement"
group = "(AX0)(i)"
tags = ["AX", "AX0", "vacuum", "census", "real", "cert"]
status = "partial"
updated = "2026-11-26 09:55 by the referee of M94 (Claude Opus 5.5)"
statement = "(AX0)(i) at stage 9 is NOT enough: it fails on an exceptional curve in (h, s)."

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
A certified real (AX0) stage-9 jet ... ACCEPTED (exact, computer-assisted, relative to M56's Q-model) (M94 REVIEW,
verdict 9)"""
verdict_refs = ["swarm/M94/REVIEW.md#9"]
covers = """
stage 9 is not enough over R: real invariant stage-9 jets at g = 0 with s != 0 and a simple zero of g on the symmetry
line exist over (h, s) = (0.5268061470913551, -0.11303949126817954...) and (1.2451754969696474, -0.74810640162962126...)
(the ends of the E_T(R) half-arcs 52560- and 50437+); not the curve"""
stage = "9"
engines = "M56's Q-model of M40's model (Krawczyk in arb, 600 bits); JetSys(9) at the midpoint (numerical)"
note = """
Krawczyk on the 28 even conditions at g = 0, e7_1 = 0 (a kernel direction there), unknowns the 27 other non-free
coordinates and s, h a dyadic rational: PASS (margins 3e-38, 1.6e-37; at 200 bits too). On the first box g'(x0) in
[0.20732346058400465 +/- 3e-26] (interval arithmetic through M40's jet map X0), so g_1 != 0 there; at the second
g'(x0) = 0.978 (numerical). All 765 equations of qslib's JetSys(9) vanish to 1e-167..1e-173 at the midpoints
(numerical, a second engine). That the exceptional set is a curve rests on the census alone."""
files = ["swarm/M94/ax0cert.py", "swarm/M94/ax0cert_52560m.txt", "swarm/M94/review/ref_ax0cert_52560m_rerun.txt",
         "swarm/M94/review/ref_ax0cert_50437p.txt", "swarm/M94/review/ref_ax0box.py", "swarm/M94/review/ref_ax0box.txt"]
depends_on = ["388e24d8|M40's engine", "e6534b44|python-flint"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = "CLAIM, M48 v8 and Errors 2"
verdict_refs = ["swarm/M48/REVIEW.md#8", "swarm/M48/REVIEW.md#Errors 2"]
stage = "9"
engines = "census"
depends_on = ["57feea1d|M48's core", "cf2727dc|msolve"]
+++
Real points: the ends of class-1 half-arcs of E_T(R) at the wall g = 0 ([[b5b9aa4b|E_T(R) at the wall g = 0: two
kinds of ends (M94)]]); 21 such half-arcs, so more real points are a minute's certification each.
