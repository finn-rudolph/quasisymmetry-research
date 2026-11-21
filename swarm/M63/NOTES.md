Last updated 2026-11-21 10:25 by M63 (Claude Fable 5.2)

# M63 notes (lane memory)

**Status (10:25):** the degeneracy of A is explained (triangular structure for the z-exponent of the rows, harmonic
leading terms; sec. "Done"). Measured at (1,6,0) mod 65521 and (3,5,7) mod 32003 only; next: all orbits, more slices,
special loci, exact formulas, then functionals / CORE10 / decision.

## Plan (order of work)

1. Level-9 block A_9 by hand (done below, sec. H1) and check it exactly (symbolic h, g, s).
2. The z-type rows as "re-centring vector in the linearised odd system" (hand proof, sec. H2); the split of the z-type
   rows by z-exponent (sec. H3) and what it predicts for the free block; check in M40's engine.
3. The kernel of A and the left kernel in canonical kernel coordinates (stream / g / k types); where the ranks change.
4. The five functionals; match with CORE10; then the decision question.

## Hand derivations so far (to be checked by machine; evidence level: hand proof, unchecked)

Notation: axis-type normal form B0 = u0 = e_z, H = Hess chi(0) = [[-P, h, 1], [h, P, 0], [1, 0, 0]] (T = -h),
U = grad u(0) = [[u11, u12, 1], [u21, -u11, 0], [-1, 0, 0]], zeta = x + i y, Delta_2 = d_xx + d_yy.

