+++
id = "cdcb867a"
title = "Escape along L: the lowest unbounded background translates away at stage n + 3 (M75)"
kind = "lemma"
group = "Q2 symmetric family"
tags = ["AX", "vacuum", "sym"]
status = "proved"
updated = "2026-12-01 22:13 by the record's referee of round 13's close (Claude Opus 5.5)"
statement = """
Near the symmetric jets L, let a family of non-symmetric stage-(n + 3) jets with s0 != 0, s0 -> 0 have a_n as its
lowest unbounded background. With M64's product coordinate the translation (s_(n-1), ni_n, a_n) -> (s_(n-1) + n s0
a_n/(2h0), ni_n - s0 a_n/(2h0), 0) preserves the conditions, and the translated jets are non-symmetric stage-(n + 3)
jets with bounded backgrounds converging to a finite point of L. Its limit is either a stage-(n + 3) normalized
resonance whose germ is not symmetric, or a point where the v_s0 = 0 half of J_(n+3) has a kernel."""

[[evidence]]
level = "exact"
grade = "accepted in outline"
verdict = """
Route 2, reduction by M64's product coordinate (Sec. 2.5). Let n be the lowest index with a_n unbounded; at stage n
+ 3 the translation ... preserves the conditions (X41 REVIEW verdict 12, from M64's identity), the newest normals
enter linearly with coefficients in (h0, g0, s0) (fact 892a2711) ..., so the translated jets are non-symmetric
stage-(n+3) jets converging to a finite point of L. Accepted in outline (argument): the mechanism is right. The case
conclusions for n = 7 and n = 6 are incomplete (Errors 2) (M75 REVIEW, verdict 11)"""
verdict_refs = ["swarm/M75/REVIEW.md#11"]
note = """
The argument's setting (M75 `result.md` Sec. 2 item 5): stage-11 jets with s0 -> 0, normal coordinates -> 0 and
(h0, g0) in a compact part of X41's chart, a2..a_(n-1) bounded, truncated to stage n + 3. An argument, graded in
outline; level exact because its inputs (M64's identity through 812095de's verdict 12, the
dictionary 892a2711) are exact. The case conclusions as corrected by the referee: n = 8: no escape where route 1
([[5dcb6653|The v_s0 = 0 half of J11 along the symmetric jets is injective]]) holds; n = 7: the limit is I48 (a
stage-10 normalized resonance with non-symmetric germ) or a kernel of the v_s0 = 0 half of J10 ([[b1f6d4ba|The v_s0
= 0 half of J10 is injective on X41's chart (M75/LEAVES)]]); n = 6: the same at stage 9, where that half fails on a
curve ([[a2ecf21b|The v_s0 = 0 half fails at stage 9 (M75)]]); n <= 5 open."""
files = ["swarm/M75/result.md (Sec. 2.5)"]
depends_on = ["892a2711|Dictionary between M31's line rows and the jet-side fibre columns, stages 5-11 (M64)",
              "812095de|Local rigidity at the constructed Gamma11 backgrounds (X41)"]
+++
- Bounded backgrounds: near a finite point of L where the v_s0 = 0 half is injective, stage-11 solutions with s0 ->
  0 end over Gamma11 (M75 REVIEW, verdict 8, ACCEPTED (argument)); [[a43ac028|Normalized Gamma11 is finite (X41)]].
- M75's scan of the first-order face systems' weight-cone leading systems (961 rays, 202 classes, one prime): CLAIM,
  read in outline, no conclusion (M75 REVIEW, verdict 10): the classes with solutions over every (h0, g0) (12 of
  202) are generator artefacts. Its 156 `[1]` classes become exclusions only once domination is checked for X41's
  reduced rows ([[edcba67e|Exact-background domination along L at stage 11 (M78 Lemma D)]];
  rounds/R10/CHECKS_REVIEW.md verdict 9; old K78).
