STATUS 22:36 | now: done | since last: 22 proved from 19, 20 and 21, pressure check PASS | next: upstream proofs and review

No INBOX.md at first check. Work in lean-pressure only. Use X178's 19 cubic increment, 20 on every moving subinterval and 21 at centers with k' nonzero. X151 (P2) is outside 21. The following alternative appears to avoid extracting (P2) from raw rows.

Write K=k², x=-nσ, p=L+x, Y=τ-I₂+n/K. Put H=K(x²+n²)+n²/K and G=p²+Y². By 21, G is regular everywhere. H is regular over finite k, by cancellation at k=0 from x=Jn/K+O(1). Riccati gives H'=2p(H-2n²/K)+4nxY. If H has a pole, k must have one too. Then H'/H tends to 2p, either 0 or -2L. But the ratio of logarithmic derivatives of two poles tends to a strictly positive rational and L has a nonzero limit. Use MomentField.exists_power_rule_data and exists_uniformizer on the ambient Laurent field to invoke 21 on a discrete valuation of the germ field.

Thus H'=0, so p(H/2-n²/K)+nxY=0 and (H/2-n²/K)²+n²x²=H²/4-n⁴. The latter is nonzero by reality and x nonzero at a pole. G constant implies p/x constant. A pole of k selects p/x=0 or 1/2 according to E=b02-b20. Then Y and the signed first-order system follow. On every moving subinterval this gives a smaller one with K'''+4ω²K'=0 and the required tilt and torsion. The third-order equation holds also on constant intervals, so everywhere by continuity. A harmonic oscillator then supplies a single amplitude and phase, excludes open flat intervals, and yields the remaining identities everywhere by density. This should avoid X85 and the polar system for gluing.

Commit 6a65cf7 builds through QS.Lib.ParticularConicInvariants. No local sorries. The branch p²+Y² = 0 uses real Taylor coefficients, so no need to assume positive norm. The index mount is read-only to swarm/sw sync in the sandbox. Its first commit attempt failed. Use the approved git add and git commit commands on named files before sync, then verify git status. No inbox at this check.

Final Lean commit 876ef1f. The signed pointwise relations, gluing and final theorem are complete. See result.md for the proof changes and the exact remaining dependencies. No local gaps. No inbox at this check.
