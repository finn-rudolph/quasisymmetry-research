# M19: proved statements (quasisymmetric MHS, class (b), jets at a point)

## Setting

The one-system of `SEARCH_INSTRUCTIONS.md` ("the whole problem"): unknowns a vector field B and a scalar p near a
base point 0, and two profiles C(p) = sum_k c_k p^k, D(p) = sum_k d_k p^k (shift p so that p(0) = 0). Put

    F = |B|^2,   J = curl B,   u := (C(p) B + grad p x B) / F,
    E1 := J + u + D(p) B,   E2 := div B,   E3 := B . grad p,   Q := u . grad F .

The one-system is E1 = 0, E2 = 0, E3 = 0 (it implies force balance J x B = grad p, and Q = 0 by (I1) below, i.e.
quasisymmetry). Write B0 = B(0), g0 = grad p(0), c0 = C(0), F0 = |B0|^2, u0 = u(0); E3 at degree 0 is B0 . g0 = 0.
We assume B0 != 0 and u0 != 0 (the latter holds when g0 != 0, since |u0|^2 = (c0^2 + |g0|^2 F0)/F0^2).

Jets. P_d = homogeneous polynomials of degree d in (x, y, z); [f]_d = degree-d part of a series f. Levels:
p_k (degree-k part of p) has level k, B_k has level k+1, c_k level k+1, d_k level k+2. The level-L equations are
E1, E2, Q at degree L-2 and E3 at degree L-1. Stage L = all unknowns and equations of level <= L; Z_L = its solution set.
Weight w = level - 1: every monomial of a level-L equation has total weight <= L-1 (check term by term: curl B and div B
at degree j carry B_{j+1}; u_j and E3_j have weight exactly j; d_a p^a B at degree j has weight a+1+(j-a) = j+1;
Q_j has weight j+1). Hence the level-L equations are affine in the level-L unknowns, with coefficients depending on
the level-1 data (B0, g0, c0) only, and stage N is affine in all levels > (N+1)/2.

## Identities (valid for all smooth B, p, C, D with F != 0; no equation assumed)

(I1)  Q = - F div E1 - grad p . E1 + (C + F D) E2 + (C' + D + C/F + F D') E3.

