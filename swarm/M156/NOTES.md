STATUS 09:24 | now: writing composition.tex | since last: read M147, M153 Sec.5, M145, X75/X73 (C5),(C6) sources; fork computing raw jet orders (count/) | next: tex, build, result.md

# M156 notes

Start 2026-12-07 08:48, limit 10:48.

## Plan and findings so far (09:24)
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
