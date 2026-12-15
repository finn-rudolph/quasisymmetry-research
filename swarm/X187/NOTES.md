STATUS 19:57 | now: setting up the local frame for 32 | since last: read sources and reviews | next: derive transverse derivatives and Jacobi in Lean

Work in lean-pressure only, with swarm/sw lean-pressure X187. Deadline 00:55 EST.
Start with M252/REVIEW.md, taking K = ∇f and V = T × K. Use [T,V] = 0 from
ResonantBandCommute. Compute ∇_V K and ∇_K K by commuting derivatives of
T. For energy, take the V component of Jacobi with K (S6 uses K/w),
then substitute Vτ from commuting V and T on K. For the moment, aim for
VE + λE' = S' before using E' = 0. No GAP seen.
