# X30 theorem index (work in progress)

All statements concern finite formal near-axis P5 coefficients and their
axis-amplitude expansion. They neither construct a convergent field nor
prove universal quasisymmetric nonexistence. This file is updated as
certificates finish; an unfinished solver is not a theorem.

## A. Pure torsion first variation, eta=+/-1

**Proved.** In the unit circular, stellarator-symmetric base with B0=1,
psi=r^2/2, sigma0=0, eta=+/-1 and real nu!=0, no nonzero pure mode2
torsion first variation with zero curvature first variation extends the
formal P5 equations to second order in amplitude on the phi-independent
particular beta branch through radial degree3. Arbitrary second-order
axis corrections and scalar-profile variations are allowed.

The beta branch is forced if m*nu is not an integer for m=1,2,3; additional
resonant homogeneous beta coefficients are outside the assertion.

Complete proof: `scope_torsion_theorem.md`. It solves every first-order
datum rationally, then displays two incompatible augmented minors of
degrees5 and6 in nu^2. An explicit degree-preserving mod101 Bezout identity
proves their characteristic-zero coprimality. `scope_torsion_audit.py`
independently verifies all first equations, all quadratic entries, the
two determinants and that identity. No floating-point evidence is used.

## B. Gauge, finite Fourier support, and moving resonances

**Proved elementary scope lemmas.** Eta's sign is removed by shifting
theta by pi. Its magnitude fixes physical first-section elongation at
the normalized circular axis, so this does not extend eta=1 to all eta.
At an axisymmetric base, a first variation of Fourier support |m|<=n
contributes to the quadratic mode2n only through its top mode n. Thus
a pure-mode exclusion extends to such finite-band variations if the
top curvature/torsion pair is nonzero and satisfies the same symmetry
and beta hypotheses. No statement about arbitrary infinite Fourier
tails is implied.

For a continuous parameter family whose nonresonant parameter values
are dense, periodic homogeneous beta coefficients vanish by continuity;
this can force the particular branch even at a resonant base value.
Families pinned to a resonance require separate analysis.

Complete proofs and qualifications: `scope_audit.md`.

## C. Exact all-eta rescaling and linear exceptional sets

The invertible real rescaling for eta*nu!=0 uses

    y=eta^4>0, x=nu^2>0, w=eta^2*z/nu,
    P=eta^2*p, b2*=eta^2*c2*, b3*=eta^3*c3*, b4*=eta^4*c4*,
    iota2=eta^2*nu*J, I4=nu*K, P2=eta^4*Q, t2=nu*T/eta^2.

With U=eta*u,V=eta*v and binormal component Ytilde=eta^2*Y,
the scalar product is diag(1,1/y,1) and the coordinate Jacobian is
unchanged. The terminal residual at physical level n is transformed by
the nonzero coefficient factor eta^(-n-1). Complete derivation:
`audit_normalized.md` and `scope_audit.md`.

The first-variation system is exactly generated in `eta_generate.py`
and normalized in `scope_normalize_raw.py`. All eta=-1 coefficients
match X28 exactly (`eta_validate.py`), and the independent direct scaled
recurrence agrees symbolically through level4 (all17 first-variation and
all34 eta=-1 retained quadratic coefficients). No sampling of eta
is substituted for symbolic identities.

On x*y!=0, the order2 block in (c20,c2c) is invertible except w=2y-1;
the order3 block in (c31,c33,J,K) is invertible except w=2y-2. The five
maximal minors of the order4 block in (c40,c42,c44,Q) vanish together
exactly at (y,w)=(3,2). These are exact determinant identities in
`normalized_pivots.py`, with the full matrices and factorizations in
`runs/normalized_pivots.json`. This is a classification of these linear
block ranks, not a solution of the nonlinear compatibility equations.

## D. The new high-profile rank-drop case is excluded

**Proved.** On the same stellarator-symmetric, pure-mode2, particular-beta
branch, the case y=eta^4=3,w=eta^2*z/nu=2 admits no quadratic extension
for any real nu!=0. The order4 block has rank3; its two remaining
conditions give a degree12 polynomial in x=nu^2. Exactly two roots are
positive. The first three quadratic equations have an augmented minor
coprime to that branch polynomial, so both real branches are obstructed.
The free high-profile direction cannot enter those three lower equations.

Complete proof and exact certificate: `scope_rankdrop_theorem.md`,
`scope_rankdrop_quadratic.py`, and `runs/scope_rankdrop_quadratic.json`.

## Pending central questions

The eta=-1 generic ideal still needs a characteristic-zero certificate.
The all-eta quadratic system and its real zero set remain undecided.
Other modes, asymmetric bases, and additional resonant beta branches
are not excluded by the preceding results.
