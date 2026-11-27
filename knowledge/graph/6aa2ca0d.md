+++
id = "6aa2ca0d"
title = "(AX0)(i) fails at stage 9 (exceptional curve)"
kind = "finite statement"
group = "(AX0)(i)"
tags = ["AX", "AX0", "vacuum", "census", "real", "cert"]
status = "partial"
updated = "2026-11-27 16:56 by the referee of round 11's record (Claude Opus 5.5)"
statement = "(AX0)(i) at stage 9 is NOT enough: it fails on an exceptional curve in (h, s)."

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
A certified real (AX0) stage-9 jet ... ACCEPTED (exact, computer-assisted, relative to M56's Q-model) (M94 REVIEW,
verdict 9)"""
verdict_refs = ["swarm/M94/REVIEW.md#9"]
covers = """
stage 9 is not enough over R: a real invariant stage-9 jet at g = 0 with s != 0 and a simple zero of g on the symmetry
line (g'(x0) enclosed) exists over (h, s) = (0.5268061470913551, -0.11303949126817954...), the end of the E_T(R)
half-arc 52560-; a second certified jet over (1.2451754969696474, -0.74810640162962126...) (50437+) has its simple
zero numerically (g'(x0) = 0.978); not the curve"""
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

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
13 more certified real (AX0) stage-9 jets: ACCEPTED (exact, relative to M56's Q-model) (M97 REVIEW, verdict 3)"""
verdict_refs = ["swarm/M97/REVIEW.md#3"]
covers = """
real (AX0) stage-9 jets with s != 0 at the g -> 0 ends of 13 more class-1 half-arcs (29225+, 32123+, 36520+, 40863-,
44529+, 47507-, 50437-, 53478+, 60562-, 61748+, 73837-, 82903-, 85958-), h from 0.19 to 1.42, s from -0.75 to 0.46;
kappa_6 = 30 g'(x0) != 0 at each (numerical, 10 digits); not the curve"""
stage = "9"
engines = "M94's ax0cert.py (Krawczyk on M56's Q-model, 600 bits)"
note = "PASS at 14 of 18 class-1 ends tried (50437+ already certified); the referee's rerun of 40863- is identical"
files = ["swarm/M97/runs/ax0/", "swarm/M97/runs/ax0_qcheck.txt", "swarm/M97/review/ref_ax0cert_40863m_rerun.txt"]
depends_on = ["388e24d8|M40's engine", "e6534b44|python-flint"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = "The (AX0) stage-9 jets with h s kappa_6 != 0 form a curve mod p: CLAIM (M97 REVIEW, verdict 3)"
verdict_refs = ["swarm/M97/REVIEW.md#3"]
covers = """
the curve mod 65521 in M40's model on h s kappa_6 != 0: 3605 points on a random line a h + b s = c (exact -l 2,
vdim), 2311 points on each of the h-lines h = 3 (also mod 65519) and h = 7, the same eliminant in s as
M48's model J on h = 3, 7; no jet on h = 0 with s kappa_6 != 0"""
stage = "9"
primes = "65521 (65519 on h = 3)"
engines = "M40's engine, prior/z0lib.py's core; M48's model J on two h-lines"
requests = ["M97/Z0C"]
files = ["rounds/R11/cluster_out/M97_Z0C/Z0C_L_65521_30604498.txt", "swarm/M97/runs/modelJ_lines.txt",
         "swarm/M97/runs/calib_line_h3.txt"]
depends_on = ["388e24d8|M40's engine", "cf2727dc|msolve", "e6534b44|python-flint"]
checked_by = ["57feea1d|M48's core"]
+++
Real points: the ends of class-1 half-arcs of E_T(R) at the wall g = 0 ([[b5b9aa4b|E_T(R) at the wall g = 0: two
kinds of ends (M94)]]); 21 such half-arcs, so more real points are a minute's certification each.
