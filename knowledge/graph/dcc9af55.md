+++
id = "dcc9af55"
title = "Single-well admissibility of strength data"
kind = "side result"
group = "Orbit diagnostics"
tags = ["QS", "physics"]
status = "proved"
updated = "2026-12-13 19:10 by the record's referee of round 23 (Claude Opus 5.5)"
statement = """
On smooth angular strength data with w = iota - N != 0, fixed cuts and uniform phase and turning-height band, the
wrong-slope integral with cut penalties of X166 topology.md (1) bounds the probability that the single-well condition
fails and counts expected extra crossing pairs under good cuts. No positive threshold on the two-term residual E with
fixed transform and depth suffices when the poloidal frequency is unrestricted. For finite spectra a bilinear
enclosure gives inner and outer height brackets in exact arithmetic, and at a nondegenerate lower cusp the local
count starts at order 5/2."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
22. ACCEPTED. Topology, count and interval. ... 23. ACCEPTED. Topology, counterexample and exact test family. ...
This precludes a general scalar threshold on angular inputs. ... 24. ACCEPTED. Topology, moving cusp and onset.
(X166 REVIEW, Verdicts on well topology, items 22-24; Proposed graph text, single-well admissibility, Proved,
ACCEPTED)"""
verdict_refs = ["swarm/X166/REVIEW.md#Verdicts on well topology", "swarm/X166/REVIEW.md#Proposed graph text"]
note = """
A zero integral is weaker than strict success everywhere; isolated tangencies can prevent termination; no rounding
enclosure is built into the float64 tests."""
files = ["swarm/X166/topology.md"]

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
25. ACCEPTED for four finite cosine tables only. ... At each cutoff the real polynomial on phi = u + t/(iota - 4) has
at least four simple crossings in (-pi,pi) of the projected fractional height q. (X166 REVIEW, Verdicts on well
topology, item 25)"""
verdict_refs = ["swarm/X166/REVIEW.md#Verdicts on well topology"]
covers = """
The four stored HSX cosine tables at s = 25/126 and 9/14, cutoffs (40,24) and (56,32): the single-well condition fails
at the stated heights and phases."""
note = """
112-bit Arb balls from the stored coefficients and transforms treated as exact dyadics. Does not certify the export
from VMEC, unrepresented modes or the physical device; the physical transform remains numerical."""
files = [
  "swarm/X166/review/hsx_cosines.json",
  "swarm/X166/review/hsx_certificate.py",
  "swarm/X166/review/hsx_verify.txt",
]
depends_on = ["e6534b44|python-flint"]
+++
Defines the domain of [[c65b5cc2|Response score as a design objective (numerical)]].
