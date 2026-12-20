STATUS 12:15 | now: result.md written; optional third-order look at (I)-(III) | since last: Theorem B, Prop 4, waveform-chart form, order-2 freedom (exact bookkeeping), rank-one normal form and axis tests | next: decide on order-3 attempt, finalize

# M301 notes

Start 11:06 EST, deadline 15:06 EST. Cores 0-1, 3 GB.

## Read
- rules, brief, BRIEF_NOTES, selections.md, `swarm/M275/REVIEW_addendum.md` (in at 11:27; ACCEPTS selections.md;
  its (C),(D) agree with brief obs. 3), M180 analytic.md Accumulation, M180 proof.md 0-3, 9, X140 flat.md (vacuum
  analogue: same reduction and same rank-one normal form, eq. (54), (56)).

## Results (all internally checked only)
1. **Canonical analytic label** (reduction.md §1). In (S), G = orbit integral of (B.grad F)^2 is analytic,
   B-invariant, has a strict isolated minimum 0 on the axis, satisfies dG(X_ij) = 0 identically (planar lemma), and
   its small levels are nested tori. Every selected T_i is a G-level. No label is used.
2. **Reduction of B** (reduction.md §2-4). Near the axis the field is weakly QS (W) for G: u with B x u = grad G,
   div u = 0, u(F) = 0, [u,B] = 0. At force-free, u(F) = B(C) for C = B.u. The selection on T_i says only
   ds = (const/C) dG on T_i (a condition on the label). (E) <=> C = C(G) <=> div(X/a) = 0 <=> Boozer QS on all
   G-levels. Conversely every (W) field of this kind admits a smooth label making any chosen sequence of G-levels
   Boozer QS; when (E) fails, every such label is flat (M180 jet argument). So d26e56f8 (constant p, all closed) is
   equivalent to a rigidity question for force-free closed-line (W) fields: must C be a flux function? The
   flatness hypothesis is not a restriction. This is the force-free analogue of X140 flat.md §1.
3. **A: rank one <=> curvature zero** (rank_one.md). Rank one forces the transported curvature c(t) to be
   antiperiodic (P = id: crossing waveforms; P = -id: automatic), hence a zero. Rank two excludes zeros (part 4).
4. **Rank-one normal form**: c pure sinusoid (2n equally spaced simple zeros per turn for P = id; n odd for P = -id),
   the waveform mode z = x + iV_1 with V_1(0,y) ~ c y^d, d odd >= 3 (needle levels, width R^d, so r_i = O(R_i^3)),
   phase winds once per level, K-class n meridians + one fibre. Axis tests (R1)-(R4); (R4) is the vacuum (56)
   unchanged, lam0 drops out; the linear return condition becomes oint (lam0 - 2 tau)/beta^2 = 0.
   No contradiction found.
- check_model.py / .txt: exact sympy checks of the algebra in 3, 4 (ALL OK). sha256 3428aba7...

## Dead ends
- Sign of C_G on levels (u^t = -ubar(phi)): kills even d (same as winding 0), not odd d (needs only definite
  low-order terms of C_G). Quick look, no obstruction.
- Force-free equations in T^2-coordinates (rank two): lam rho = h(G) + d_theta2 g_1G, no constraint on
  d_theta2 rho without flatness of the metric. That is where (W*) lives.
