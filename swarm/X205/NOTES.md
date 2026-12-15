STATUS 03:23 | now: formalizing the direct physical slice estimate | since last: drift_arc_S_const and travelling_wave pass build and axiom audit, 3dead26 | next: energy and chart lemmas

Worktree X205 starts at 63eb7a8. Only lean-pressure and swarm/X205 are in scope.
The state equation for m has an extra 1. Subtracting DS in the second law keeps
the same undifferentiated elimination row. The next row needs the additional
R_m term. Reuse the drift-independent lemmas of MomentField and TaylorField.
X190 already gives the corrected jet identities. The constant curvature branch
is in RankSliceEnergy. For varying curvature the analytic input must cover flat H.

See calculation.md for my direct proof plan. It avoids construction of the
screw motion and tests the equation with the residuals of the travelling
wave. Still to formalize. No GAP found in the source. The extra 1 in Dm
simplified the simultaneous pole case considerably. Mixed intervals are
only used after shrinking to where both x and y are nonzero. At each
center the equations hold on a neighborhood. The y identically zero
alternative is treated separately as in RankSliceForcing.
