Last updated 2026-11-18 22:27 by M40 (Claude Fable 5.2)

# M40: one re-centring mechanism for (AX)(i) and (ii-a)

Evidence levels are stated with each item (`rules/COMMON.md`). "Proved" = complete hand proof below, resting only on
refereed statements of other lanes (M32 `theorem.md` Lemma 5; M37 `theorem.md` Proposition T; the jet model of
M16/M21/M32); identities are also machine-checked where a script is named. Not yet read by a referee. Statements about
jets are not statements about fields. Computed evidence and what is open: `result.md`.

## 0. Setting

Vacuum field B = grad chi (Delta chi = 0), normalised witness u (div u = 0, [u, B] = 0, u.B = 1), S = sym grad u (the
strain), h = Hess chi. Stage-L jets and levels: guide Definition 4.1 (chi to degree L, u to degree L - 1; equations
div u and [u, B] through degree L - 2, u.B - 1 through degree L - 1).

**Normal form at an axis-type point** (M32 Sec. 3, M37 Sec. 3). N_L is the scheme of stage-L jets with
B(0) = u(0) = e_z, chi_xz(0) = 1, chi_yz(0) = 0; then

    Hess chi(0) = [[-P, -T, 1], [-T, P, 0], [1, 0, 0]],      grad u(0) = [[u11, u12, 1], [u21, -u11, 0], [-1, 0, 0]],

pi_2 : N_L -> A^5 is the second jet (P, T, u11, u12, u21); kappa = 1, n = e_x, b = e_y, s1 = u11, s2 = (u12 + u21)/2,
tau = -u12, W(0) = -4 (T + u12). T_y N_L is the Zariski tangent space.

**Half-turn.** sigma = the half-turn about e_x acts on N_L by (chi, u) -> (-chi o sigma, -sigma_* u); P and u11 are
odd, T, u12, u21 even. The sigma-fixed jets are the *invariant* jets: P = u11 = 0 and

    (T, u12, u21) = (-h, h - g/2, 2s - h + g/2)        ("over (h, g, s)";  s2 = s, tau = g/2 - h, W(0) = 2g).

These are the jets of (AX) (dossier Sec. 2): (i) says s = 0; (ii-a) says u_0''(0) = 0, where u_0 = u restricted to the
x-axis. On an invariant jet u_x = 0 on the x-axis, so u_0''(0) = (0, d_x^2 u_y(0), d_x^2 u_z(0)). Put

    q := d_x^2 u_z(0),        r := d_x^2 u_y(0).

(In the variables of M25/M27/M31: q = 2 nr2 [checked across engines, result.md Sec. 2] and r = -2 ni2 [prior-art
check, one engine].)

**The linearised odd system.** At an invariant y in N_9 the tangent space splits into sigma-even and sigma-odd parts
(sigma is a linear automorphism of the ambient space that fixes y; characteristic not 2). In the coordinates of the
model of M32 (`swarm/M32/gx7_export_sym.py`; here `m40_engine.py`): second jet, even kernel coordinates e, odd kernel
coordinates o of levels 3..8; N_9 is cut out by the conditions of stages 4..9, each an even or an odd function of
(o, P, u11). The odd part of T_y N_9 is the kernel of

    M(y) = [ C(y) | c_P(y) | c_u(y) ],     28 x (30 + 1 + 1),

the Jacobian of the 28 odd conditions with respect to (o; P; u11) at y (the even conditions have no odd
differential at a fixed point). Put

    Pi(y) := { (a, b) : C(y) w + a c_P(y) + b c_u(y) = 0 for some w }  =  (dP, du11)(odd part of T_y N_9),
    dim Pi(y) = 2 - (rank M(y) - rank C(y)).

y is called *transversally rigid* if Pi(y) = 0. (M32's (TR_9) is the weaker Pi(y) inside {a + b = 0}; M32's det M is a
maximal minor of M after constant-pivot elimination; Pi(y) = 0 wherever that minor is non-zero.)
Computed fact (exact mod 32003 and 65521 at random points of the coordinate space, `t19_rankC.py`; not proved): rank C
= 26 identically, i.e. four combinations of the 30 odd kernel coordinates never enter the linearised odd conditions
(M32: "four odd top-level coordinates are free"). Granting this, M is in effect a square 28 x 28 system and

    y transversally rigid   <=>   rank M(y) = 28;         dim Pi(y) = 28 - rank M(y).

A full rank modulo a prime implies a full rank over Q, so rigidity found mod p at all points of a slice holds at its
complex and real points.

