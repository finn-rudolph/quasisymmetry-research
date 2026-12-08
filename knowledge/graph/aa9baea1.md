+++
id = "aa9baea1"
title = "The second layer at q through radial depth 6 sees only g, k, h_FGG and w_GGG (M162 Prop. Q2)"
kind = "lemma"
group = "N = 0 structure"
tags = ["N", "vacuum", "near-axis"]
status = "proved"
updated = "2026-12-07 22:57 by the record's referee of round 18 (Claude Opus 5.5)"
statement = """
In the setting of [[1955b97f|The first layer at q sees only k, plus a translation (M162 Prop. Q1)]], at every position
(t, c, d and all 13 constants symbolic): the second h-layer of the centred residuals A~_i = A_i + B_i s_1/2 carries,
by radial depth, only k at depth 5; 1, g, g^2, h_FGG and w_GGG = m_GGG + 3 omega_G l_GG + omega_G^3 at depth 6 (Taylor
coefficients at (1, 0) of h and of w/w_0); the other constants only from depth 7 on. At g = 0 the layer is a finite
Laurent polynomial (depths 5-10)."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
A1. Prop. Q2 at all positions (q.md §6). Statement: chart a = 1 at q; t, c, d symbolic; all 13 constants symbolic.
... The second layer [h^2]A~_i carries the same constants by depth as the line table: depth 5: k; depth 6: 1, g, g^2,
h_FGG, w-hat_GGG; the other constants from depth 7 on. At g = 0 the layer is a finite Laurent polynomial (depths
5-10), so the g = 0 column is complete. With g the table is exact through depth 8. Grade: ACCEPTED (exact) (M162
REVIEW, addendum A1); 2.2' Prop. Q2, second layer ... Grade: ACCEPTED (exact) on the lines (3,5), (2,3), (7,2) (lane)
and (4,7) (mine, X89's engine) (verdict 2.2')"""
verdict_refs = ["swarm/M162/REVIEW.md#Addendum 2026-12-07: M162-a", "swarm/M162/REVIEW.md#Verdicts"]
note = """
The lane's symbolic computation (`q/allpos.py`, rerun), its line images on (3,5) and (2,3) matching the line engine
(`q/allpos_vs_line.txt`), and the referee's agreement at three random positions (an independent check, not a proof of
the identity in t, c, d). The g-truncation is rigorous by the additive depth rule. At g = 0 on (3,5): alpha_i = 3 c_i
except alpha_1 = (13/3) c_1, alpha_2 = (79/21) c_2, and beta_1 = beta_2 = 0 for the h_FGG, w_GGG coefficients at z^6 h;
on every mirror pair beta_i/c_i changes sign and alpha_i/c_i does not."""
files = ["swarm/M162/q.md (§6)", "swarm/M162/q/allpos.py", "swarm/M162/q/allpos_depth_H2_G0.txt",
         "swarm/M162/q/allpos_depth_H2_G2.txt", "swarm/M162/q/allpos_vs_line.txt", "swarm/M162/q/layer2_8_3_5.txt",
         "swarm/M162/review/allpos_check.txt", "swarm/M162/review/x89_layer_4_7.txt"]
depends_on = [
  "0d40f6e8|Radial depths of X89's rows: depth 0 profile-free, constants at fixed depths (M159, M162)",
  "1955b97f|The first layer at q sees only k, plus a translation (M162 Prop. Q1)",
]
+++
- This is what the minors at k = 0 see: [[f6a438fe|The k = 0 face of X89's minors at q: a rank-2 nuisance in h_FGG,
  w_GGG, removed by D_* (M162)]]. Open (M162 REVIEW, addendum): a hand reason why depth 6 of the second layer carries
  exactly h_FGG and w_GGG.
