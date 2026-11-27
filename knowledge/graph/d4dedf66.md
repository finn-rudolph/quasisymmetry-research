+++
id = "d4dedf66"
title = "Strata of the one-prime lift of (AX0)(i) at 65521 (X47)"
kind = "lemma"
group = "(AX0)(i)"
tags = ["AX", "AX0", "vacuum", "cert"]
status = "proved"
updated = "2026-11-27 15:24 by the referee of X49's continuation (Claude Opus 5.5)"
statement = """
Strata of the one-prime lift of (AX0)(i) at 65521. Let K be a number field, v a place of K above 65521, and
(h, s, g_1, x, z, w) in K^6 with h s g_1 != 0 a zero of M48's 17-row core of model J at stage 10 (x = k3v1, z = k3v3,
w = k4v4). Then none of the following holds at v: (X) h, s, g_1 are units and one of x, z, w is not integral; (E_s)
v(s) > 0, h and g_1 are units and x, z, w are integral; (E_h) v(h) > 0, s and g_1 are units and x, z, w are integral;
(E_g) v(g_1) > 0, h and s are units, x, z, w are integral, v(z) > 0, and the linear normal matrix of the sheet
z = w - h^3 s = g_1 = 0 has rank two at the residue point."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Jet infinity over the torus, the bounded finite s-edge, the bounded finite h-edge and the rank-two sheet of the
bounded finite g1-edge: each ACCEPTED (exact at 65521) (X47 REVIEW, verdicts 4-7)"""
verdict_refs = ["swarm/X47/REVIEW.md#4-7"]
stage = "10"
primes = "65521"
engines = """
X47's chart scripts (python-flint over Q, Singular and msolve mod 65521, -l 2), M107's unit107/recon107/verify107;
HWALL2 (cluster, msolve) for the wall z = 1/32"""
note = """
(X): weights (5, 1, 4); charts x, w UNIT mod p; chart z: tau^5 in Ibar + tau^6 and Lemma G'' for a 64-element basis.
(E_s): Lemma G'' for the 62-element basis of I + s^5, which contains s^4. (E_h): v(b) > 0 for b = s g_1 + 16 z^2 - 2 z
(residue UNIT); v(b) < v(h) excluded by a unit 2 x 2 normal matrix; on (24z - 1)(32z - 1) a unit, T1 at order 4 and
T2 from the graded pieces with a three-generator complete-intersection top piece (height 3 mod p, Koszul lifting);
P/h integral at both walls (unit U_0 at 1/32; at 1/24 off the graph a = -1/(27 s), and over it by formal uniqueness);
wall 1/32: HWALL2 relative T1 at order 2 and T2 from (P, c) and (P, c, B_0, B_12); wall 1/24 off the graph: row-6 r
pivot, relative T1 at order 2, T2 from (E, B_0, B_11); the graph alpha = 0: formal h = 0 zero and a unit 3 x 3
(x, s, h) Jacobian. (E_g): z in m forces w - h^3 s in m (residue UNIT); at normal rank two n = tV + t^2 E and the 17
second-order affine equations are UNIT mod p in the charts V_g, V_z, V_w. All scripts rerun by the referee from a
regenerated core (identical); Singular std from scratch confirms the T1 at the 1/24 wall. Not in the statement: the
integral torus stratum, closed by the UNIT of model J at 65521 through M83's Lemmas U and S (a CLAIM-level input:
ec049f39, 43c16443; X47 REVIEW verdict 3)."""
files = ["swarm/X47/theorem.md", "swarm/X47/result.md", "swarm/X47/xinf.txt", "swarm/X47/sverify.txt",
  "swarm/X47/hchart.txt", "swarm/X47/hnormal.txt", "swarm/X47/hcdeflate_reg.txt", "swarm/X47/hregci_global.txt",
  "swarm/X47/hregci.txt", "swarm/X47/hregci_dim.txt", "swarm/X47/hannwall.txt", "swarm/X47/hann_wallpole.txt",
  "swarm/X47/hann_pole_graph.txt", "swarm/X47/h32flat.txt", "swarm/X47/h32relation.txt", "swarm/X47/h32height.txt",
  "rounds/R11/cluster_out/X47_HWALL2/HWALL2_30695031.txt", "swarm/X47/h24pivot.txt", "swarm/X47/h24runit2.txt",
  "swarm/X47/h24rflat.txt", "swarm/X47/h24graph.txt", "swarm/X47/goff.txt", "swarm/X47/gsecond.txt",
  "swarm/X47/gthird_all.txt", "swarm/X47/gthird_control.txt", "swarm/X47/review/ref_reruns.txt"]
requests = ["X47/HWALL2"]
depends_on = ["cec55bc5|From a mod-p UNIT to characteristic 0: thick-boundary Nakayama step (M83)",
  "2e47fe33|Family form of the thick-boundary Nakayama step; etale and reduced-fibre criteria (M85)",
  "57feea1d|M48's core", "cf2727dc|msolve", "8940ea6a|Singular", "e6534b44|python-flint"]
+++
The lift of [[ea4faafd|(AX0)(i)]]'s piece A at one prime (K84). Still open for the lift (X47 REVIEW verdicts 7-8,
10): the g_1-edge at normal rank drop and with z a unit; the corners (h, s), (h, g_1), (s, g_1), (h, s, g_1) with
bounded jets; parameter poles; jet infinity with a nonunit parameter. Over Q, piece A is already reduced to the curve
of [[6957894c|(AX0)(i) off the curve D(h, s) = 0 over Q (X47)]].
X49 (27 Nov): at the (h, s) corner, raw levels 3-6 integral and a single k4v0 pole are closed in
[[0e37d935|Raw (h, s) corner strata of the one-prime lift of (AX0)(i) at 65521 (X49, continuation)]], and two
single-direction pole strata in
[[3618a90b|Single-direction poles at the raw (h, s) corner by initial forms (X49)]]; the rest of the corner (several
unbounded directions; 40 finite centres with an s-tangent at levels 3-5 integral) stays open, and the lift stopped
there (`swarm/X49/REVIEW_2.md`); the g_1-edge rank drop and z-unit part are reduced, not closed; X47's fan scripts
reproduce byte for byte, their completeness stays CLAIM (`swarm/X49/REVIEW.md` verdicts 6-9).
