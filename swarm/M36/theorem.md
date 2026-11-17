# M36: statements and proofs

Evidence levels are stated with each item. Setting and notation: `swarm/M32/theorem.md`, Sec. 3 (vacuum witness
system E of the guide, eq. (2.9): Laplace chi = 0, div u = 0, [u, grad chi] = 0, u . grad chi = 1; stage-L jets as in
guide Definition 4.1). Normal form at an axis-type point (u(0) x B(0) = 0, kappa = 1):

    B(0) = u(0) = e_z,   Hess chi(0) = [[-P,-T,1],[-T,P,0],[1,0,0]],   grad u(0) = [[u11,u12,1],[u21,-u11,0],[-1,0,0]],

second jet (P, T, u11, u12, u21); strain at the point s1 = u11, s2 = (u12 + u21)/2; W(0) = det(grad F, grad G, B)(0)
= -4 (T + u12); "symmetric type" means P = u11 = 0. Statements about jets are not statements about fields.

(AXG'_L) (M32): every real stage-L jet at an axis-type point with W(0) != 0 has S(0) = 0, or P = u11 = 0.
(AXG_L): every such jet has S(0) = 0.

Coefficient space. A pair (chi, u) of polynomials (deg chi <= L, chi(0) = 0, deg u <= L-1) is a vector X of
coefficients; the level of a coefficient of chi at a monomial of degree d is d, of u it is d + 1. The stage-L
equations (coefficients of Laplace chi, div u, [u, grad chi] in degrees <= L-2 and of u . grad chi - 1 in degrees
<= L-1) are R(X) = c0 + A X + B(X, X) with INTEGER structure constants (`jetsys.py`; `v1_jetsys_check.py` compares every
row with a direct sympy computation). An equation of level n contains, besides terms linear in level n, only products of
a coefficient of level j with one of level k where j + k = n + 1 (j, k >= 1).

## 1. Linearity in the high levels (proved)

**Lemma 1.** Let m >= 1 and L <= 2m - 2. In the stage-L equations no product of two coefficients of levels >= m occurs.
Hence, for a fixed (m-1)-jet J (all coefficients of levels < m), the set of stage-L jets with that (m-1)-jet is the
solution set of a LINEAR system M_J x = -b_J in the coefficients x of levels m..L: an affine space or empty. For
m = 7: a 6-jet extends to a stage-L jet, L <= 12, iff a linear system is consistent.

Proof. A product of levels j, k >= m sits in an equation of level j + k - 1 >= 2m - 1 > L.  QED

Use. (i) The stage-9 variety in normal form is a bundle of affine spaces (dimension 23 at the points found below:
14 kernel coordinates of level 9, 7 of level 8, 2 of level 7) over its image in the space of 6-jets. (ii) The
"extension defect" rho_L(J) := min_x |M_J x + b_J| / |b_J| (rows weighted by dilation weights) vanishes iff the 6-jet
J extends to stage L; it is computed by one linear least-squares problem (`e5_defect.py`).

## 2. A count (heuristic; it is what led to Theorem 4)

After M32's constant-pivot elimination the stage-9 jets over a fixed second jet are 11 equations in 9 unknowns, so the
stage-9 variety Y in the 14-dimensional total space (5 parameters + 9 unknowns) has every component of dimension
>= 3. The half-turn sigma about e_x makes (T, u12, u21) and some of the unknowns even, (P, u11) and the other unknowns
odd, and every equation even or odd. M32 (`gx10_lin.py`, theorem.md Sec. 4) found: the even equations at odd = 0 are
5 equations in 5 even unknowns (the invariant jets: with (T, u12, u21) the 3-fold Y_inv), and the odd equations are
as many as the odd variables INCLUDING (P, u11): their linearisation at an invariant jet is a square matrix M(e)
(6 x 6 or 7 x 7, depending on which pivots are constant on the slice). So for given even variables the odd equations
are a square system M(e) v + (cubic and higher in v) = 0 in the odd variables v; for generic e it has finitely many
NON-zero solutions v(e) besides v = 0, and the even equations then cut out another 3-fold in the 8 even variables.
Hence "14 - 11 = 3 = dim Y_inv" does not suggest that Y_inv is the only component: a second 3-fold with
(P, u11) != 0 is the generic expectation. Over a fixed generic second jet it has no point (its image has codimension
2), so slices with fixed parameters and F_p-point statistics over random second jets (M32, 26 fibres) cannot see it.

## 3. From a zero of a square system to a stage-9 jet (proved, given guide Prop. 4.2)

Guide Proposition 4.2 (M16; M18 Lemma 1; X12; status "proved" in the guide): a stage-(n-1) jet extends to a stage-n jet
iff [Phi]_(n-4) = 0, where Phi = Laplace(u . grad |grad chi|^2) is computed from the jet (n >= 4; for n <= 3 always).

**Proposition 3.** For n = 2..9 let A_n be the matrix of the level-n equations in the level-n coefficients (integer
entries; it depends on B(0) = u(0) = e_z only) and R_n a set of rows of A_n that contains all rows of Laplace chi_n = 0
and satisfies rank A_n[R_n] = rank A_n. Let X be a real (or complex) coefficient vector of degree (9, 8) in normal form
such that (a) the equations of the rows R_n hold for n = 2..9, and (b) the coefficients of degree <= 5 of
Phi = Laplace(u . grad |grad chi|^2), computed from X, vanish. Then X is a stage-9 jet.

Proof. Induction on n: the coefficients of levels <= n satisfy all equations of levels <= n. n = 2: rank A_2 = 8 = the
number of level-2 equations, so R_2 is everything. Step n-1 -> n (3 <= n <= 9): by (a), Laplace chi_n = 0. The part of
degree n-2 of u . grad F, F = |grad chi|^2, is a sum of products of three coefficients whose levels add up to n + 2, so
it involves levels <= n, and level n only through 2 (u(0) . grad)(B(0) . grad) chi_n, which is harmonic. Hence
[Phi]_(n-4), computed from X, equals [Phi]_(n-4) computed from the truncation of X to levels <= n-1, which is a
stage-(n-1) jet by induction. By (b) and Prop. 4.2 the level-n system A_n x_n + b_n = 0 (b_n a function of the lower
levels) is consistent. Every row of A_n is a combination of the rows in R_n, and for a consistent system the same
combination holds between the right-hand sides; so the level-n part of X, which solves the rows R_n, solves all rows.  QED

Check of the input in this lane's engine (`v3_prop42_check.py`, float64, not a proof): on random real stage-(n-1) jets
in axis-type normal form, n = 5..9, the (n-2)^2 consistency conditions of the level-n system are a fixed linear
function c = L phi of the binom(n-2,2) coefficients phi = [Phi]_(n-4), with L of full column rank (fit on half of the
samples, relative error <= 1e-13 on the other half; the sampled conditions span a space of dimension exactly
binom(n-2,2)). So phi = 0 iff the level-n system is consistent, as Prop. 4.2 says.

Count: sum over n of rank A_n = 624 (exact ranks, python-flint), plus 56 conditions (b): 680 equations in the 706 free
coefficients; the solution set found below has dimension 26, so the system is square after freezing 26 coefficients.

## 4. A real stage-9 jet with strain over a second jet that is not of symmetric type

**Theorem 4 (computer-assisted: interval arithmetic; uses Prop. 3, hence guide Prop. 4.2).** There is a real stage-9
jet in normal form at an axis-type point with

    P = 0.47591516807751413616...,  T = -0.050012875596333302545...,  u11 = -0.38238530036996645490...,
    u12 = 0.16416953207585609847...,  u21 = 0.0103186632061267537...,
    W(0) = -0.45662662591809118371... != 0,   s1 = u11 != 0,   s2 = 0.087244097640991426114...

So **(AXG'_9) is false** (and (AXG_9), which M32 had already discarded): a real stage-9 jet with non-zero strain at an
axis-type point with W != 0 need not have a second jet of stellarator-symmetric type.

Proof. `cert9.py` with `runs/real_jet9_a.json` (the jet to 62 digits). The script builds the square system G of
Prop. 3 (row bases R_n containing the Laplace rows, ranks checked exactly over Z; 26 coefficients frozen at the stored
decimal values, chosen by a pivoted QR), evaluates G at the stored point z0 and DG on the box Z = z0 + [-r, r]^680
(r = 1e-40 in dilation-scaled coordinates) in ball arithmetic (python-flint arb, 400 bits), and checks the Krawczyk
condition K(Z) = z0 - Y G(z0) + (I - Y DG(Z))(Z - z0) contained in the interior of Z, with Y a floating-point
approximate inverse: |G(z0)| <= 3.6e-60, ||I - Y DG(Z)||_inf <= 8.8e-7, |K(Z) - z0| <= 8.8e-47 < 1e-40
(`runs/cert9_a.txt`). By Krawczyk's theorem G has a (unique) zero in Z; by Prop. 3 it is a stage-9 jet. The enclosures
of P, u11 and of W(0) = 2 d_y G(0) = -8 T + 8 chi_{yzz-coefficient} over the box exclude 0. (Formula for W(0): in normal
form grad F(0) = 2 e_x, B(0) = e_z, so W(0) = 2 d_y G(0), and d_y G(0) = -4 T + 2 chi_yzz(0).)  QED

Independent numerical evidence, not used in the proof: at the stored point ALL 765 stage-9 equations vanish to 1e-59
(`v2_verify_jet.py`: dictionary polynomials in mpmath straight from guide Def. 4.1, no shared code; it also evaluates
W(0) = det(grad F, grad G, B) directly: -0.456626625918 = -4 (T + u12)), and Newton in 70 digits converges on all
equations (`refine.py`, final residual 9e-67).

**Theorem 4' (the same over a second jet of elliptic type; computer-assisted as Theorem 4).** There is a real stage-9
jet in normal form at an axis-type point with

    P = 0.12123322558329376317...,  T = -0.65644655399129117857...,  u11 = -0.28296908886664341956...,
    u12 = 2.0326827984437176170...,  u21 = -0.11272980928...,   W(0) = -5.5049449778097057538...,
    s2 = 0.95997649458164422427...,   Hess_perp psi(0) = [[-T - u21, P + u11], [P + u11, T + u12]] positive definite,
    det Hess_perp psi(0) = 1.0324099000386373129... > 0.

So (AXG'_9) fails also when restricted to second jets with det Hess_perp psi > 0 (the type of an elliptic axis):
adding ellipticity to the hypothesis does not rescue stage 9.

Proof. As for Theorem 4, with `runs/real_jet9_ell.json`: `cert9.py` gives |G(z0)| <= 1.5e-61,
||I - Y DG(Z)||_inf <= 1.7e-8, |K(Z) - z0| <= 1.7e-48 < 1e-40 (`runs/cert9_ell.txt`); the enclosures of P, u11, W(0) and
of det Hess_perp psi = -(T + u12)(T + u21) - (P + u11)^2 (M32, Lemma 2 (d), with tau = -u12, s1 = u11,
s2 = (u12 + u21)/2) exclude 0. `v2_verify_jet.py` on the stored point: all equations <= 2.2e-58, and Hess_perp psi(0)
computed directly from grad psi = B x u equals [[0.7692, -0.1617], [-0.1617, 1.3762]].  QED

(The jet of Theorem 4 has det Hess_perp psi = -0.0042: hyperbolic type. Of 224 sampled real points of Y', 37 are of
elliptic type; M37 made the same observation on these samples. The elliptic jet was obtained from a sample of
`runs/samp_A.npz` by `e7_elliptic.py`.)

What the theorems do not say: nothing about stage 10, nothing about fields.

## 5. The component Y' through that jet (CLAIMS, numerical)

All by `jetlib.py` (stage-by-stage Gauss-Newton from random real starts; tangent space by SVD of the dilation-scaled
Jacobian), `ana9.py`, `e2_sample.py`, `e4_interp.py`, `mono.py`, `e5_defect.py`; data in `runs/`.

C1 (local structure; float64, singular-value gaps 1e5..1e8). At each of 16 real stage-9 jets with (P, u11) != 0,
S != 0, W0 != 0 found from independent random starts the solution set in normal form is smooth of dimension
26 = 3 + 23 (23 = the affine directions of Lemma 1), and the differential of the projection to the second jet has
rank 3: locally a 3-fold Y' over a 3-dimensional image V' in the parameter 5-space, V' not inside {P = u11 = 0}.
Over its own second jet each jet is isolated (nullity 23 with all five parameters fixed).

C2 (V' is not of low degree). On 221 real sample points from 8 independent starts there is no polynomial relation of
degree <= 5 among (P, T, u11, u12, u21), in any parity class of the two normal-form symmetries.

C3 (many sheets). Over the triple (T, u12, u21) of the jet of Theorem 4, complex path tracking along 60 closed loops
(|T + u12| constant, so W0 stays away from 0) produced 10 further stage-9 jets over the same triple (all 765
equations < 1e-9), with pairwise different complex (P, u11) (distances > 0.11); no loop returned to a known point;
39 loops failed and 11 end points had left the variety (they were discarded). So the degree of Y' over the
(T, u12, u21)-space is large and V' is multi-sheeted over it. (The tracker is not path-faithful; the end points kept
are verified solutions, so this is a lower bound for the fibre of the stage-9 variety, not a statement about
irreducibility.)

C4 (stage 10; exact linear test of Lemma 1 evaluated in float64). On 197 real points of the stage-9 variety (walks
from the 16 starts) rho_9 <= 4e-14. At the 186 points with S(0) != 0, rho_10 lies between 4.7e-7 and 3.7e-3: none of
these 6-jets extends to stage 10. They include points next to W0 = 0 with strain (one walk crosses W0 = 0; at
|W0| = 3e-5, (u11, s2) = (0.076, -0.060), rho_10 = 4.7e-7, the same size as at its neighbours with |W0| ~ 1e-3): along
Y' the defect does not vanish at W0 = 0. rho_10 is small where the strain is small (rank correlation 0.5 with
|u11| + |s2|). One walk ran into the locus S(0) = 0 (11 points with u11 = s2 = 0, and W0 = 0 as well); there
rho_10 ~ 1e-14: those jets, without strain at the point, extend. [Corrected 12:20: an earlier version of this item and
two bulletin lines read these 11 points as "jets with strain at W0 = 0"; they have S(0) = 0.]

C5 (stage-10 search). Staged Gauss-Newton at stage 10 from 12 + 40 random real starts (charts kappa = 1 and
T + u12 = 1; `runs/s10_seed3.txt`, `runs/s10W_seed11.txt`): the only limits found are a jet with W0 = 0, P = 0 and
strain u11 = 0.35 (nullity 34; jets with strain on W = 0 are known to exist at every stage, X7),
four jets with S(0) = 0 (nullity 37), one spurious convergence to the uniform-field limit (kappa -> 0 with all of
Hess chi(0) -> 0; not a solution in scaled terms), and stalls (residual 1e-4..1e-7), several of them near second jets of
symmetric type. No real stage-10 jet with W0 != 0 and S(0) != 0 was found. This is the expected picture (25 equations
on a 14-dimensional total space) and no proof.

C6 (second jets of symmetric type; `e6_symtype.py`, `runs/symtype.txt`). With P = u11 = 0 held fixed and general
(non-invariant) starts, 20 real stage-9 jets were found: 8 with S(0) = 0; 8 with nullity 26 and parameter rank 3, all
INVARIANT under the half-turn (odd part of the levels <= 6 below 1e-11): the family Y_inv of M25 / M32, found here by
an engine that knows nothing of the parity; and 4 NON-invariant jets with strain and W0 != 0, with nullity 24 and
parameter rank 1: Y' meets {P = u11 = 0} in a real curve. So over a generic second jet of symmetric type only invariant
jets were seen (as M32's job I9 expects), but over a curve in that 3-space there are non-invariant stage-9 jets.
The stage-10 test of C4 at the 8 invariant jets: rho_9 <= 6e-14, rho_10 between 5.9e-8 and 3.8e-3; so none of them
extends to stage 10, which is (AX)(i) at 8 real points by a method independent of M25 / M27 / M31 (real arithmetic,
plain coefficients, no parity, no elimination). At two of the non-invariant jets over symmetric type: rho_10 = 2e-4,
1e-3.

C7 (complex points). The same search with complex starts (16 trials, 8 converged, `runs/s9c_seed7.txt`): all 8 jets
have complex (P, u11) != 0, S != 0, W0 != 0, nullity 26 and parameter rank 3. Together with C1 and C6: every stage-9
jet with strain and W0 != 0 found from random starts, real or complex, lies on a 3-fold whose image in parameter
space is 3-dimensional (Y_inv, or of the type of Y'); no component of larger dimension or with a larger image was
seen. (Random starts do not enumerate components; several components of the type of Y' are not excluded.)

C8 (M37's slice, numerically; `e8_base.py`, `runs/base_a.txt`). Fix the base point (P + u11, T + u12, T + u21)
= (x, y, t), the entries of Hess_perp psi, at the values of the jet of Theorem 4, (0.0935, 0.1142, -0.0397), and leave
(u11, T) free: no invariant jet lies over it (x != 0) and W0 = -4y != 0. 50 real starts: 4 converge, to one jet with
S(0) = 0 (nullity 31, rho_10 = 7e-15: it extends) and three distinct jets with strain, (u11, T) = (0.566, -0.007),
(0.298, 0.199), (0.395, 0.365), each isolated over the base point (nullity 23), with rho_10 = 1.4e-3, 1.9e-5, 8.7e-6.
With the jet of Theorem 4 ((u11, T) = (-0.382, -0.050)): at least four real branches of Y' over this base point, none
extending to stage 10. An exact version of this slice has the same obstacle as Sec. 2 of result.md (two symbolic
second-jet parameters destroy the constant pivots).

## 6. Consequence for Theorem G of M32

Theorem G (M32) is an implication from (AXG'_L) for some L. By Theorem 4 its hypothesis fails for L = 9. The natural
replacement is (AXG_10) (with it the proof of Theorem G shortens: S = 0 at every axis point with W != 0, no use of
Corollary 4). (AXG_10) is not decidable by slices with fixed second jet: over a generic second jet already the stage-9
fibre is empty, so such slices (M32's jobs G9a-e, G10a) only test that no component of the stage-9 variety dominates
the parameter space. What has to be excluded at stage 10 lives over the two 3-folds V_inv = {P = u11 = 0} (this is
(AX)(i) for general jets, job I10) and V' (no exact description; numerical evidence C4, C5).
