+++
id = "cbd92fbd"
title = "Local criterion for jumped fibres of Z(kappa): E_0 lies over {rank 5, g = 0} and {rank <= 4} (M166)"
kind = "lemma"
group = "Z(kappa)"
tags = ["N", "vacuum", "near-axis"]
status = "proved"
updated = "2026-12-09 by the graph merge of round 19 (Claude Opus 5.5)"
statement = """
On X88's chart U, for every kappa with delta != 0, let N = (R_0, R_1, R_2, R_3, DR_1, DR_2), J_P its 6 x 7 Jacobian
at P and Z(kappa) = V(N) (= V(R_0, ..., R_7) by M163's Theorem A). If P is in Z(kappa) with rank J_P = 5, l spans the
left kernel of J_P and w(v) solves the other five equations (implicit function theorem), then near P, Z(kappa) is {v
in ker J_P: g(v) = 0} with g(v) = l . N(P + v + w(v)) (Lyapunov-Schmidt; formally also mod p); a component of
dimension >= 2 passes through P iff g is identically 0, and the second jet of g is q_P/2. If rank J_P = 4 and the
lowest forms of the two Lyapunov-Schmidt functions (after recombining proportional quadrics) are coprime, then dim_P
Z(kappa) = 1. Hence the set E_0 of [[7a3db9fc|The level-5 locus Z(kappa) is a fibre of a rank-6 profile map, a curve
off codimension 2 (M163 Theorem B)]] lies in the projection of Sigma_infinity union {rank J <= 4}, where
Sigma_infinity = {(kappa, P): rank J_P = 5, g identically 0}."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
The Lyapunov-Schmidt criterion and the reduction of E_0 (result.md §2.1; ARGUMENT in the lane). Statement. Let P in
Z(kappa) with rank J_P = 5. Near P, Z(kappa) is {v in ker J: g(v) = 0} with g(v) = l . N(P + v + w(v)). A component of
dimension >= 2 passes through P iff g is identically 0, and j^2 g = q/2. At rank 4, if the lowest forms of g_1, g_2
(after recombining proportional quadrics) are coprime, then dim_P Z = 1. Hence every point of a component of dimension
>= 2 lies in Sigma_infinity (rank 5) or in {rank <= 4}, and E_0 lies in pi(Sigma_k union {rank <= 4}) for every k.
Check. I read it line by line. ... Grade: ACCEPTED (elementary; complete as written). The expected dimensions are
counted, not justified (heuristic) (M166 REVIEW, verdict 1)"""
verdict_refs = ["swarm/M166/REVIEW.md#1"]
note = """
Over F_p the completed local ring is the formal power series ring in v_1, v_2 modulo g, so the criterion holds for
the mod-p fibres the lane computes.
The brief's trichotomy (rank 5 with q identically 0, rank <= 4, the polar locus Da Db = 0) covers every case; the
criterion holds at polar points too. The expected dimensions of the jet strata (13, 10, 6, 1, empty for codimensions
2-6) are counts, heuristic: a counterexample is a failure of the count."""
files = ["swarm/M166/result.md (§2.1)", "swarm/M166/work/m166lib.py", "swarm/M166/REVIEW.md"]
+++
- Parity at theta-fixed points (symmetric constants; M166 REVIEW verdict 6, accepted in outline; the split of J into
  blocks 4 x 3 and 2 x 4 is the lane's, numerical): rank J <= 5 there, g is even at rank 5 (its cubic vanishes; the
  decisive orders are 4, then 6), and at rank 4 with rank J_- = 1 the two quadrics are proportional. So a second-order
  test is inconclusive exactly where q is identically 0 or rank J_- = 1, which explains S4's inconclusive quadric
  test there.
- A deterministic local tool replacing the lane's series tests (M166 REVIEW, Tools): the tangent-cone certificate of
  `swarm/M166/review/sing_local.py` (`CONE=K`: initial forms of degree < K of a standard basis of I + m^K in a local
  ordering; dim V = 1 certifies, mod p at P, that no component of dimension >= 2 passes through P).
- Used by [[19a7fd1f|(T^0): is Z(kappa) empty or a curve at every kappa with delta != 0, i.e. is E_0 empty? (M163,
  M166)]].
