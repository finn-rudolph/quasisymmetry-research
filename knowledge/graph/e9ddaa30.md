+++
id = "e9ddaa30"
title = "With pressure, closed non-planar axes pass third order (M23 Theorem 6, X31)"
kind = "side result"
group = "Near-axis (round 3)"
tags = ["near-axis", "pressure", "MHS"]
status = "proved"
updated = "2026-12-13 09:03 by the graph merge of round 22 (Codex)"
statement = """
With pressure and current (X28's hierarchy, particular beta branch), on M23's class P = T = 0, kappa^2 = A + B cos 2
nu s, tau = I2 - nu/kappa^2, third order holds identically for every (nu, A, I2) with explicit constants (M23 Thm
6); M23's members with rho = I2/nu = 0, 1/5, 2/5 are closed, embedded, non-planar regular axes (X31, certified). So
third order does not obstruct closed non-planar axes with pressure."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
With pressure and current, third order holds identically for every (nu, A, I2) with explicit constants (Thm 6):
ACCEPTED (independent exact substitution reproduced) (referee_round3 M23); M23's three closed examples (rho = I2/nu
= 0, 1/5, 2/5): closed, embedded, non-planar regular axes, certified (Arb + interval Newton); independent P2
assembly confirms third order: ACCEPTED (referee_round3 X31)"""
verdict_refs = ["swarm/ORCH/referee_round3.md#M23", "swarm/ORCH/referee_round3.md#X31"]
note = """
The proof applies X28's level-n conditions (X28's hierarchy, accepted in outline); the referee's ACCEPTED rests on the
independent substitution of the constructed map into the five Boozer equations E1-E5 without X28's recurrence logic
(M23's `g0_direct.py`: [E2]_(n+1) = q times the level-n conditions, n = 2, 3, 4, with nu, A symbolic and the other
constants random rationals; [E2]_k = 0 for k <= 4 exactly at one rational point with Thm 6's constants) and on P2's
independent E1-E5 assembly at 80 digits on the three closed axes (X31). So X28's hierarchy is not taken as footing.
The class is isolated among third-order MHS solutions at the tested rational point (M23 Lemma 9, ACCEPTED, one
point)."""
files = ["swarm/M23/theorem.md", "swarm/X31/closure_proof.md", "swarm/X31/result.md (Sec. 1)"]

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
ACCEPTED (exact) ranks two and six at the actual roots by the additional minor certificate below. (M178 REVIEW, 7)"""
verdict_refs = ["swarm/M178/REVIEW.md#7", "swarm/M178/REVIEW.md#Exact finite rank at the certified roots"]
covers = "Spatial endpoint rank at the three certified X31 roots for rho=0,1/5,2/5."
note = """
At each certified root, P=pi/nu and L=3P. Independent constant curvature and torsion changes attain rank two among
P-periodic variations. The six full-period columns 1, cos(2 pi s/L), sin(2 pi s/L) in each input attain rank six.
Fixed-length geometry only, no linearized pressure constraints."""
files = [
  "swarm/M178/review/transport.py",
  "swarm/M178/review/transport.txt",
  "swarm/M178/review/minor.py",
  "swarm/M178/review/minor.txt",
  "swarm/X31/runs/closure_arb.txt",
]
depends_on = ["a7627043|Frenet endpoint rank at a multiple of a cell", "e6534b44|python-flint"]

[[evidence]]
level = "numerical"
grade = "ACCEPTED"
verdict = "ACCEPTED (numerical) for all six integrations and the 40-digit refinements. (M178 REVIEW, 2)"
verdict_refs = ["swarm/M178/REVIEW.md#2"]
covers = "Independent numerical Frenet replay at the three rounded controls."
note = """
Both returns fail on one cell. Relative displacement and angle are below 3e-15 on three cells in the float replay.
Decimal inputs differ from the certified roots. Automatic flags closed and repetitions_to_close() can give false
positives, see M178 REVIEW, Errors and overstatements."""
files = [
  "swarm/M178/closure.py",
  "swarm/M178/x31_axes.py",
  "swarm/M178/review/replay.txt",
  "swarm/M178/review/compare.txt",
]

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Thus the pilot is a closed L4 control with a specific L5 failure. (X152 REVIEW, Equations and pilot, ACCEPTED)"""
verdict_refs = ["swarm/X152/REVIEW.md#Equations and pilot"]
covers = "The same closed geometries in a separate forced P4 test."
note = """
On these roots take w=3/2, j=n(1-2A I_2^2)/4 != 0. Replace j_2=j by 0 and I_4 by I_4-Aj. The transported second pair
j(K sigma,K-A) preserves P4. At P5 F_4=0 remains necessary and fails on all three controls."""
files = [
  "swarm/X152/BRIEF_NOTES.md",
  "swarm/X152/brief/pilot.py",
  "swarm/X152/brief/pilot.txt",
  "swarm/X31/runs/closure_arb.txt",
  "swarm/X31/result.md",
]
depends_on = [
  "b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows",
  "e6534b44|python-flint",
]
+++
