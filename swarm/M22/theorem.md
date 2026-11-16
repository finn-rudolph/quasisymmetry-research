# M22: proved statements (zero strain along a stellarator symmetry line)

Evidence levels: Lemma 0, Lemma 1, Proposition 2, Corollary 3 have complete hand proofs below, with exact symbolic
checks (`lemma1_check.py`, sympy, generic functions; output `runs/lemma1_check.txt`); Proposition 4 is an exact
family verified symbolically (`helical_check.py`). The two algebraic statements B(L), R(L) of Section 5 are NOT
proved in general (exact computations on fixed second jets only: CLAIM); the "Conditional theorem" there is a proved
implication from them.

## Setting and notation

Witness system (M16):  E:  Delta chi = 0,  div u = 0,  [u, grad chi] = 0,  u . grad chi = 1;   B = grad chi,
F = |B|^2,  S_v = sym grad v (the strain of a vector field v),  [v, B] = (v.grad)B - (B.grad)v.
V(B) := { v : div v = 0, S_v B = 0 }  (M8's space; it contains every Killing field, and the witness u).

l is a straight segment; Cartesian coordinates (x, y, z) with l on the x-axis; rho = (y^2 + z^2)^(1/2).
"g = O(rho^m) on l" means: g and all its derivatives of order < m vanish on l (g smooth).
For x on l:  B0(x) = B(x,0,0),  b = |B0|,  e_par = B0/b,  e_perp = e_x x e_par,  and the normal coordinates
eta = (y,z).e_perp, zeta = (y,z).e_par  at the point (x,0,0)  (the frame may turn with x).
The degree-m "normal part" of a smooth g at (x,0,0) is the degree-m part of its Taylor polynomial in (y, z).

Hypothesis (L) on chi at l:   B != 0 and B perpendicular to l on l,   and   d_i d_j chi = 0 on l for i, j in {y, z}.
Then on l the normal block of Hess chi vanishes, grad F = 2 Hess(chi) B0 is parallel to l, and
F' := dF/dx = 2 B0 . d_x B0.
(L) holds if chi o sigma = -chi for sigma(x,y,z) = (x,-y,-z) and B != 0 on l: the stellarator-symmetric case
(then chi_xx = 0 on l as well, and u anti-invariant, sigma_* u = -u; the witness of an odd chi can be taken
anti-invariant, and is anti-invariant when it is unique).

## Lemma 0 (three facts about V(B))

Let chi be harmonic and v in V(B), f := v . B. Then
  (F1) [v, B] = grad f,     (F2) Delta f = 0,     (F3) v(F) = 2 B(f).
Proof. For any v and closed B^flat = d chi:  L_v B^flat = d(i_v B^flat) = d(v.B), and
L_v B^flat = (L_v g)(B, .) + g([v,B], .) = 2 S_v B + [v,B]^flat. So [v,B] = grad(v.B) - 2 S_v B  (I1), which is
(F1) on V(B). For any v, B: div[v,B] = v.grad(div B) - B.grad(div v)  (I3); with div B = div v = 0 and (F1),
Delta f = div[v,B] = 0. Finally v(F) = (L_v g)(B,B) + 2 g([v,B],B) = 2 S_v(B,B) + 2 B.[v,B]  (I2) = 2 B(f).  QED
(I1)-(I3) are checked symbolically for generic chi, v in `lemma1_check.py`, Part A.
For the witness, f = 1; for a Killing field K, f = K(chi) is a harmonic function.

## Lemma 1 (the zero strain propagates from second order on)

Let chi be harmonic near l and satisfy (L); let v in V(B) be smooth. Suppose S_v = O(rho^n) on l for some n >= 2.
Then:
 (i)  there is a Killing field K with w := v - K = O(rho^(n+1)) on l, and for every x the degree-(n+1) normal part
      of w at (x,0,0) is  c(x) eta^(n+1) e_x  with a smooth function c on l;
 (ii) c(x) F'(x) = 0 for every x.
Consequently, if F' != 0 on a dense subset of l, then S_v = O(rho^(n+1)) on l.

Proof. (i) d_i d_j v_k = d_i S_jk + d_j S_ik - d_k S_ij = O(rho^(n-1)), and n >= 2, so D^2 v = 0 on l. Hence Dv is
constant along l, equal to a matrix A, skew because S_v = 0 on l, and v(x,0,0) = v(p0) + A (x - x0) e_x. Put
K(q) = v(p0) + A (q - p0), a Killing field, and w = v - K: w = 0 and Dw = 0 on l, D^2 w = O(rho^(n-1)), so
w = O(rho^(n+1)). w is in V(B) and S_w = S_v.
Let w_(n+1)(x; y, z) be its degree-(n+1) normal part. The degree-n normal part of S_w is the symmetrised gradient of
w_(n+1) in the variables (y, z) only (an x-derivative of a term of normal degree n+1 has normal degree n+1). In the
frame (e_x, e_perp, e_par) at x, with components (w1, w2, w3) of w_(n+1):
   S_xx = 0, S_x,perp = d_eta w1 / 2, S_x,par = d_zeta w1 / 2, S_perp,perp = d_eta w2, S_par,par = d_zeta w3,
   S_perp,par = (d_eta w3 + d_zeta w2)/2.
The degree-n part of S_w B = 0 is S_n B0 = 0: d_zeta w1 = 0, d_eta w3 + d_zeta w2 = 0, d_zeta w3 = 0; the degree-n
part of tr S_w = div w = 0 then gives d_eta w2 = 0. So w1 = c eta^(n+1), w2 = e zeta^(n+1), w3 = g eta^(n+1) with
(n+1)(g eta^n + e zeta^n) = 0, i.e. e = g = 0.
(ii) Put f = w . B. By (L), B = B0(x) + (h' eta + k' zeta) e_x + O(rho^2) near (x,0,0), where h' = e_perp . d_x B0,
k' = e_par . d_x B0 = b'(x), and F' = 2 b k'. Since w_(n+1) is parallel to e_x and B0 is orthogonal to e_x,
f = O(rho^(n+2)), with degree-(n+2) normal part
   f_(n+2) = c eta^(n+1) (h' eta + k' zeta) + b W,      W := e_par . w_(n+2).
(F3) at normal degree n+1:  w(F) = c F' eta^(n+1) + O(rho^(n+2)),  2 B(f) = 2 b d_zeta f_(n+2) + O(rho^(n+2))
= 2 b k' c eta^(n+1) + 2 b^2 d_zeta W + ...; as F' = 2 b k' this gives d_zeta W = 0, so W = d(x) eta^(n+2).
(F2) at normal degree n (only the two normal derivatives contribute):
   0 = (d_eta^2 + d_zeta^2) f_(n+2) = (n+2)(n+1)(c h' + b d) eta^n + (n+1) n c k' eta^(n-1) zeta.
The coefficient of eta^(n-1) zeta gives c k' = 0, i.e. c F' = 0 (b != 0, n >= 1).
If F' != 0 on a dense set, c = 0 on l by continuity, so w = O(rho^(n+2)) and S_v = S_w = O(rho^(n+1)).  QED

Machine check (`lemma1_check.py`, Part B, n = 2, 3, 4; chi = b(x) zeta + generic cubic, w = c(x) eta^(n+1) e_x +
generic W_(n+2), all coefficients arbitrary functions of x, turning frame): the degree-(n+1) part of w(F) - 2B(f)
equals -2 b^2 d_zeta W, and the degree-n part of Delta f equals
(n+1) n c b' eta^(n-1) zeta + (n+2)(n+1) c b theta' eta^n + b Delta_perp W, identically.

Remarks.
1. The hypothesis F' != 0 cannot be dropped: chi = z, u = (4y^3, 0, 1) (X27's example) has S_u = O(rho^2) on l and
   is not Killing; here c = 4, F' = 0. This is exactly the structure (i).
2. The step fails for n = 1: if only S_v = 0 on l, D^2 v need not vanish on l and the osculating Killing field turns
   along l (Proposition 2). Example with F' = 0: chi = z, u = (xy, -(x^2+y^2)/2, 1) is in V(B), anti-invariant, with
   S_u = y diag(1, -1, 0): zero on l, not O(rho^2).
3. Lemma 1 is a statement about V(B) for an arbitrary harmonic chi with (L); the witness equation u.B = 1 is not used.
   Equivalent form of (ii) (M21 Lemma A): Lop(S) = div(S grad F) + 2 Hess chi : (B.grad) S vanishes on V(B)
   (Lop(S_v) = B . grad Delta(v.B)); at normal degree n-1 it reads F' c n eta^(n-1) = 0.

## Proposition 2 (what zero strain on the line means; the base case)

Let chi be harmonic and odd under sigma, B != 0 on l, and let v in V(B) be anti-invariant (sigma_* v = -v) with
S_v = 0 on l. (On l an anti-invariant v is perpendicular to l, Dv has only the entries (x,perp), (perp,x), (x,par),
(par,x), and S_v has only the component S(e_x, e_perp) =: s, because S_v B = 0; so S_v = 0 on l is ONE scalar
condition s(x) = 0.) Put v0(x) := v(x,0,0). Then
 (a) Dv = omega(x) x  on l, with omega = e_x x v0'(x), perpendicular to l. The osculating Killing field
     K_x(q) = v0(x) + omega(x) x (q - (x,0,0)) satisfies d K_x / dx = omega'(x) x (q - (x,0,0)).
 (b) The first normal part of S_v is
     S_1 = alpha (e_x e_x - e_perp e_perp),   alpha = -v0''(x) . (y, z),
     and the quadratic part of v at p = (x0,0,0) is, with X = x - x0, alpha_y = -v0''.e_perp, alpha_z = -v0''.e_par,
     and (eta, zeta) the normal coordinates at p,
        v_2 = ( X (alpha_y eta + alpha_z zeta),  -alpha_y (X^2 + eta^2)/2 - alpha_z eta zeta,
                alpha_z (eta^2 - X^2)/2 )            in the frame (e_x, e_perp, e_par)(x0).
 (c) Hence: S_v = O(rho^2) on l  <=>  v0'' = 0 on l (v restricted to l is affine in x)  <=>  K_x does not depend
     on x  <=>  the 2-jet of v at every point of l is the 2-jet of a Killing field.
 (d) For the witness u of a solution with F' != 0:  u0' = (Hess_perp F / F') u0  on l (Hess_perp F the normal
     block of Hess F on l), so the base case reads [(Hess_perp F / F')' + (Hess_perp F / F')^2] u0 = 0.
Proof. (a) On l, Dv is skew, so Dv = omega x; v0' = Dv e_x = omega x e_x, hence omega = e_x x v0' + (omega.e_x) e_x,
and omega.e_x = 0 because the (perp,par) entry of Dv vanishes on l.
d K_x/dx = v0' - omega x e_x + omega' x (q - p_x) = omega' x (q - p_x).
(b) d_x(Dv)|_l = omega' x, i.e. d_x d_j v_i = (omega' x)_ij on l. For m, n in {y, z}: d_m S_xx = d_m d_x v_x =
(omega' x)_xm, which is alpha = -omega'_3 y + omega'_2 z = -v0''.(y,z) (v0'' = omega' x e_x);
d_m S_xn = ((omega' x)_nm + d_m d_n v_x)/2 = 0 (omega'_1 = 0, and v_x is odd in (y,z)). S = 0 on l and S B = 0 give
(d_m S) B0 = 0 on l, so the entries (x,par), (perp,par), (par,par) of d_m S vanish, and tr S = 0 gives
d_m S_perp,perp = -d_m S_xx. This is the stated S_1. The 2-jet of v at p is then determined by the 1-jet of S
(d_i d_j v_k = d_i S_jk + d_j S_ik - d_k S_ij); the stated v_2 has div v_2 = 0 and
sym D v_2 = alpha (e_x e_x - e_perp e_perp) (the terms in X cancel in the symmetric part), so it is that 2-jet.
(c) is immediate from (a), (b) and the proof of Lemma 1 (i).
(d) Differentiate u(F) = 0 once and restrict to l: Hess(F) u0 + (Du)^T grad F = 0 with grad F = F' e_x and
(Du)^T = -omega x, so Hess_perp(F) u0 = F' omega x e_x = F' u0'.  QED
(The formula for v_2 is reproduced by the exact jet model: `show_eqs.py`, level-3 coefficients of u.)

## Corollary 3 (reduction of the propagation problem to the 2-jet of u along the line)

Let (chi, u) be a real-analytic solution of E on a connected open set containing a segment of a line l, with chi
satisfying (L) at l (e.g. stellarator-symmetric about l) and F not constant on l. If the strain S_u AND its first
derivatives vanish on l (equivalently, by Proposition 2: S_u = 0 on l and u restricted to l is affine in x), then
u is a Killing field on the whole domain.
Proof. F' is analytic and not identically zero on l, so F' != 0 on a dense open subset. Lemma 1 with n = 2, 3, ...
gives S_u = O(rho^m) on l for every m. S_u is analytic and vanishes to infinite order at a point, so S_u = 0 on the
connected domain.  QED

With X27's Lemma A (F' != 0 at the crossing with a regular closed axis) and Lemma C (a Killing vacuum witness near
the whole axis is incompatible with a definite transverse flux Hessian): a stellarator-symmetric analytic vacuum QS
field with nested tori about a regular closed axis with definite Q cannot have S_u = O(rho^2) on an axis-crossing
symmetry line. What remains for "S_u = 0 on l => contradiction" is the base case: S_u = 0 on l => u|_l affine.

## Proposition 4 (the helical rank-one family; exact)

In cylindrical coordinates (R, phi, Z) about an axis A, for constants c, d (c != 0) and an arbitrary smooth function
alpha(R), with beta := (1 - alpha d)/c:
    chi = d phi + c Z,      u = alpha(R) d_phi + beta(R) d_Z
solve E (Delta chi = 0, div u = 0, [u, B] = 0, u.B = alpha d + beta c = 1). F = c^2 + d^2/R^2, G = B.grad F = 0
identically (|B| is constant along field lines), hence W = 0. chi is odd and u anti-invariant under the rotation by
pi about every line l through A perpendicular to A in the plane Z = 0 (and its screw images). On l:
 - the strain is s = (R^2 c^2 + d^2) alpha'(R) / (2 R c): non-zero unless alpha' = 0, i.e. unless u is Killing;
 - in X27's normal form (|B0| = 1 after scaling chi) the second jet satisfies  a h^2 = k (r - h);
 - equivalently (given g = 0): the normal Hessian of F on l has rank one (F = F(R)).
The limit c -> 0 with w = beta fixed is the purely toroidal field chi = phi, u = d_phi + w(R) d_Z (h = 0, r = 0).
B is helically (Euclidean-) symmetric; the flux function psi (grad psi = u x B) is a function of R.
Proof. Direct computation: `helical_check.py` (sympy, exact), log `runs/helical_check.txt`. The rank-one statement:
with g = 0 the level-2 relations on l are Hess_perp(F) u0 = F'(u0' - 2 s e_perp) and Hess_perp(F) B0 = -F' B0'
(first derivatives of u(F) = 0 and B(F) = G on l), which determine Hess_perp F when a != 0; its determinant
vanishes iff a h^2 = k (r - h) (b = 1).  QED

## 5. The two algebraic statements used for fields (status: CLAIM, exact mod p on fixed second jets; result.md)

Statement B(L) (base case): for an invariant stage-L jet of E at a point p of l (normal form of X27: B0 = e_z,
u0 = (0,a,1), second jet (a,h,k,r,t), k != 0) which satisfies the line conditions [x^j] S_xy(x,0,0) = 0 for
0 <= j <= L-3 (so t = -r), the quadratic part of u vanishes (alpha_y = alpha_z = 0).
B(7) is false; B(9) holds on every second jet tested.

Statement R(L) (the dG = 0 alternative): an invariant stage-L jet at p with [x^j] d_y G(x,0,0) = 0 for
0 <= j <= L-4 (W = 0 along l) and strain s = (r+t)/2 != 0 has a h^2 = k (r - h) and G = B.grad F = 0 through the
degree determined by its levels <= L-2. R(9), R(11), R(13) hold on every second jet tested (off the hypersurface
there is no such jet; on it the jets found are of the type of Proposition 4).

**Conditional theorem.** Let (chi, u) be a real-analytic solution of E on a connected neighbourhood of a segment of
l, stellarator-symmetric about l (chi odd, u anti-invariant), with F not constant on l and B != 0 on l. Assume
B(L0) for some L0 and all real zero-strain second jets with k != 0, and R(L) for all L and all real second jets with
k != 0. Then:
 (2) if S_u = 0 on l, then u is a Killing field (B is Euclidean-symmetric);
 (3) if dG = 0 on l, then either S_u = 0 on l (and (2) applies) or G = 0 identically (|B| constant on field lines).
Proof. (2): F' is analytic and not identically zero on l, so k != 0 on a dense open subset l' of l. At p in l' the
stage-L0 jet of (chi, u) is an invariant jet satisfying the line conditions, so alpha(p) = 0 by B(L0). alpha is
continuous on l, so alpha = 0 on l, i.e. S_u = O(rho^2) on l (Proposition 2), and Corollary 3 applies.
(3): if s(p) != 0 at some p in l', then for every L the stage-L jet at p satisfies the W-line conditions, so by R(L)
all Taylor coefficients of G at p vanish; G is analytic, so G = 0.  QED
With X27's Lemma A (F' != 0 at the crossing of l with a regular closed axis) and the pointwise statement
(P) "no real invariant stage-11 jet with W != 0 and s != 0" (X29's lane) this would give: an analytic
stellarator-symmetric vacuum QS field with nested tori about a regular closed axis is Euclidean-symmetric or has |B|
constant on field lines; no assumption on the Hessian of the flux function. (P), B, R are not proved in general.

## Proposition 6 (the dG = 0 alternative in geometric terms)

Let (chi, u) be a stellarator-symmetric solution of E near l (chi odd, u anti-invariant), in X27's normal form at a
point of l (B0 = e_z, u0 = (0,a,1), Hess chi = [[0,h,k],[h,0,0],[k,0,0]]).
 (a) On l: grad G = g (e_y - a e_z) with a function g on l, W = 2 k g, and H := B(G) = B(B(F)) = -a g.
     So where k != 0 (F' != 0): dG = 0 <=> g = 0 <=> W = 0, and where moreover a != 0: <=> B(B(F)) = 0.
     In M20's chart (psi, chi, t) (l = {chi = t = 0}, F = F(psi,t) even in t): F_tt(psi, 0) = -a g; the field
     strength along the field line through a point of l then has a degenerate critical point there.
 (b) At the crossing x0 of l with a regular closed axis (a = 0 there; hypotheses of X27 Sec. 1, Q the transverse
     Hessian of the flux function psi, grad psi = B x u):  grad G(x0) = -2 F0^(3/2) Q J kappa, Q is diagonal in the
     frame (e_x, e_perp) of the normal plane, and kappa is parallel to e_x; hence dG(x0) = 0 <=> Q_perp,perp(x0) = 0.
     In the normal form g = 2k(h - r) and Q = diag(h - t, r - h) (X29).
 (c) The rank of Q is constant along the axis. So "dG = 0 along l" forces det Q = 0 on the whole axis.
Proof. (a) G is odd, so G = 0 and d_x G = 0 on l; u(G) = 0 gives u0 . grad G = 0, so grad G is a multiple of
e_y - a e_z. grad F = 2 Hess(chi) B0 = (2k, 0, 0), so W = det(grad F, grad G, B0) = 2 k g, and
H = B0 . grad G = -a g. In M20's chart G = F_t and d_t = B - F u, so F_tt = (B - F u)(G) = H.
(b) X27 (3), (4): grad G = -h^(-1) (Dv)^T q with v = u - hB, h = 1/F0, q = grad F = 2 F0 kappa and
(Dv)_perp = -J Q / sqrt(F0); the transpose of -JQ is QJ, so the normal part of grad G is -sqrt(F0) Q J q, and the
tangential part vanishes (G = 0 on the axis). psi is sigma-even and sigma acts on the normal plane at x0 as
diag(1, -1) in (e_x, e_perp), so Q is diagonal; grad F is parallel to l at x0, so kappa is parallel to e_x and J kappa to
e_perp. The normal-form values are X29's (`degenerate_analysis.md` Lemma A, `a0_geometry.md` (4)).
(c) M1 Lemma A, step 2: Q' = -(A^T Q + Q A) along the axis (psi is conserved by the linearised field-line flow
r' = A r), so Q(s) = Y(s)^(-T) Q(0) Y(s)^(-1) with Y the fundamental matrix: a congruence.  QED

## Proposition 5 (exact rational certificates on fixed second jets; computer-assisted)

(a) R(9), exact over Q. For each of the 40 second jets with non-zero strain off the helical hypersurface listed in
`runs/cert_batch_w_L9.json` (the 14 special and 30 seeded random slices of `sweep3.py`, minus the 4 on the
hypersurface): there is NO invariant stage-9 vacuum jet over that second jet with W = 0 along the line
([x^j] d_y G(x,0,0) = 0, j <= 5), over any field of characteristic 0. On 5 of them a non-zero rational constant
appears among the compatibility equations after the exact constant-pivot elimination; on the other 35 an explicit
identity  1 = sum_i T_i E_i  with rational polynomial multipliers T_i (9 non-zero multipliers, 18 terms in total on
the generic slices) is verified.
(b) B(9), exact over Q, on the axis-type second jet (a,h,k,r,t) = (0,1,1,2,-2) (u parallel to B at the point,
W = 4k^2(h - r) = -4, zero strain): alpha_z = 2 k3v3 and alpha_y = (16/3) k3v3^2 + 10 k3v3 lie in the ideal I
generated over Q by the 39 stage-9 compatibility equations with the line conditions (identities
target = sum_i T_i E_i verified). Hence every invariant stage-9 jet over this second jet with zero strain along the
line (to the visible order) has a Killing 2-jet of u, over any field of characteristic 0.
The same holds, with the same kind of verified identities, on the axis-type second jets (0,1,1,1,-1) and
(0,2,1,2,-2) (both with h = r, i.e. W = 0 and singular Q: the dG = 0 case), (0,1,1,0,0) and (0,1,1,-3,3)
(`runs/cert_batch_b_a0.txt`; Singular lift 100-200 s each).
Proof. The equations E_i are produced over Q by X29's exporter (`swarm/X29/inv_model.py`, exact rational symbol
solves and substitutions that divide only by non-zero constants, so no component is lost and none is added) with
the line conditions appended as linear resp. polynomial equations (`line_model.py`, `wline_model.py`). The
multipliers are computed by Singular (`lift`) and the identities are then checked independently with python-flint
(fmpq_mpoly, exact): `cert_batch_w.py` for (a), `slice_cert.py` / `cert_batch_b.sh` for (b). The multiplier files
of (b) are large (33 MB of rational coefficients with up to 6500 digits) and are regenerated in about two minutes.
QED
These are statements about finite jets over single second jets; they are the exact versions of the mod-p results
on the same slices, not parametric statements.
