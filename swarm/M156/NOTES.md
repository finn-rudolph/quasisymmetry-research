STATUS 09:36 | now: wrapping up | since last: critical read (sub-agent) found no substantive error, 7 small gaps; all fixed in composition.tex, rebuilt (10 pp, no warnings); result.md updated | next: handback

# M156 notes

Start 2026-12-07 08:48, limit 10:48.

## Plan and findings (first pass, 09:10)
- k = 6. Binding: level-5 rows need h in C^4 (h_FFFF) and the fibre-degree-4 part of H - h(F,G); H, h in C^(k-2).
  Necessary for this proof (level-5 data undefined below C^6 without elliptic regularity).
- Bootstrap: on an arc with Q != 0, (L2) + C3 + W11 (classical at k = 6, even 5) give P in C^1, P' = D(P), so P,
  K, g, Q are C^infinity there; then all 13 rows are classical. At Q == 0 on an arc, (L2) is linear: C^infinity.
- (C5): X75/X73 argue in the function field of the orbit closure (places, arclength lemma on the complex curve);
  constant_curvature's "subarc where u != 0", "x moves" read in C(S). No analyticity of real data found.
- (C6): "k moves" -> on a subarc with k' != 0 the orbit is infinite in one component of the conic. No analyticity.
- Global constancy: M153 (a) maximal subarc ideal, (b) ODE uniqueness at the zero P*. Gives t, a, c constant on Gamma.
- psi-free: beta_p(v,w) = <D_v(B x u)(p), w>, symmetric (alpha closed). Prop 5(b,c): beta_p = (h_F dF^2 - dG^2)/w_0
  after symmetry forces h_G(1,0) = 0.

## Done (09:30)
- `composition.tex` (10 pp; pdf is a build product, gitignored). Theorem 1 (k = 6), Cor 2 (C^6, one point),
  Cor 3 (C^2 via Weyl), Remark 4 (Killing, analytic only). Sec. 1 = C^6 interface of (C1)-(C7). Lemma 5 regularity.
  Props 6, 8 psi-free; Lemma 10 bootstrap; Prop 11 = M153 (a)+(b); Prop 12 endgame.
- `count/jet_count.py` + `.txt` (53 s; written by a fork of this lane): raw identities with q_j free need
  k = 4, 5, 6 for levels <= 3, 4, 5; c_n* Q-orders 2, 4, 6; rows before cancellation up to Q^(7) (H04, H40), so
  without the bootstrap k would be 8. Matches brief/jet_orders.txt after cancellation.
- `result.md` drafted.
- Dead ends: none. Not read line by line: X75's pole exclusions (alt*.md) -- place computations by description.

## Critical read (09:35, sub-agent, internally checked)
No substantive error. Fixed: Laplace typo (k >= 4); closedness of alpha is used only for symmetry of beta_p
(= Hess psi), not in G = alpha(Z); (C5)'s helical branch (M132 identity, algebraic) added; dim = trdeg and
Nullstellensatz, C^1 flow dependence, Poincare lemma added to the tools list; h_F = 0 implication now also needs the
h_F = 0 part of [c398917b] read for C^infinity data (not checked here); open subarcs in Step 1; bookkeeping bounds
phrased as bookkeeping; bootstrap needs k = 4 only; (C3)(ii) needs Q in C^6 for R_j(P) = 0; more rows hold on A_0.
