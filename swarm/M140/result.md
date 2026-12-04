# M140 result: signed identities on the axis

Setting of the brief: vacuum, W != 0 and Q != 0 on the axis, M126's level-<=4 flow X on the fixed-w_0 frame
quotient, Phi = (w_0, Xi_4, M, L) the level-5 first integrals, constants free. Z_J = {Dk = 0, D Phi = ... = D^J Phi
= 0} on the real guarded elliptic chart (h_F < 0, Da Db != 0). File paths are relative to `swarm/M140/`.

## Most important

1. **The early test is answered: (SI_w) has nothing below order 4.** Z_3 has real non-Killing points with D^2 k of
   both signs: D^2 k = -17.2888890380142 and +1.38806082044333 (40-digit refinement, scaled residual 1e-27, regular
   points of a real curve: smallest singular value of the scaled 13 x 14 Jacobian 1e-4, 5e-5; |Da| = 1.9, 3.5;
   h_F = -0.631, -1.689). Evidence: numerical (to 1e-20), internally checked, one engine (inputs ACCEPTED). The
   symmetric stratum gives both signs at J = 1, 2, 3 as well. RESULTS_ZJ
2. **Signs are not the lever; dimension is.** A closed real non-Killing level-5 orbit gamma (Q, W != 0 on it) with
   one critical point of k where Da != 0 forces a positive-dimensional piece of Z_J for every J, at its own constants:
   its Zariski closure S has dim >= 2 (algebraic orbits are Killing [c398917b]), D^j Phi = 0 on S, and {Dk = 0} cap S
   is a nonempty hypersurface of S. Hence the uniform finite statement
   (D_J): dim_C (Z_J minus (Killing u {Da Db = 0})) <= 0 with all seven constants free
   implies (N) on this chart, for every J, at all constants at once: an exceptional constant point carrying a
   closure would show up as a curve in Z_J. Its Dk-free sibling (D'_J): dim Z'_J <= 1 for
   Z'_J = {D Phi = ... = D^J Phi = 0} implies (T) [a6f912ca] at all constants. Expected dimensions (constants free):
   Z_J: 13 - 4J generic, 8 - (1, 4, 5, 8, 9) on the symmetric stratum; Z'_J: 14 - 4J. So (D_4) and (D'_4) are the
   first expected orders (margins 0 on the symmetric stratum of Z_4, 3 elsewhere). Argument: internally checked;
   the counts are heuristic.
3. **The brief's count misses an excess component.** On Fix x {omega_G = l_FG = 0} (stellarator-symmetric points with
   symmetric constants) k, Xi_4, L, M_FFF, M_FGG are even and M_FFG, M_GGG odd, so Dk = 0 and half the conditions hold
   automatically: Z_J^sigma has dims 7, 4, 3, 0 (J = 1..4) against the generic 9, 5, 1, -3. Newton finds it readily.
   Z_4^sigma is finite and nonempty over R: RESULTS_SYM
4. **(SI) has no pointwise test; it is (T) in another form.** An identity D V = q (Dk)^2 + sum b_ij D^j G_i
   constrains nothing at a point (V is free locally), so no local computation can refute it; only a recurrent real
   non-Killing level-5 motion can (the brief writer's duality remark). Conversely, wherever no complex non-Killing
   level-5 orbit exists, q (Dk)^2 lies in the radical of the level-5 ideal and V = 0 works in the radical sense, which
   is all the closed-orbit argument uses. So (SI) at all constants is implied by (D'_J) for any J, and is not
   easier than (T). No identity shape was searched (the brief's warning applies: blind searches in 14 variables are
   the wall, M136/M138).

## Results with evidence levels

RESULTS_LIST

## What this says about the structure (graded)

STRUCTURE

## What failed, with exact scope

FAILED

## Unfinished runs; cluster

None pending. No cluster request: the decisive statements (D_4), (D'_4) are eliminations in 14 unknowns with
generators of base degree >= 14 (D Xi_4 alone, X73 Prop. 3); a Groebner basis is out of reach, and a random-
hyperplane test of dimension needs the constants free (sections at fixed constants cannot see exceptional
constants).

## Ideas not pursued, next steps

NEXT
