STATUS 03:07 | now: adapting the differential-field proof of 10 to 15 | since last: checked assignment, X190 row jets and both physical branches | next: drift identities, Puiseux chart and poles, then physical estimates

Worktree X205 starts at 63eb7a8. Only lean-pressure and swarm/X205 are in scope.
The state equation for m has an extra 1. Subtracting DS in the second law keeps
the same undifferentiated elimination row. The next row needs the additional
R_m term. Reuse the drift-independent lemmas of MomentField and TaylorField.
X190 already gives the corrected jet identities. The constant curvature branch
is in RankSliceEnergy. For varying curvature the analytic input must cover flat H.
