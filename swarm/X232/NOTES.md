STATUS 12:50 | now: complete | since last: witness axiom audit and pressure check passed | next: ready for review

The checkout is worktree X232 based on the swarm launch 402efd7. Deadline 16:26 EST. Keep the vacuum package and frozen sources untouched. Rebuild with `SW_MEM_GB=5 swarm/sw lean-pressure X232 lake build QS.Proofs.BinormalMixedRigidity_witness`. Use the same wrapper for `lake lean scratch/X232.lean` (axioms) and `check.sh`.

All helper names start with `BinormalMixedRigidityWitness` in `lean-pressure/QS/Proofs/`.

* Field, Expansion and Positive put the exact integral formula into M214’s Axi, verify the Grad–Shafranov equation and show positivity of the derivative along parabolic rays. With u = R²−1 and w = u+2z², the derivative 2u g_t + z g_z is Lw² + Mwz⁴ + Nz⁶ with smooth L,M,N and L(0)=1/2, N(0)=8. The square completion needs 4LN > M²z² locally.
* Rays, Scale and Inverse construct the solid. For |y| ≤ 1 solve g(1+s²y₁,sy₂) + s⁴(1−|y|²) = t. Use t=b inside the unit disk. The explicit inverse uses the positive root of X²−z²X−(u²+t−g)=0 for X=s².
* Level, Weights and Leaf apply the same equation at |y|=1 and 0<t<b. The meridian determinant becomes s²(1+cos² α). The Boozer reparametrization is adapted from M228’s CoreControlLeaf. Geometry uses M214’s level and sublevel lemmas on the cutoff solid.
* Jets needs u_xy=0 as well as X231’s u_yy=0. Both follow from the strength equation. Midplane centering fixes z_x=0. The unit chart and all nine rows come from X231's unit_control. The witness selects the required seven rows.

The witness build passed on the Lean sources at faa8853. No named open steps. The new Lean commits are b1c0010, de583ef, b41042c and faa8853. No inbox file as of the status update. The first scratch pass waited over 35 minutes in the shared build queue during a workstation interruption. It completed once the slot opened. The final witness build then took about three minutes including queue time.

The final package check on 6b2ba6d passed and reported the frozen witness proved. The separate axiom queries all gave only the three standard axioms. See result.md and check.txt for the construction and evidence.