**H0. Symbol kernel at an axis-type point** (u0 parallel to B0; M18's Lemma 2 (i) is for a != 0 and degenerates here).
K_n = { chi = f(x,y) + z k(x,y), u = (z k_x + w_x, z k_y + w_y, -k) }, f in H_n(x,y), k in H_(n-1)(x,y) (2D harmonic),
(w_x, w_y) = (psi_y, -psi_x), psi in P_n(x,y). Canonical basis used here: stream s(psi) = (0, rot psi);
g(f) = (chi = f, u = 0); kk(k) = (z k, (z k_x, z k_y, -k)). dim = (n+1) + 2 + 2 = n + 5.
Half-turn parity (even = invariant): psi even in y, f odd in y (Im zeta^n), k even in y (Re zeta^(n-1)):
floor(n/2) + 3 even coordinates, as in M32.

**H1. First-generation transfer T_(n+1) on K_n** (M18 Remark 2: T = Delta[2 d_z(grad chi . Hx) + 2 (Ux).grad chi_z
+ 2 u_x]):
   T(s(psi)) = 2 d_y Delta_2 psi,   T(g(f)) = 0,   T(kk(k)) = 8 (u11 - P) k_xx + 8 (h + s) k_xy   (s = (u12+u21)/2).
All three are z-free, for every axis-type 2-jet. So the level-(L-1) kernel reaches only the z-free rows of stage L,
and the stream part alone is onto P_(L-4)(x,y) (parity: onto the y-odd part). Hence A_9: zero on the 9 z-type rows,
rank 3 on (5,1,0), (3,3,0), (1,5,0), for ALL (h, g, s): the rank of A_9 never changes. ker A_9 (4-dim): g(Im zeta^9),
s(Re zeta^9), s(psi_b) with Delta_2 psi_b = x^7, and kk(Re zeta^8) + s(psi_d), Delta_2 psi_d = -4 (h + s) k_x.
The same count at every level: ker T_(n+1) on K_n^even is 4-dimensional (n >= 3).

**H2. Translation identity.** Psi(y) := Delta(u.grad|grad chi|^2) for a polynomial pair y = (chi, u), Psi_k its degree-k
part. Translation covariance gives, identically in y:  d_z Psi_(k+1)(y) = D Psi_k(y)[d_z y]; with the Frenet correction
rho (infinitesimal rotation, rho.Psi_k(y) = D Psi_k(y)[rho y]) and D_z := d_z + rho:
   d_z Psi_6(y) = D Psi_5(y)[D_z y]   on Z_9 (where Psi_5(y) = 0).
D_z y is the re-centring vector xi(y) of M32 Lemma 5 / M37 Prop. T (odd, tangent to Z_8; second-jet part v(y)).
So the 9 z-type even stage-10 conditions are exactly the 9 stage-9 rows of M40's linearised odd system applied to
xi(y); the rows of stages <= 8 vanish on xi(y) automatically. Together with H1 (the 3 z-free rows are always
solvable by the level-9 stream coordinates):
   y in Z_9 invariant extends to an invariant stage-10 jet  <=>  M(y) xi(y) = 0  <=>  xi(y) in T_y^odd N_9.
The e9-dependence of xi is d_z(level-9 kernel) = g-type element of level 8, which T_9 kills (H1): this is why A_9 = 0
on the z-type rows.

**H3. z-exponent filtration (prediction, to be tested).** For a free direction delta_n in K_n that does not depend on z
(g-type and stream type), with induced level-(n+1) change delta_(n+1):
   d_z (D Psi_(n-2)[delta]) = D^2 Psi_(n-3)[delta_n, v] + T_(n+1)(eps_n),  eps_n = d_z delta_(n+1) + rho delta_n in K_n^odd,
and the first term vanishes (T on stream and g types does not depend on the 2-jet). By H1, T_(n+1)(eps_n) is z-free.
So the three z-independent free directions of level 8 reach only the rows of z-exponent exactly 1:
(5,0,1), (3,2,1), (1,4,1). The rows with z-exponent >= 2 (six rows) are reached only by the k-type free direction of
level 8 and by the free direction of level 7. This already bounds the rank on those six rows by 2, so coker >= 4 there.

## Done (result, evidence, file)

Tools: `m63lib.py` (canonical kernel bases s(psi), g(f), kk(k) in M40's engine; `Slice.system` = A_free, A_9, b and the
free directions in all coordinates), `e1_explore.py` (logs `runs/e1_3_5_7_p32003.txt`; the (1,6,0) run was printed only).

1. **H1 confirmed** (CLAIM, engine, two slices; hand proof above): A_9 in canonical coordinates = the hand formula.
2. **The five free directions of the stage-9 fibre, in canonical coordinates** (same at every orbit looked at):
   level 8: g(Im zeta^8), s(x^8) [non-harmonic stream, Delta_2 psi = 56 x^6], s(Re zeta^8) [harmonic stream],
   kk(Re zeta^7) + stream compensation; level 7: X0 = (2h+s) g(Im zeta^7) - s s(Re zeta^7) + level-8 stream compensation
   (at (3,5,7): ratio -13/7 checked; at s = 0 it is g(Im zeta^7)).
3. **The free block on the z-type rows is triangular for the z-exponent c of the row** (rows of z^c = polynomials in
   (x,y) of degree 6-c). Leading terms (constants = parameters only; fitted on two slices, g-term derived by hand):
   - g(f), f = Im zeta^8:     z^1 only:  8 s d_x^2 d_y f  (= 2688 s Re zeta^5).  Hand proof in H4 below.
   - s(psi), psi harmonic:    z^1 only:  8 (2h+s) d_x^3 psi (= 2688 (2h+s) Re zeta^5)   [fit: 16 at (1,6,0), 104 at (3,5,7)]
   - s(x^8):                  z^1 only:  c x^5, c = -2016 at (1,6,0), -1680 at (3,5,7)  [guess -336 g]
   - kk(k), k = Re zeta^7:    z^2: -8 h d_x^2 d_y k (= 1680 h Im zeta^4); z^1: point-dependent
   - X0 (level 7):            z^3: c0 Re zeta^3 (c0 = 0 at s = 0); z^2, z^1: point-dependent
   - no free direction reaches z^4, z^5.
   So: rows z^1 (x^5, x^3y^2, xy^4): the two HARMONIC directions g and s(Re zeta^8) both land on the one harmonic
   polynomial Re zeta^5 -> one combination is invisible:  f*_8 = (2h+s) g(Im zeta^8) - s s(Re zeta^8)
   = (chi = (2h+s) f, u = s grad f), f = Im zeta^8.  This is why the free block has rank 4, not 5, on the z-type rows,
   and f*_8 (+ level-9 stream compensation) is the fifth kernel vector of A. Its level-7 analogue is the free
   level-7 coordinate X0 (item 2). Rank count: z^1: 2 (Re zeta^5, x^5), z^2: 1 (Im zeta^4), z^3: 1 (Re zeta^3) = 4.
4. **Left kernel** (5-dim), at (3,5,7): [x z^5], [x y z^4], 3[x^3 z^3] + [x y^2 z^3] (= Delta_2 of the z^3 part),
   [x^3 y z^2] + [x y^3 z^2] - 204 [x^3 z^3] (constant), and one functional on the z^1 rows with ONE point-dependent
   coefficient. At s = 0 all five are constant: the four rows of z-exponent >= 3 and [x^3yz^2] + [xy^3z^2].
   Reading: one essential z-free condition per stage m = 5..9, differentiated 10 - m times along the axis.

**H4 (hand proof of the g-term).** delta_n = g(f). Level-(n+1) response X = -(z^2/2) f_x + z m + X0 (Delta_2 m = 0,
Delta_2 X0 = f_x), w = grad X - z R0 - (z^2/2) R1 - c(x,y), R0 = (u11 f_x + u12 f_y - (u11 x + u12 y) f_xx - (u21 x - u11 y) f_xy,
u21 f_x - u11 f_y - (u11 x + u12 y) f_xy - (u21 x - u11 y) f_yy, -f_x), div_2 R0 = 0. Then
eps_n = d_z delta_(n+1) + rho delta_n = g(m + tau d_theta f) + stream with u = (m_x - R0x, m_y - R0y, 0), k-part 0, and
T_(n+1)(eps_n) = -2 Delta_2 R0x = 8 u11 f_xxx + 8 s f_xxy. At invariant jets: 8 s f_xxy. The engine gives exactly
-(1/8) 2688 s = -2352 at (3,5,7) for e8_0 = -(1/8) g.

## Dead ends

(none yet)

## Next steps

- e2: the free-block columns as POLYNOMIALS in the low jet (differentiate the stage-10 polynomials along the canonical
  directions; no orbit needed): which rows vanish identically, which are constants, dependence on (h,g,s) by slices.
- all orbits / more slices / special loci (s = 0, 2h+s = 0, h = 0, E_q points, (1,3,39) mod 53): where leading
  coefficients vanish = where the ranks change.
- independent exact check of the leading terms (sympy from Delta(u.grad F), no M16/M40 code).
- functionals on V9; match with CORE10 through t = nr2 + c ni2; decision question (norms on a line).
- optional: M_9 xi = z-type rows in the engine (H2 check).
