Last updated 2026-11-27 15:28 by X51

# D0. Core dictionary and the finite g edge

Write \( (a,b,c,d)=(e_{3,0},e_{3,1},e_{3,2},e_{3,3}) \) and \( (h,g,s)=(h_0,g_0,s_0) \). Both cores use the same jet via X45's finite-order passage from the raw nominal stage-11 equations to the Cartesian witness. On the symmetry line qexp uses \(m=u_z-i u_y\) in M40's frame (M64 result §1.2, fact 892a2711). X45's corrections to the slaved witness and shifts to the EC9 section start above degree three in the witness. Thus they preserve the coefficients \([x^2]m,[x^3]m,[xy]u_x\). The M64 exact low-order dictionary gives \([xy]u_x=2s_1+2\operatorname{Im}[x^2]m-2s\) (M64 review, Errors 6 and `ref_u2jet_sym.py`).

The degree-two and degree-three Cartesian witness coefficients are obtained by the constant symbol solves of X45. They give
$$
s_1=s+b-c,\quad \operatorname{Re}[x^2]m=-d-2hs,\quad
\operatorname{Im}[x^2]m=-b,\quad \operatorname{Im}[x^3]m=-e_{4,2}.
$$
The raw real cubic before imposing stage 5 is \(gs/3+4sa-hb+hc/3-e_{4,4}/3\). Let \(E_{5,001}\) be X45's \((5,(0,0,1))\) row, the coefficient of \(z\) in \(\Delta(\partial_z r_{\mathrm{dot}}+r_{\mathrm{br},z})\). Adding \(E_{5,001}/12\) to the raw real coefficient replaces \(a\) and gives
$$
\begin{aligned}
nr_3={}&-e_{4,4}/3+16d^2/3+(16h^2+8s^2+4gs+8hs-8hg-2)d/3\\
&+(4s/3+g/6+3h)c+(g/6-h)b\\
&+gs/6-4hgs^2/3-2hg^2s/3+4h^2s^2/3+4h^3s/3 .
\end{aligned}
$$
This identity holds at stage 5. `dictionary.py` derives the five coefficients and verifies the sole row correction over Q (`dictionary.txt`). The resulting map in the order \((b,c,d,e_{4,2},e_{4,4})\mapsto(ni_2,s_1,nr_2,ni_3,nr_3)\) is triangular with unit diagonal entries \((-1,-1,-1,-1,-1/3)\). It and its inverse are polynomial over \(\mathbf Z[1/6][h,g,s]\). The prior-art checker's two-prime fit cross-checks the formulas on the EC9 and M60 stage-9 fibres. The map applies to the five retained raw variables. The remaining M60 stage-11 coordinates come from pivots with \(h,g,s\) denominators.

## Partition at a place above 65521

Take a raw stage-11 characteristic-zero point with \(hgs\ne0\), use the X45 section over its field, and suppose \(v(g)>0\). When \(h,s\) are integral, boundedness of either core is equivalent to boundedness of the other by the map. With unit \(h,s\), EC9's exact triangular solve bounds every other low coordinate except \(e_{5,1}\) whenever its five core entries are integral (X45 R3). With \(h\) small, the pivots with \(h\) lose their units. The following cases are disjoint and exhaustive. Exclusions are conditional on the cited residue units.

| Lows and parameters | Status | M93 boundary |
|---|---|---|
| \(h,s\) units, lows integral, \(\kappa_6\) a unit | 00066630, using 98b7cf3a and 1adf35ab | Finite \(g_0\) edge |
| Same bounded case, \(\kappa_6\in\mathfrak m\), \(W_2\) a unit | 00066630(c), using 1adf35ab | Finite \(g_0\) edge |
| Same bounded case, \(\kappa_6,W_2\in\mathfrak m\) | 00f9e6e1(a), using d5eeb896 | Finite \(g_0\) edge |
| \(h,s\) units, core integral, \(e_{5,1}\) a pole, \(\kappa_6\) a unit | 00f9e6e1(b), using d5eeb896 | Finite \(g_0\) edge |
| A, same pole with \(\kappa_6\in\mathfrak m\) | D1, excluded at CLAIM grade at 65521 | Finite \(g_0\) edge |
| B, \(h,s\) units, core pole | Open | \(g_0\) edge at jet infinity (B4) |
| \(h\in\mathfrak m,s\) unit, lows integral, \(\kappa_6(24d-1)(32d-1)(4ds-3a)\) a unit | 00066630(d), using 1adf35ab | Finite \(g_0,h_0\) corner |
| C1, same bounded case with that product in \(\mathfrak m\) | D2 | Finite \(g_0,h_0\) corner |
| C2a, \(h\in\mathfrak m,s\) unit, bounded core and a low pole | Open | Finite \(g_0,h_0\) corner |
| C2b, \(h\in\mathfrak m,s\) unit, core pole | Open | \(g_0,h_0\) corner at jet infinity (B4) |
| D, \(s\in\mathfrak m,h\in O\) | Open | \(g_0,s_0\) corner, including intersections with \(h_0\) and jet infinity |
| E, \(v(h)<0\) or \(v(s)<0\) | Open | \(g_0\) edge at parameter infinity |

A was the only case of M93's finite \(g_0\)-edge test (unit \(h_0,s_0\), integral M60 core) outside the prior results. D1 excludes A at 65521 at CLAIM grade. The dictionary identifies the two boundedness conditions at each characteristic-zero point. An identification of integral model schemes would involve the other coordinates and their pivots.
