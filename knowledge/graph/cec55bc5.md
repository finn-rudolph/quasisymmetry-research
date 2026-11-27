+++
id = "cec55bc5"
title = "From a mod-p UNIT to characteristic 0: thick-boundary Nakayama step (M83)"
kind = "lemma"
group = "(AX)(ii-a)"
tags = ["AX", "vacuum", "cert", "GB"]
status = "proved"
updated = "2026-11-27 12:53 by the referee of X50 (Claude Opus 5.5)"
statement = """
M83's thick-boundary lemmas (swarm/M83/theorem.md Sec. 2, 3, 9.1). Let O be a discrete valuation ring with p in its
maximal ideal (uniformiser pi), S = O[x_1, ..., x_n], I an ideal of S, theta in S, k >= 1 and q a maximal ideal of S
containing pi. (Corollary T) If (T1) theta^k lies in I_q + pi S_q and (T2) pi is a nonzerodivisor on
S_q / (I + theta^k S)_q, then theta^k lies in I_q, and every ring homomorphism phi from S to a reduced local ring V
with phi(I) = 0 and phi^(-1)(m_V) contained in q has phi(theta) = 0. (Lemma G') Let Lambda be a local domain with
maximal ideal m and fraction field F, J an ideal of Lambda[x], and G a finite subset of Lambda[x] whose elements have
leading coefficient 1 for a monomial order. If G is a Groebner basis of the ideal it generates in F[x], every
generator of J has remainder 0 on division by G, and the image of J in (Lambda/m)[x] has the leading ideal generated
by the leading monomials of G, then J and (G) agree at every maximal ideal of Lambda[x] containing m, and
Lambda[x]/J is Lambda-flat there; both survive a local base change Lambda -> O. (Lemma C) Let Ibar be an ideal of
F_p[t, zg][x] containing zg g(t) - 1, theta and h_1, ..., h_r in F_p[x] and D in F_p[t]. If D(t) theta^k lies in
Ibar + theta^(k+1) + (h_1, ..., h_r) theta^k, then for every t0 in the algebraic closure of F_p with D(t0) g(t0) != 0,
theta^k lies in the fibre ideal Ibar(t0) locally at every point where theta = h_1 = ... = h_r = 0."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Lemma N and Corollaries T, E, R; Lemmas F, F', G, G'; Lemma V and Lemma V'; Lemma C: read line by line, ACCEPTED
(proved) (M83 REVIEW, verdicts 1-4)"""
verdict_refs = ["swarm/M83/REVIEW.md#1-4"]
note = """
Pure commutative algebra; no computation enters. CHECKPOINT_1 verdict 2 had read Lemma N, Corollary T and Lemma G'
with the same outcome."""
files = ["swarm/M83/theorem.md (Sec. 2, 3, 4, 6 item 1, 9.1)", "swarm/M83/REVIEW.md (verdicts 1-4)"]
+++
- Use (M83, `theorem.md` Sec. 6-9): a zero of the stage-10 rows that is non-integral at a place above p reduces, by
  Lemma V for one weight vector and Lemma V' (weighted blow-ups of the boundary loci, decided by valuations), to a
  boundary point q of a chart; Corollary T with theta = the boundary variable excludes it once (T1) (a statement
  modulo p about the k + 1 top pieces, Remark 6; checked by Lemma C) and (T2) (characteristic-0 flatness of
  I + theta^k, checked by Lemma G' with a basis reconstructed over Q(t) and verified in Singular) hold at q. Mod-p
  data alone never give (T2) (`theorem.md` Sec. 2 Remark 2). Lemma S (UNIT(B) and UNIT(AN) give UNIT(N)) is in
  `theorem.md` Sec. 0 (M83 REVIEW verdict 5).
- The exceptions of Lemmas G' and C are residue classes t mod v, not values of t (M83 REVIEW, Errors 1).
- Applied: [[3bf648c8|(AX)(ii-a) first target on g0 = 6]] (stratum (a)). Related:
  M46's Lemma E over C (K53) is the case k = 1 with a reduced boundary; K84.
- Family form (t a ring variable instead of one arc at a time), which removes the (T2) residue classes:
  [[2e47fe33|Family form of the thick-boundary Nakayama step; etale and reduced-fibre criteria (M85)]].
- The exact condition behind Lemma N (X50 REVIEW verdicts 1-7): a characteristic-0 point with theta != 0 cannot reach
  q exactly when u (p theta)^N lies in I with u(q) != 0 (pi for p in the arc form)
  ([[029cccaf|Valuative lift criterion: characteristic-0 centres above p are the points of V(I : (p theta)^oo)
  (X50)]]). Corollary T is one sufficient test of it. (T2) is not necessary: I = (p theta, theta^2) has theta^2 in I
  but p-torsion in every S/(I + theta^k), k >= 2. Under (T1), theta^k lies in I_q exactly when every p-torsion class
  of S/(I + theta^k) lifts to S/I. Exact consequences f with (p theta)^a f in I may be adjoined to I before (T2) is
  tested.
