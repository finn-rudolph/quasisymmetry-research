+++
id = "13aaadad"
title = "Stage 10 excludes the real E_T jet (M65)"
kind = "finite statement"
group = "Q2 E_T"
tags = ["AX", "real"]
status = "proved"
updated = "2026-11-27 16:37 by the graph cleanup agent of round 11's close (Claude Opus 5.5)"
statement = """
At the real invariant stage-9 jet y_T of M40's model over (h, g, s) = (1, 2.98762817159572731809...,
1.15386001185080222168...) with v(y_T) in Pi(y_T) (the point refuting [[45dd7b17|(R_A) over R]]), the CORE10 stage-9
point with nr2 = q/2, ni2 = -r/2 exists and the five informative stage-10 rows core[8], core[5], core[9], core[6],
core[17] are non-zero there (signs +, +, -, +, +): stage 10 excludes y_T although M40's stage-9 test is silent."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Stage 10 excludes the E_T jet: ACCEPTED (exact, computer-assisted), with the referee's parametric certificate (M65
REVIEW, verdict 5)"""
verdict_refs = ["swarm/M65/REVIEW.md#5"]
note = """
Parametric Krawczyk (mpmath iv) on CORE10's stage-9 core with the parameters in a box of relative radius 2^-480
around the stored E_T parameters (it contains the true ones); certified signs of the five rows on X x P;
nr2 - q/2 and ni2 + r/2 are 1e-361 with q, r exact from the Q-model at the stored jet (the dictionary q = 2 nr2,
ni2 = -r/2 confirmed to 361 digits at this jet). The dictionary is
[[e78f3c05|Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates)]], ACCEPTED (exact) for all s0
(M89 REVIEW verdict 1; this jet has s != 0); the match's uniqueness is this entry's own."""
stage = "10"
engines = "CORE10 (referee: mpmath iv; lane: m65_core at the midpoint parameters)"
files = [
  "swarm/M65/result.md (Sec. 4.3)",
  "swarm/M65/s11_transport.py",
  "swarm/M65/runs/transport_ET1_k22.txt",
  "swarm/M65/review/ref_iv_transport.py",
  "swarm/M65/review/ref_iv_transport.txt",
]
depends_on = ["73a41666|CORE10", "388e24d8|M40's engine", "e6534b44|python-flint",
              "e78f3c05|Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates)"]
+++
Over R at a certified point of D_ell: M40's stage-9 mechanism fails ((R_A), [[45dd7b17|(R_A) over R]]) and stage 10
still excludes the jet, the pattern of K7 and of [[c9108d5f|(R) fails at exceptional parameters]]. M65's numerical walk
along E_T(R) (h in [0.405, 1.807], all in D_ell) keeps the five signs except core[6], which changes sign near
h = 0.45 (numerical, M65 REVIEW verdict 7). Extended to every certified real point of E_T over h = 1 (this jet is
one of them): [[b439afee|Stage 10 excludes the 1464 certified real E_T jets over h = 1 (M81)]].
