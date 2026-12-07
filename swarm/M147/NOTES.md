STATUS 22:11 | now: wrapping up | since last: critical read done, 11 small fixes applied, pdf rebuilt | next: hand back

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
A general-purpose sub-agent read the text with (C1)-(C7) as black boxes (22:03-22:10). It reported no mathematical
error outside (C1)-(C7) and re-derived the signs and identities by hand and by sympy. It listed 11 imprecisions or
small gaps, all fixed in the text by 22:10:
1. U chosen inside {W != 0}, U = (Phi|_V)^{-1}(J x Delta) (Prop. 5(a), (d)).
2. grad F = 2 b^2 T' instead of 2 b^2 kappa n, since n is undefined where kappa = 0; Gamma analytic stated in
   Prop. 3(a).
3. Lemma 7: real data as a specialization of independent bars; the barred (L2) holds by conjugation because h_F is
   real.
4. (C5): "algebraic orbit" defined (Zariski closure is a curve; X75 result.md l. 5).
5. (C4): all thirteen constants and w_0; the Nullstellensatz is cited for I(S) = I.
6. Theorem 1: h_F of the normalized pair.
7. Prop. 9: A lies inside a compact arc A_0, so (L2) holds.
8. Q~ = (1/2)(n . grad_n B + i n . grad_m B), by M126 Lemma 4.1.
9. (C7) applied along A_0.
10. dim S = 1 bullet: derivatives along P, not in Lambda.
11. Notation clashes noted (omega vs omega_F, u vs bold u, disc renamed Delta, coordinate xi).
Its verdict: the composition is sound up to these points. Its only content-bearing item was 4, now settled by
quoting X75's definition.
