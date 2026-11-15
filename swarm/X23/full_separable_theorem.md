# Full strain-space exclusion for every separable vacuum profile

Evidence: **LEMMA, exact characteristic-zero certificate and written proof**.
The determinant polynomials are not reconstructed in their enormous
integer coefficient form. Their exact rational gcd is established by
modular polynomial arithmetic, a certified characteristic-zero degree
bound, and exact rational ranks over Q(i). The conclusion concerns the
unrestricted analytic/formal space V(B), including nonzero angular and
generalized angular modes.

## 1. Result and normalization

For every real d, put

    chi=phi+z^2-R^2/2+d log R, B=grad chi, K=partial_phi,
    V(B)={v: div v=0, (sym grad v)B=0}.

Then every local analytic or formal member of V(B), at any center with
R>0, is an affine Euclidean Killing field. Thus the full space has
dimension six, with no exceptional mode in any angular sector.

`vacuum_profiles.md`, Section 1, proves that every additively separable
axisymmetric harmonic potential

    chi=C phi+g(R)+h(z)

having a point in U reduces to this one-parameter family by an axial
translation, positive spatial dilation, nonzero constant field scaling
and possibly angular reflection. These operations preserve V(B) and
Killing fields. Consequently the theorem excludes ALL separable
axisymmetric vacuum exceptions in the mission's regular class. It
strengthens that file's invariant-sector theorem to the unrestricted
strain space. No claim about arbitrary nonseparable profiles is made.

## 2. Two finite matrix pencils

Use the stage-nine full normalized-vacuum system of X15/M16. It has
594 unknowns and 645 equations in harmonic-potential Taylor coordinates.
At the two spatial centers

    c1=(R,phi,z)=(1,0,1), c2=(2,0,1),

the seed is affine in d. The full Jacobian is therefore a pencil
`J_j(d)=J_j(0)+d J_j'(0)`. `full_separable_pencil.py` constructs this
pencil directly over Q using X12's independent factorial equation
assembly. The local series for log R and phi come from the real and
imaginary parts of

    log(1+(x+i y)/R0)
      = sum_(n=1)^9 (-1)^(n+1)(x+i y)^n/(n R0^n).

The quadratic potential and centered Killing field are added exactly.
All coefficients of the seed residual, through degree two in d, vanish
over Q. This is also clear from harmonicity and rotation invariance,
but the exact residual check guards the assembly.

Each row is multiplied by a nonzero integer independent of d, clearing
all denominators. At d=0 the program selects a nonsingular 553-by-553
submatrix, writing its integer pencil as

    A_j(d)=M_j+d N_j, P_j(d)=det A_j(d) in Z[d].

The complete row/column lists are in
`runs/full_separable_profile_1_1.json` and
`runs/full_separable_profile_2_1.json`. This specifies the two integer
polynomials without printing their large integer coefficients. Their
constant terms are nonzero modulo 40009, hence nonzero over Q.

## 3. Exact finite-field determinant polynomials

The prime used is p=40009. Direct determinant evaluations followed by
finite-difference interpolation give

    deg(P1 mod p)=277,
    deg(P2 mod p)=279,
    gcd_Fp[d](P1 mod p,P2 mod p)=(d^2+1)^2.       (1)

All coefficients of these two reduced polynomials are saved in the
two profile JSON files. The first interpolation uses 321 distinct
points, and the second uses 322. Both are enough: exact rational
row reduction gives

    rank_Q N1=rank_Q N2=316,

so each determinant polynomial has degree at most 316. Indeed a
determinant term selecting more than rank(N_j) columns from N_j
vanishes. The originally computed assignment bound is unnecessary
to the proof; the exact rational rank supplies the certified bound.
Three further parameter values, -1,577,39992, independently reproduce
each interpolated polynomial by fresh determinant evaluations.

These checks are recorded in `runs/full_separable_check.json`.
The same short check independently compares the full pencil against
M16's derivative assembly at d=0,1,7,13403; all entries agree after
the recorded row scaling, and all seed residuals vanish.

## 4. The first polynomial preserves its degree modulo p

To turn (1) into a characteristic-zero gcd upper bound, it is essential
to control possible loss of degree modulo p. Exact rational arithmetic
forms

    T=M1^(-1) N1.

The ranks of its powers, over Q, are

| Power | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Rank | 316 | 297 | 287 | 281 | 279 | 278 | 277 | 277 |

They are reproduced by `full_separable_degree.py --powers 9`, which
uses exact rational matrix solution and row reduction. The data and
run transcript are `runs/full_separable_degree_1_1.{json,txt}`.

For any square matrix T over characteristic zero,

    deg det(Id+dT) <= rank T^k

