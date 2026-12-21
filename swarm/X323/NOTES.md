STATUS 17:37 | now: finished | since last: B4.4c, B4.4 and witnesses checked, no GAP or sorry | next: ORCH combined check

X323 on branch X323, cutoff 22:15 EST, cores 14-15 shared, memory 4 GB.
Work in lean-pressure. Only targeted cached Lake builds via swarm/sw
lean-pressure X323. Read INBOX at every update. No inbox at 17:37.

No GAP. Merged cd0aabd in 7f88e89 as assigned. Changes after that merge
only affect IsodynamicFixedModesCore.lean and new IsoFixed*.lean modules.
Nothing changed in 34. X322's notes read. This argument uses the extremum
and ultrafilter ideas from 34 together with M326's pressure and strength
identities. It does not need the flat-frontier integration or J2.

In the normalized six-mode state y,d,u,Pd,h,P²d, a transverse barrier
kills the four components y,d,Pd,P²d. Squared moduli of u/b² and h are
stationary on limiting slices. Maximize b⟨x−o,T⟩ to select a point where
β is nonzero. Let G=Λ−Λ₀+2P₁(ψ−c), P₁=Xp on the join. Maximize the
appropriate sign of G on the moving meridional slice at the same limiting
modulus. G/(ψ−c) tends to XG, which vanishes exactly with β. Thus at this
second selection the limiting β is still nonzero and H is exactly zero.
The limiting (B6) at that point gives u=0. Then γ Xu tends to zero
everywhere. At extrema of Im((A Xu/b²)ₙ conj(hₙ)) the limiting T
derivative gives n B δ A |hₙ|²/b²=0. The product of the Ph error with
A Xu/b² costs the square of the target scale, affordable at every
positive loss. See IsodynamicFixedModesCore.lean for a file map.

Completed the targeted cached build at Lean revision 6976aaf. The audit
of 17 declarations, including the core, Proposition B, B4.4c and B4.4,
reported only the three standard axioms. See result.md and axioms.txt.
The frozen files are unchanged. No pending runs or named obligations.
