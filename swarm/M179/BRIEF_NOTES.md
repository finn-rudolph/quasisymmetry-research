# M179 brief notes

**Closest earlier work.** [X87](../X87/other_poles.md#L5) derived the fast chart and generated the [degree-seven table](../X87/fast_pole.txt). [Review 2, verdicts 5 and 7](../X87/REVIEW_2.md#L135) checked the signed row comparison and reproduced the hash. The indicial calculation is in outline. The quadratic and coefficients remain CLAIM. [S6's quartic](../../rounds/R22/strategy/strategy.tex#L224) gives a control under separate review by Q5.

**New.** A second derivation from the equations through the jet substitutions, including the residual equations for later elimination. No general check found in [e8042d77](../../knowledge/graph/e8042d77.md), the lane results or R22 review.

**First test.** `SW_MEM_GB=2 swarm/sw run M179 swarm/M179/brief/pilot.py` ([output](brief/pilot.txt)). At $\nu=1,I_2=2,\mathrm{pp}=4$ on S6's quartic with new level-5 constants zero, M23 gives zero lower rows and $[P_q k^4] C_{43}=-2/5$. Since $P_q/k\to J/2$, the normalized coefficient at seven is $-J/5$. This is exactly the sole nonzero entry of the specialized X87 residual table through seven, for either sign. This one point has $X_0=L_1=0$ and misses the mixed terms of the quadratic.

**Likely failure point.** A signed combination uses $Q_2$ and its derivatives. Substituting a resonance constraint too early can hide a disagreement in the raw coefficients. Row weights differ, so a shared Laurent cutoff can miss the first obstruction. A fully symbolic unspecialized M23 recurrence may exceed 2 GB.

**Recommendation.** Launch as proposed. This tests the input to a pressure rigidity argument on algebraic orbits. The pilot shows the window reaches an obstruction on a complex orbit with nonzero pressure. Keep the indicial check with the quadratic because it justifies the chart and free jets. Leave the general exclusion to the subsequent elimination.
