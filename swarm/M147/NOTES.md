STATUS 22:06 | now: waiting for internal critical read of the text | since last: result.md written; dependency closure computed (check/closure.py) | next: apply reader findings, final sync

# M147 notes

## Route (decided 21:58)
- Field step proved inline (Lemma N (a), (b) re-proved in 10 lines: W u = grad F x grad G everywhere, so u(W) = 0
  everywhere; W = -Hess psi(Z, Z), Z = grad F x B). Local flow box only (no chi mod circulation).
- Trichotomy on the closure S of the orbit P(s) = (t,a,c,d,u,v,eta) on an arc with Q != 0: dim 0 (constant data),
  dim 1 (algebraic: [c398917b] says Killing = constant, contradiction), dim >= 2 ((T) rows form). No slope guard, no
  recovery, no "t constant" case, no [90f798f4] directly.
- Q = 0 on an arc: [8af2d63b] (every sign of h_F).
- Endgame from (L2) alone: h_F = (Re a)' + |a|^2 - 2 omega tau t (a = g/K, omega = w_0/4, t = 1/kappa^2,
  tau = Im(a - 2c)). Constant data on an arc -> kappa, tau constant on Gamma (analytic) -> tau = 0 (V = tau T + kappa m
  constant) -> h_F = |a|^2 > 0. Gives the stronger form for free; (N) needs h_F < 0.
- Not cited any more: M24 Lemma N, Lemma K, M126 Thm 3 (b), Cor 3.1, Prop 7.1, [4e61c220], [9a2c8571],
  [90f798f4], [5c076437], [d5aef20e].

## Pruning findings
- (a) composition: no s6 (first test). Inside (T): [d5aef20e] and the one-slope theorem still used:
  X84 algebraic_centre.md "The limiting field" (one-slope for f = +-1); X78 critical_psi.md l. 15 and fibre_four.md
  l. 12-20 compute with recovered profiles on V(G); X83 tree root phrased with Phi constant. Stated as the remaining
  question, not re-refereed.
- (b) X75 alt1.md splits on the profile constant h_F at line 3; alt1.md, alt2.md, alt3.md, arclength.md never cite
  alt1_zero/half/rone or M137 (grep). So [c398917b] at h_F != 0 needs no h_F = 0 file.
- (c) yes: one-slope used by (T)'s surface half independently of the recovery.

## Done (evidence)
- `composition.tex`/`.pdf` (7 pp): Theorem 1 (stronger form) and Corollary 2 ((N)) from (C1)-(C7). CLAIM, internally
  checked (my reading + one sub-agent critical read, below).
- `check/endgame.py` -> `check/endgame.txt`: exact sympy check of Lemma 6 from X88's field (1) and of V' = 0.
- `brief/first_test.py` rerun 21:55: passes (Laurent in t, c, d; interface identities).
- `check/closure.py` -> `check/closure.txt`: transitive closure over Uses/Assumes/Tools. Old (aaa52484) 26 facts,
  new direct inputs 23; removed exactly 4e61c220, 5c076437, 9a2c8571; nothing added.
- `result.md`: decisions (a)-(c), cited-result table, dependency sets, graph changes, corrections.

## Dead ends
- None. Pruning (a) inside (T) left as a stated bookkeeping question (X78 C7 files compute with recovered profiles;
  X84 algebraic_centre uses one-slope directly), per the brief's stop rule.

## Internal reading
(pending: sub-agent critical read of composition.tex launched 22:03)
