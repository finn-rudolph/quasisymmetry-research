+++
id = "029cccaf"
title = "Valuative lift criterion: characteristic-0 centres above p are the points of V(I : (p theta)^oo) (X50)"
kind = "lemma"
group = "(AX)(ii-a)"
tags = ["AX", "vacuum", "cert"]
status = "proved"
updated = "2026-11-27 15:42 by the referee of X54 (Claude Opus 5.5)"
statement = """
X50's valuative lift criterion (swarm/X50/principle.md Sec. 1-2). Let p be a prime, A = Z_(p), S a finitely
generated A-algebra, I an ideal of S, theta in S, L = I : (p theta)^infinity and q a prime of S containing p.
(a) There are a valuation ring O of characteristic 0 with p in its maximal ideal m_O and a ring map phi: S -> O with
phi(I) = 0, phi(theta) != 0 and phi^(-1)(m_O) = q if and only if L is contained in q. Equivalently, no such phi has
centre q if and only if u (p theta)^N lies in I for some N >= 0 and some u in S outside q. (b) If moreover S/q is a
field and L is contained in q, then O in (a) can be taken to be the local ring of the ring of integers of a number
field at a prime above p. (c) Let X be the affine scheme over Q of finitely many polynomials with coefficients in A
(guards required nonzero written as z g - 1 with z a coordinate); homogenise them in (X_0 : ... : X_n) and let S_i be
the polynomial ring over A in the X_j / X_i, with the dehomogenised equations I_i, theta_i = X_0 / X_i and L_i as
above. Then X has no point over Q-bar if and only if L_i + p S_i = S_i for every i. (d) Let k >= 1 with
theta^k in I_q + p S_q (T1). Then theta^k lies in I_q if and only if every p-torsion element of
S_q / (I + theta^k S)_q is the image of a p-torsion element of S_q / I_q. With I^h = I : p^infinity, some theta^k
lies in I^h_q (equivalently: for some k, theta^k lies in I^h_q + p S_q and p is a nonzerodivisor on
S_q / (I^h + theta^k S)_q) if and only if L is not contained in q. (e) For
S = A[theta], I = (p theta, theta^2) and q = (p, theta): theta^2 lies in I and L = S, while theta does not lie in
I + p S and p is a zero divisor on S / (I + theta^k S) for every k >= 2."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Local criterion: ACCEPTED (proved) (X50 REVIEW, verdict 1); closed-point converse over a number field: ACCEPTED
(proved) (verdict 2); finite projective cover and global equivalence: ACCEPTED (proved) (verdict 3); sharp
thick-torsion test: ACCEPTED (proved) (verdict 6); counterexamples: ACCEPTED (verdict 7)"""
verdict_refs = ["swarm/X50/REVIEW.md#1-3", "swarm/X50/REVIEW.md#6-7"]
note = """
Standard commutative algebra, read line by line and re-derived by the referee: V(L) is the closure of
V(I) ∩ D(p theta); dominating valuation rings (Stacks 00IA); height theorem and dimension formula over the
universally catenary Z_(p) (Stacks 0BBZ, 02IJ) for (b); snake lemma and Nakayama for (d). Part (d) in the form stated
here is the referee's (X50's l. 66 adds an unneeded hypothesis, REVIEW Errors 5). (d) and (e) checked in Singular over
Z: ten ideals (membership and the lifting test agree) and the example (e) at p = 65521."""
files = ["swarm/X50/principle.md (Sec. 1-2)", "swarm/X50/REVIEW.md (verdicts 1-3, 6-7)",
  "swarm/X50/review/ref_examples.txt", "swarm/X50/review/ref_torsion.txt"]
+++
- What it says: the lifting lemmas certify one local condition. A characteristic-0 point with theta != 0 cannot
  reduce to the centre q exactly when u (p theta)^N lies in I with u(q) != 0. Lemma N and Corollary T
  ([[cec55bc5|From a mod-p UNIT to characteristic 0: thick-boundary Nakayama step (M83)]]), the family form
  ([[2e47fe33|Family form of the thick-boundary Nakayama step; etale and reduced-fibre criteria (M85)]]), the
  associated-prime tests ([[0ccb5a02|Lemma R with lengths: p-torsion is seen at the associated primes of the special
  fibre (M86)]], [[0a191581|Corner and thick units at one residue: Propositions K and V (M86)]]) and the pointwise
  valuation arguments of X45, X47 and X48 are sufficient tests of it.
- In (d) a p-torsion element is one killed by p: the test is that M[p] -> (M/B)[p] is onto, M = S_q / I_q,
  B = theta^k M (snake lemma: its cokernel is B / pB since B lies in pM; Nakayama). Read as p-power torsion, (d)
  fails: S = A[theta], I = (p^2, theta - p), k = 1 give M = Z_(p) / p^2 and B = pM != 0, yet every p-power torsion
  class of M / B lifts (`swarm/X54/REVIEW.md` verdict 5).
- (T2) is not necessary ((e)). Exact consequences f with (p theta)^a f in I may be adjoined to I before (T2) is
  tested (X50 REVIEW verdict 6).
- (b) and (c): on a chart with exact equations, a closed point of V(L mod p) is the reduction of a number-field point
  of the guarded system, that is, a counterexample. Passing all chart tests of a projective cover at p is equivalent
  to emptiness over Q, at every prime. So the global test is the problem over Q itself, and the gain is local. Charts
  with only necessary rows (adapted charts) keep the exclusion direction only.
- Known results, not new mathematics; new to the graph as the necessary-and-sufficient form. K84.