Proof. div E1 = div u + D' E3 + D E2 (div J = 0). F u = C B + grad p x B gives
div(F u) = C' E3 + C E2 - grad p . J, and grad p . J = grad p . E1 - grad p . u - D E3 with grad p . u = C E3 / F.
So div(F u) = C' E3 + C E2 - grad p . E1 + C E3/F + D E3, and Q = u . grad F = div(F u) - F div u
= div(F u) - F (div E1 - D' E3 - D E2), which is (I1).  []

(I2)  Phi := [Lap, u.grad] F + 2 u . grad( |grad B|^2 + B . curl(u + D(p) B) )
          = Lap Q - 2 u . grad[ (B.grad) E2 - B . curl E1 ],
where [Lap, u.grad] F = Lap(u.grad F) - u.grad(Lap F) = sum_j (Lap u_j) d_j F + 2 sum_ij (d_i u_j)(d_i d_j F) and
|grad B|^2 = sum_ij (d_i B_j)^2.

Proof. (B.grad)E2 - B.curl E1 = B.grad div B - B.curl curl B - B.curl(u + D B) = B . Lap B - B.curl(u + DB), and
B . Lap B = Lap F / 2 - |grad B|^2. Insert into the right-hand side.  []

Both identities were also checked as series identities at random jets mod p (`lemma_check.py`, (I1), (I2)).
Note B.curl(D B) = D B.J, so Phi does not involve d D/dp.

## Lemma 1 (the genuine conditions are the Taylor coefficients of Phi)

Let L >= 4 and X in Z_{L-1} (real jet, B0 != 0, u0 != 0). Then X extends to a point of Z_L (the level-L equations
are solvable for p_L, B_{L-1}, c_{L-1}, d_{L-2}) if and only if

    [Phi]_{L-4}(X) = 0          (C(L-2, 2) scalar conditions),

where Phi is computed from the polynomials of X (p to degree L-1, B to degree L-2, c to c_{L-2}, d to d_{L-3}); by the
manifest form of Phi, [Phi]_{L-4} involves only levels <= L-1. On the solutions, Phi is the Laplacian of the
quasisymmetry residual, corrected by the equations: Phi = Lap(u . grad|B|^2) mod (E1, E2).
In particular stage 11 on Z_10 is the 36 conditions [Phi]_7 = 0, a polynomial map of the stage-10 coefficients
(after B0 is normalised to e_z, 1/F is a polynomial series in the jet), with no projector and no level-11 unknowns.

Proof.
(a) Top block. Let y = (p^, b^, gamma, delta) = (p_L, B_{L-1}, c_{L-1}, d_{L-2}). By the weight count the level-L
equations are E_L(X; y) = N_L(X) + Sigma_L y with
    Sigma_L y = ( curl b^ + delta (g0.x)^{L-2} B0 ,  div b^ ,  2 (u0.grad)(B0 . b^) ,  (B0.grad) p^ + g0 . b^ )
in the order (E1, E2, Q, E3): in u_{L-2} no level-L unknown occurs (p_L enters grad p only at degree L-1, B_{L-1}
only at degree L-1, c_{L-1} only at degree L-1), F_{L-1} contains 2 B0.b^, and D(p)B at degree L-2 contains
delta (g0.x)^{L-2} B0. gamma is a zero column.
(b) Kernel of Sigma_L is (L+7)-dimensional. Put w = (g0.x)^{L-2} B0; div w = (L-2)(g0.x)^{L-3} g0.B0 = 0, so
w = curl b_w with div b_w = 0. From E1, E2: b^ = -delta b_w + grad h with h in P_L harmonic. Q: (u0.grad)(B0.grad) h
= delta (u0.grad)(B0 . b_w); the right side is harmonic because Lap(B0.b_w) = B0 . Lap b_w = -B0 . curl w
= -(L-2)(g0.x)^{L-3} B0.(g0 x B0) = 0. For non-zero real vectors a, the map (a.grad): H_k -> H_{k-1} (harmonic
polynomials) is onto with kernel the 2-dimensional space of harmonic polynomials independent of the a-direction
(rotate a to e_z). Hence (u0.grad)(B0.grad): H_L -> H_{L-2} is onto with a 4-dimensional kernel, and h is determined
by delta up to 4 dimensions. E3: (B0.grad) p^ = -g0.b^ is solvable, p^ unique up to ker(B0.grad) on P_L, dimension
L+1. With gamma free: kernel 4 + (L+1) + 1 + 1 = L+7.
(c) Cokernel. #rows = 5 C(L,2) + C(L+1,2), #cols = C(L+2,2) + 3 C(L+1,2) + 2, so
dim coker Sigma_L = #rows - #cols + (L+7) = (L-2)^2 = C(L-1,2) + C(L-2,2).
(d) Two families of left null vectors. Syz_L(e) := [div e1]_{L-3} (C(L-1,2) functionals) and
    Ccal_L(e) := [ Lap q - 2 (u0.grad)( (B0.grad) e2 - B0 . curl e1 ) ]_{L-4}   (C(L-2,2) functionals),
e = (e1, e2, q, e3) the level-L equation values. Syz_L Sigma_L = 0: div curl b^ = 0 and div w = 0.
Ccal_L Sigma_L = 0: for the b^-part, Lap(2(u0.grad)(B0.b^)) = 2(u0.grad)(B0 . Lap b^) and
Lap b^ = grad div b^ - curl curl b^; for the delta-part, B0 . curl w = 0; p^ and gamma do not enter e1, e2, q.
They are independent: in a combination, the q-component is Lap^T applied to the Ccal-coefficients and Lap: P_{L-2}
-> P_{L-4} is onto, so the Ccal-coefficients vanish; then div: P_{L-2}^3 -> P_{L-3} is onto. By (c) they span the
cokernel.
(e) Ccal_L(E_L(X; y)) = [Phi]_{L-4}(X) for every y. By (I2), Phi = Lap Q - 2 u.grad W with
W = (B.grad)E2 - B.curl E1. On X in Z_{L-1} (any level-L extension y) all equation values of level <= L-1 vanish,
i.e. E1, E2, Q vanish through degree L-3 and E3 through degree L-2. Hence W vanishes through degree L-4,
[W]_{L-3} = (B0.grad)[E2]_{L-2} - B0 . curl [E1]_{L-2}, [u.grad W]_{L-4} = (u0.grad)[W]_{L-3}, and
[Lap Q]_{L-4} = Lap [Q]_{L-2}. So [Phi]_{L-4} = Ccal_L(E_L(X; y)); the left side does not involve y.
(f) Syz_L(E_L(X; y)) = [div E1]_{L-3} = 0 automatically: by (I1), F div E1 = -Q - grad p.E1 + (C+FD)E2 + (...)E3, and
at degree L-3 the right side involves only Q, E1, E2 through degree L-3 and E3 through degree L-3, all zero on Z_{L-1}.
(g) Conclusion. If X extends, then [Phi]_{L-4}(X) = Ccal_L(0) = 0. Conversely if [Phi]_{L-4}(X) = 0, then
Ccal_L(N_L(X)) = 0 by (e) and Syz_L(N_L(X)) = 0 by (f); by (d) N_L(X) lies in the image of Sigma_L.  []

Exact checks (`lemma_check.py`, runs/lemma_check_L7.txt, mod p = 67108859): (I1), (I2), level independence for L <= 7;
kernel L+7 and cokernel (L-2)^2 for L = 2..7 at random level-1 data; Ccal Sigma = Syz Sigma = 0 and [Ccal; Syz] spanning
the left null space; at exact points of Z_{L-1} built level by level, [Phi]_{L-4} = Ccal(N_L), and level L is solvable
exactly when [Phi]_{L-4} = 0 (tested in both directions). `ccount.py`: kernel L+7 and syzygy-free cokernel C(L-2,2)
of the top block for L = 7..12.

Remarks.
1. Same structure as vacuum (M18 Lemma 1, where Phi = Lap(u.grad F) and the top kernel is L+5): the level-L
   unknowns reach Q only through 2 (u0.grad)(B0.grad) h with h harmonic, which preserves harmonicity.
2. Comparison with the chart (p, b, s) of M2/M15. The counts of new conditions per stage agree from stage 11 on:
   Cartesian C(N-2,2) - (N+6) = C(N-1,2) - 2N - 4 (M15) identically in N; exact elimination counts on the 6-jet
   (`ccount.py 6 7 12`) give increments 19 (stage 11) and 27 (stage 12), as in M15. The chart's genuine level-l
   conditions (C(l-1,2), M15) have the same polynomial degree l-3 as the Cartesian [Phi]_{l-3} at level l+1: the
   chart's level l carries part of Cartesian level l+1 (b = |B|^2 is a coordinate, so b_l ~ 2 B0.B_l sits at level l).

## Lemma 2 (transfer: the pressure-stream part, and the rank on U)

Normalise B0 = e_z by a rotation (general B0 below). The level-(L-1) top kernel K_{L-1} (dimension L+6) contains the
pressure-stream directions p_{L-1} = psi(x, y) in P_{L-1}(x, y) (= ker(B0.grad) on P_{L-1}), all other level-(L-1)
unknowns zero. The transfer T_L: K_{L-1} -> P_{L-4}, kappa -> d/d kappa [Phi]_{L-4} (= Ccal_L applied to the coupling of
level L-1 into the level-L rows, which depends on levels <= 2 only), is on these directions

    T_L psi = (w . grad) Lap psi,      w = B0 x grad(F + 2p)(0) / F0 = 2 B0 x grad P(0) / F0,   P = p + |B|^2/2 .

Since force balance gives grad P = (B.grad)B, w = 2 B0 x (B.grad B)(0)/F0 = 2 B0 x kappa0 (kappa0 the field-line
curvature vector at 0). If w != 0, T_L maps the stream directions onto P_{L-4}(x, y) (rank L-3: Lap: P_{L-1}(x,y) ->
P_{L-3}(x,y) is onto, and a non-zero directional derivative in the (x,y)-plane maps P_{L-3}(x,y) onto P_{L-4}(x,y)).
On U with c0 != 0 this is automatic: Q = 0 at degree 0 gives (g0 x B0).grad F(0) = -c0 G0, and B0 x grad P(0) = 0 would
force (g0 x B0).grad P(0) = 0, i.e. -c0 G0/2 = 0.

Proof. Moving X in Z_{L-1} along psi keeps all rows of level <= L-1 zero, so the change of [Phi]_{L-4} is Ccal_L of the
change of the level-L rows (Lemma 1 (e)). psi has weight L-2; in a level-L row it can only multiply data of weight <= 1.
It enters: u_{L-2} through grad psi x B0 / F0 (grad p at degree L-2), hence E1_{L-2} by grad psi x B0/F0 and Q_{L-2}
by (grad psi x B0).grad F(0)/F0 = grad psi . (B0 x grad F(0))/F0; E3 (not seen by Ccal); C(p), D(p) only at degree
>= L-1; E2 not at all. With curl(grad psi x B0) = -B0 Lap psi + grad(B0.grad psi) = -B0 Lap psi,
Ccal_L = Lap(dQ) - 2(u0.grad)(-B0.curl dE1) = [(B0 x grad F0)/F0 . grad] Lap psi - 2 (u0.grad) Lap psi.
Only the component of the operator orthogonal to B0 acts on Lap psi (a function independent of the B0-direction);
the orthogonal part of -2 u0 is -2 g0 x B0 / F0 = 2 B0 x g0 / F0.  []

Exact checks (`transfer_struct.py`, B0 = e_z, g0 = e_x, random Z_2/Z_3 points mod p): the formula holds for every psi,
L = 4..9; rank T_L = L-1 for L = 4..10 (`transfer.py`), of which L-3 from the stream part and rank(d_z T_L) = 2 from
the rest; at a 2-jet with S_u(0) = 0 (sym grad u(0) = 0) rank T_L = L-3 and d_z T_L = 0 (L = 4..8); at
grad P(0) || B0 (kappa0 = 0, which forces G0 = 0) the stream part vanishes and rank T_L = 4 (L = 6..8).
CLAIM (exact at sample points, not proved for all jets): rank T_L = L-1 iff kappa0 != 0 and S_u(0) != 0, as in vacuum
(M18 Lemma 2).
Consequence for counting: the newest kernel absorbs L-1 of the C(L-2,2) conditions; the stage counts (`ccount.py`) show
that 7 more are absorbed through ker T_{L-1} (older fiber, lifted through level L-1), so stage L adds
C(L-2,2) - (L+6) conditions on lower data (19 at L = 11). After the stream absorption the remaining level-L
conditions are [d_z Phi]_{L-5} (B0 = e_z) modulo 9 directions: their principal symbol has the factor xi.B, the
Cartesian counterpart of M2's (xi.u)(xi.B) on rho in the chart (whose newest kernel is larger, 2l+6).

## Exact computations (CLAIM level: exact mod p = 67108859 at sample points, not proofs for all jets)

C1. Exact points of Z_6 by linear algebra (`zcount.py`). Stage 6 puts exactly one condition on the 3-jet
(`ccount.py 3 4 6`: the level-4 condition [Phi]_0, affine in the level-3 kernel); stage 6 given the 3-jet is affine in
levels 4..6. So Z_6 is parametrised by c0, the level-2 kernel (9), the level-3 kernel (10) minus one linear condition,
and a 27-dimensional affine fibre: dim Z_6 = 46 (normalisation B0 = e_z, g0 = e_x).
C2. Counts at such a solution point (conditions on the 6-jet, syzygy rows dropped), stages 7..12:
10, 18, 25, 38, 57, 84 (new 8, 7, 13, 19, 27). Hence the expected dimension of pi_6(Z_10) is 46 - 38 = 8, exactly the
chart's free family (M9, M15: "6-dimensional, 8 with C0 and |u0| free"), and stage 11 adds 19 conditions on it
(expected dimension -11), stage 12 adds 27. At random (non-solution) 6-jets the stage-10 count is 35: the 3 extra
conditions at solution points come from the low equations (as M15 found in the chart, one extra there).
C3. Stellarator-symmetric jets (I = rotation by pi about a line through the base point; p, B_y, B_z even and B_x odd in
(y, z); then E1_x, E2, E3, Q, Phi are odd; `inv_counts.py`, `zcount.py ... inv`): invariant genuine conditions
0, 2, 2, 6, 6, 12, 12, 20, 20 and invariant transfer ranks 0, 2, 2, 3, 3, 4, 4, 5, 5 (L = 4..12), the same pattern as
M18's vacuum counts. dim Z_6^inv = 31; conditions at an invariant solution point 6, 9, 14, 19, 30, 41 (stages 7..12):
expected dim pi_6(Z_10)^inv = 12, stage 11: +1 (not overdetermined), stage 12: -10. Points of the symmetry line have
G = B.grad F = 0 (G is odd), so they lie outside U = {dF ^ dG != 0, G != 0}.

## Chart <-> Cartesian (numerical, float64; `convert.py`, `cfiber.py`)

A chart (p, b, s) s-gauge stage-N jet gives, by inverting x = X(q), a Cartesian stage-N jet of the one-system
(p to degree N, B to degree N-1, C, D profiles); the chart equations are the one-system in adapted coordinates.
Verified at M2's stage-10 jet and at X11's endpoints newE, pin_curve, face_B_finer: all Cartesian rows of level <= 10
vanish to round-off and u(one-system) = X_s, [Phi]_0..6 ~ 0. So chart stage N corresponds to Cartesian stage N, and the
stage-11 question in the chart is the question [Phi]_7 = 0 on Cartesian Z_10 (both: 19 new conditions on an 8-dimensional
family). `cfiber.py` minimises |[Phi]_7| over the exact Cartesian stage-10 fibre over the 6-jet (coupling rank 17):
7.0e-8 (pin_curve), 1.8e-10 (newE), 2.3e-7 (face_B_finer), small where X11's chart objective is small.

C4. Relation to M2's third-order hidden condition (exact, `transfer_struct.py`, L = 6..9, B0 = e_z, random Z_3 point):
the whole image of the newest transfer T_L lies in ker((u0.grad)(B0.grad)) (rank of (u0.grad)(B0.grad) T_L = 0; the
stream part by Lemma 2, the remaining rank-2 part as computed). Hence the conditions [(u0.grad)(B0.grad) Phi]_{L-6}
(C(L-4,2) of them) are never absorbed by the newest kernel: principal symbol (xi.u)(xi.B), the form M2 identified in the
chart for chi = (u.grad)(B.grad) rho + ..., with Phi in place of rho. In Cartesian coordinates coker T_L is these plus
L-6 further directions (C(L-2,2) - (L-1) = C(L-4,2) + (L-6)), which the chart's larger newest kernel (2l+6) absorbs.