for every positive k. To see this, pass to an algebraic closure and
decompose into the zero generalized eigenspace and the direct sum of
nonzero generalized eigenspaces. The latter sum has dimension equal
to the degree of det(Id+dT), and T^k is invertible on it. Its dimension
is therefore at most the rank of T^k. Apply this with k=7 to obtain

    deg_Q P1<=277.

Its reduction has degree 277 by (1), so its true degree is exactly
277 and its leading coefficient is not divisible by p.

Let H be the primitive integer polynomial representing gcd_Q[d](P1,P2).
Gauss's lemma says H divides both integer polynomials. Because P1's
leading coefficient survives reduction, so does H's, and therefore
`deg(H mod p)=deg H`. Reducing the divisibilities and using (1) gives

    deg H <= 4.                                  (2)

Only P1 needs degree preservation; P2 may lose degree without affecting
this argument.

## 5. Exact common divisor over Q

For each j, exact rational row reduction of the realification

    [[M_j, -N_j], [N_j, M_j]]

gives rank 1102. This 1106-by-1106 matrix is the Q-linear form of
`M_j+iN_j`, so the latter has rank 551 over Q(i). The values are in
`runs/full_separable_complex.json`, reproduced by
`full_separable_complex.py --exact`.

Hence the determinant P_j has a root of multiplicity at least two at
d=i. One direct justification is determinant multilinearity: in
`A_j(i)+(d-i)N_j`, a term using fewer than two columns from the
second summand retains at least 552 columns from a rank-551 matrix,
and vanishes. Conjugation gives the same multiplicity at d=-i.
Consequently

    (d^2+1)^2 divides P_j in Q[d] for j=1,2.

Combining this degree-four lower bound with (2) proves the exact identity

    gcd_Q[d](P1,P2)=(d^2+1)^2                    (3)

up to a nonzero constant. The right side has no real zero. Therefore
for EVERY real d, at least one of the two specified 553-minors is
nonzero at its specified spatial center. This is a uniform parameter
certificate, not a numerical parameter scan.

The nonreal roots in (3) are features of these chosen minors: the full
Jacobian has rank 553 modulo p even at d=13403, one square root of -1
modulo p. No complex exceptional-profile claim follows from (3).

## 6. From the finite certificate to actual analytic/formal modes

Fix any real d. The preceding section supplies a spatial center where
one 553-minor is nonzero. That center itself could lie outside U.
Nevertheless, the same minor remains nonzero on a spatial neighborhood.
The exact invariants are, with k=d^2+1,

    G=-2R^2+2d+2k/R^2-2dk/R^4+16z^2,
    W=32z[-3R^6+kR^2+2dk]/R^6.

Neither is identically zero for any fixed real d, so U is dense open
in the connected domain R>0. Perturb the spatial center within the
minor-nonzero neighborhood to reach U. X15's symmetric-tail family
then gives the rank upper bound 553, matching the nonzero minor, and
its tangent kernel has zero low variation strain.

The propagation lemma in `multipole_audit.md`, Sections 2-4 (also
`multipole_theorem.md`), now applies to this fixed analytic profile.
Briefly, choose a nonzero minor Delta at that U center. For each strain
row q, adjugate elimination gives a global analytic identity

    Delta q = C J.

It first holds near the regular center and then throughout R>0 by the
analytic identity theorem. Every analytic/formal v in V(B) has a local
full linearized lift: B.v is harmonic; integrate Kf=-B.v and correct
its invariant Laplacian by an invariant local Poisson solution.
Substitution gives `Delta S_v=0` as a formal identity at any target
center. The analytic function Delta is not identically zero, so its
Taylor series there is a nonzero divisor, even if its constant term
vanishes. Thus S_v=0, proving the claimed full strain-space result.

This last step is why finite-jet tails cannot invalidate the theorem:
an arbitrary finite-stage kernel vector has not been assumed to extend.
The conclusion is about all-order formal and analytic fields. It does
not itself prove an ambient nonlinear neighborhood theorem at every
singular center, or classify nonsymmetric nonlinear solutions elsewhere.

## 7. Reproduction and status

All Python invocations must use `swarm/sw run X23`. The calculations
were individually capped at 180 seconds and completed in under 20
seconds each. No process remains active. A complete reproduction uses:

    full_separable_profile.py --rational-rank
    full_separable_profile.py --R0 2 --z0 1
    full_separable_degree.py --powers 9
    full_separable_complex.py --exact
    full_separable_gcd.py
    full_separable_check.py

Every script and artifact is confined to swarm/X23. The code uses exact
Q arithmetic or explicitly specified finite-field arithmetic throughout.
No floating-point rank, optimized numerical solution, or unproved
finite-jet-to-field extension enters the result.
