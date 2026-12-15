STATUS 10:42 | now: checking curvature exponents | since last: reviewed X213, X153 and X165 | next: prove compact polar pivot estimates

I am working in lean-pressure on the dedicated X237 worktree branch, from 995330f.
The sole target is Horizon.h1_velocities, the finite test in IndependentClockDimensionFiniteRing.
The proposed proof reuses the two Shell.Verified checks for L and B. I will compare the scaled
velocities with the principal expressions modulo the normal ideal in K, taking care that only
inverse curvature is supplied in the subring. The angular and radial comparisons will feed
both the coordinate tests and the calculation for the seven generators. Keep w without a profile factor.
No other proofs of companion 27 are assigned here.