## 1. Lemma 1: the velocity of the odd second-jet coordinates (proved; `x1_velocity_check.py`)

**Lemma 1.** Let (chi, u) be polynomials, chi harmonic, that satisfy the equations of level <= 3 (div u = O(|x|^2),
[u, grad chi] = O(|x|^2), u.grad chi - 1 = O(|x|^3)) and are in normal form at 0 with second jet of symmetric type:
P = u11 = 0, (T, u12, u21) = (-h, h - g/2, 2s - h + g/2). Let Gamma be the field line of B through 0 with arclength l
and Frenet frame (t, n, b), and along Gamma

    P(l) := -n.(Hess chi) n / |B|,        s1(l) := n.S n.

Then at l = 0: kappa = 1, kappa' = 0, |B|' = 0, tau = g/2 - h, d_x d_z u_x(0) = -q - 2hs, and

    P'(0) = q + 4hs,        s1'(0) = -q + (g - 4h) s,        (P + s1)'(0) = g s.

No invariance under sigma is assumed.

Proof. (1) S B = O(|x|^2): 2 (S B)_i = d_i u_j B_j + B_j d_j u_i = d_i (u.B - 1) - [u, B]_i, because d_i B_j = d_j B_i.
(2) Differentiate (S B)_x in x at 0: d_x S_xz + S_xj h_jx = 0. Here S(0) = [[0, s, 0], [s, 0, 0], [0, 0, 0]],
h(0) = [[0, h, 1], [h, 0, 0], [1, 0, 0]], so S_xj h_jx = hs, and d_x S_xz = (q + d_x d_z u_x)/2. Hence
d_x d_z u_x(0) = -q - 2hs.
(3) Frame at 0. d/dl = t.grad and t = B/|B|. |B|' = B.hB/|B|^2 = h_zz(0) = 0. t' = h t = e_x at 0, so kappa = 1,
n = e_x, b = e_y. As in (1), u(F) = 2 B.(u.grad)B = 2 B.(B.grad)u + O(|x|^2) = -u(F) + O(|x|^2) (use B.(B.grad)u =
(B.grad)(u.B) - u.(B.grad)B and (B.grad)B = grad F/2), so u.grad F = O(|x|^2) for F = |B|^2. Along Gamma,
grad F = 2hB = 2|B|^2 kappa n + 2|B||B|' t, hence (grad F)'(0) = 2 kappa' n + 2 kappa (-kappa t + tau b) + 2|B|'' t.
Differentiating u.grad F in the directions e_y and e_x at 0: (d_y u).grad F + t.(Hess F) e_y = 2 u12 + 2 tau = 0 and
(d_x u).grad F + t.(Hess F) e_x = 2 u11 + 2 kappa' = 0 (t.(Hess F) v = v.(grad F)'). So tau = -u12 = g/2 - h and
kappa' = -u11 = 0.
(4) s1' = n.(d_z S) n + 2 n'.S n at 0, with n' = -kappa t + tau b = -e_z + tau e_y and S(0) e_x = (0, s, 0):
s1'(0) = d_z d_x u_x(0) + 2 tau s = -q - 2hs + (g - 2h) s = -q + (g - 4h) s.
(5) P' = -n.(d_z h) n - 2 n'.h n (the term with |B|' vanishes) = -chi_xxz(0) + 2 h_zx - 2 tau h_yx
= -chi_xxz(0) + 2 - (g - 2h) h. The x-derivative at 0 of the x-component of [u, B] = (u.grad)B - (B.grad)u gives
0 = (u21 h - 1 + chi_xxz) - (h u12 + 1 + d_x d_z u_x), so chi_xxz(0) = 2 + h (u12 - u21) - q - 2hs
= 2 + 2h^2 - gh - 4hs - q. Hence P'(0) = q + 4hs.  QED

Machine check: `x1_velocity_check.py` (sympy, exact): a general pair (chi of degree 3, u of degree 2) with second jet
of symmetric type and (h, g, s) symbolic, subject to the 21 equations of level <= 3 (8 free parameters left); P(l),
s1(l), kappa, tau from their definitions with the Frenet frame of the field line. All ten identities: OK.

Remarks. 1.1. (P + s1)' = g s is M32's Lemma 2 (e) at the crossing; the lemma adds the two components separately
(this is Astra's formula of the round-8 panel). 1.2. By M32's Lemma 2 (b), kappa' = -kappa s1 along the field line to
the order needed (the re-centred 3-jets of a jet of stage >= 4 satisfy the level <= 3 equations to O(l^2), M32 Lemma
5), so s1'(0) = -kappa''(0)/kappa(0): **q - (g - 4h) s is the relative second derivative kappa''/kappa of the axis
curvature at the crossing**; at s = 0 it is q (Fable's identification in the panel). 1.3. In M37's coordinates
(Lemma H: z = (P + s1) + i (T - tau), z' = 2 i (T - tau)(s1 + i s2), symmetric type = {Re z = 0, Im z' = 0}), with
T - tau = -g/2 at the crossing:

    d/dl (Re z, Im z') (0) = (P' + s1', 2 (T - tau) s1') (0) = g ( s , q - (g - 4h) s ).                        (1.1)

## 2. Theorem 2: what an extension to stage 10 forces at an invariant stage-9 jet (proved)

For an invariant y in N_9 over (h, g, s) put

    v(y) := ( q(y) + 4hs , -q(y) + (g - 4h) s ),

a function of the 3-jet of y (affine in its level-3 coefficients).

**Theorem 2.** Let y in N_9 be invariant and the stage-9 truncation of a jet J in N_10 (J need not be invariant).
Then v(y) lies in Pi(y).

Proof. M37's Proposition T (L = 9): there is xi in T_y N_9 whose second-jet part is the derivative at l = 0 of the
normalised second-jet invariants (P, T, u11, u12, u21)/kappa of J along its field line through 0. At a second jet of
symmetric type P = u11 = 0, kappa = 1, and by Lemma 1 kappa' = 0 and |B|' = 0, so the normalisations (dilation by
kappa, scaling by |B|) are stationary and the (P, u11)-components of that derivative are (P'(0), s1'(0)) = v(y)
(Lemma 1; the 3-jet of J is that of y). sigma acts linearly on the ambient space, preserves N_9 and fixes y, so it acts
on T_y N_9; xi^- := (xi - sigma xi)/2 lies in T_y N_9, is odd, and has the same (P, u11)-components as xi because P
and u11 are odd coordinates. So v(y) = (dP, du11)(xi^-) lies in Pi(y).  QED

(Proposition T rests on M32's Lemma 5, the re-centring lemma. In the model: Pi(y) is computed in the coordinates of
M32's parity-adapted model, which is an isomorphic description of N_9 up to the level-9 kernel coordinates; these
enter no stage-9 condition and do not change Pi.)

**Corollary 2.1.** Let y in N_9 be invariant over (h, g, s) with g != 0.
 (a) If s != 0 then v(y) != 0 (its components add up to g s). So if Pi(y) = 0, or only v(y) not in Pi(y), no stage-10
     jet truncates to y. (M32's Corollary 7 is the case Pi(y) inside {a + b = 0}.)
 (b) If s = 0 then v(y) = q(y) (1, -1). So if (1, -1) is not in Pi(y), in particular if Pi(y) = 0, a stage-10 jet
     truncating to y exists only if q(y) = 0.

## 3. The reduced statement (R) and what it implies (proved implications)

For (h, g, s) with g != 0 define, over a field k (k = R is what Theorem 1 of `rounds/R8/STATUS.md` needs; k = C or
the algebraic closure of F_p is what Groebner computations test; (R) over C implies (R) over R):

 **(R_A)(h, g, s):** every invariant y in N_9(k) over (h, g, s) with v(y) != 0 has v(y) not in Pi(y).
 **(R_B)(h, g):** every invariant y in N_9(k) over (h, g, 0) with q(y) = 0 has r(y) = 0.

**Theorem 3.** (a) If (R_A)(h, g, s) holds for some s != 0, then there is no invariant stage-10 jet over (h, g, s);
so (R_A)(h, g, s) for all s != 0 gives (AX)(i) at (h, g).
(b) If (R_A)(h, g, 0) and (R_B)(h, g) hold, then every invariant stage-10 jet over (h, g, 0) has u_0''(0) = 0:
(AX)(ii-a) at (h, g).
Only these directions are proved: (R) is a statement about stage-9 jets and is NOT equivalent to (AX).

Proof. (a) Corollary 2.1 (a). (b) Let J be an invariant stage-10 jet over (h, g, 0) and y its truncation. If
q(y) != 0 then v(y) = q (1, -1) != 0 and v(y) in Pi(y) by Theorem 2, against (R_A). So q(y) = 0, then r(y) = 0 by
(R_B), and the x-component of u_0'' vanishes by parity.  QED

Sufficient conditions, in decreasing strength:
 (TR)  every invariant y over (h, g, s) with v(y) != 0 is transversally rigid (rank M = rank C + 2);
 (det) M32's form: a fixed maximal minor of the reduced M does not vanish at these y;
 (R_A) itself: rank [C | c_P v_P + c_u v_u] = rank C + 1 (Astra's augmented minors; Proposition T at jets where M is
       singular).

**One mechanism.** By (1.1), v(y) = 0 iff the lift (z, z') of the axis to the tangent bundle of the hyperbolic plane
is tangent at the crossing to the symmetric type {Re z = 0, Im z' = 0}; Pi(y) = 0 says that every tangent vector of
the stage-9 scheme at y is tangent to the symmetric type. So where the invariant stage-9 jets are transversally rigid,
stage 10 forces

    g s = 0   and   g kappa''/kappa = g (q - (g - 4h) s) = 0   at the crossing,

which is (AX)(i) together with the nr2-half of (AX)(ii-a): the two components of ONE vector. The ni2-half (r = 0) is
not produced by re-centring along the axis; it is the stage-9 statement (R_B), of the type of (ii-b).

## 4. Case table (KNOWLEDGE K33)

Invariant stage-9 jets y over (h, g, s), g != 0 (g = 0 is outside (AX)):

| Configuration | v(y) | Covered by | Where the mechanism is silent |
|---|---|---|---|
| s != 0 | != 0 (sum g s) | (R_A)(h, g, s) | jets with v(y) in Pi(y): needs rank M <= rank C + 1 |
| s = 0, q != 0 (chart A) | q (1, -1) != 0 | (R_A)(h, g, 0) | jets with (1, -1) in Pi(y) |
| s = 0, q = 0, r != 0 (chart B) | 0 | (R_B)(h, g): no such jet | every such jet (the set E_q): stage 10 itself is needed |
| s = 0, q = 0, r = 0 | 0 | nothing to prove: the conclusion of (ii-a) holds | - |

Directions: stage 10 => v in Pi (Theorem 2); not conversely (KNOWLEDGE K28: re-centring along e_z sees only the
stage-10 conditions of the monomials with z-exponent >= 1, and Pi uses only the second-jet part of the re-centring
vector). (R) => (AX)(i), (ii-a) (Theorem 3); not conversely: (R) can fail where (AX) holds (result.md Sec. 4: (R_B)
fails at 336 values of h0 on the line g0 = 6, where stage 10 holds).
The hypotheses on the known real jets: result.md Sec. 6.

## 5. Where the mechanism must be expected to fail (heuristic count; the computed facts are in result.md)

The invariant stage-9 jets with v != 0 form a finite cover of the parameter space (536 sheets for s != 0, 338
non-symmetric sheets for s = 0). On it:
 - rank M < rank C + 2 (det M = 0) is ONE condition: the set E_det of parameters is a surface in (h, g, s)-space for
   (i) and a curve in the (h, g)-plane for (ii-a); a line meets it in finitely many points;
 - v in Pi (the failure of (R_A)) is TWO conditions: a curve for (i), isolated points for (ii-a); a general line
   misses it;
 - q = 0 on a non-symmetric sheet (the failure of (R_B)) is ONE condition: a curve E_q in the (h, g)-plane.
So (R) cannot be expected for all parameters: for (ii-a) it should fail exactly on the curve E_q and at isolated
points, for (i) on a curve. (Each of the three failures was then found by computation: result.md Sec. 4, 5.)
Prescribing more components of the re-centring vector does not give an intermediate test: the true vector r(y)
satisfies the rows of stages <= 8 automatically (M32's Lemma 5 for the stage-9 jet y), its components along the odd
kernel coordinates of levels 3..7 are functions of y and those of level 8 are affine in the level-9 coordinates of
the extension, so "M r = 0 with all known components" is the part of the stage-10 conditions that re-centring along
e_z sees (K28), not a statement lighter than stage 10. What the mechanism does give for all parameters is a REDUCTION of the support: a
stage-10 counterexample to (AX)(i) lies over the curve {v in Pi}; one to (AX)(ii-a) lies over E_q or over finitely
many further points.

## 6. Not proved here

- (R_A), (R_B), (TR) for any open set of parameters (computed on slices, lines and F_p-points only: result.md).
- That the engine's coordinates describe N_9 (the model of M16/M21/M32, refereed with M32; validated at random points
  by `Model.validate`).
- The identification r = -2 ni2 beyond the prior-art check; nothing here depends on it ((R_B) is stated with r).
