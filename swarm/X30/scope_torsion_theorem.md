# Pure torsion first variation at eta=+/-1 is obstructed

Evidence level: **LEMMA, exact rational proof with a small finite-field
coprimality certificate**. The finite-field calculation proves a
characteristic-zero statement because both univariate degrees are
preserved. It is not a numerical rank test.

Use X28's formal near-axis P5 system with B0=1, psi=r^2/2, unit circular
base (g=kappa0=1), sigma0=0, stellarator symmetry, eta=-1 and any real
nu!=0. Use the phi-independent particular beta branch through radial
degree3. It is forced if m nu is not an integer for m=1,2,3; the
additional resonant homogeneous beta branches are outside this result.
The first axis variation is pure toroidal mode2, with zero curvature
variation and nonzero torsion variation. Rescale its amplitude to write

    kappa=1+epsilon^2 k2 cos(4phi)+...,
    tau=epsilon cos(2phi)+epsilon^2 t2 cos(4phi)+... .

The dots permit arbitrary other second-order modes and all scalar
profile variations. **There is no second-order axis-amplitude extension
of the formal P5 equations with this first variation.** The assertion
also holds at eta=+1 by the angle-shift lemma in `scope_audit.md`.
It concerns finite formal coefficients, not convergent spatial fields.

## 1. Exact extraction of the omitted projective chart

The X28 raw first-order equations use curvature amplitude1 and torsion
amplitude z. Before solving for any scalar data their first-harmonic
coefficients are affine in z. The constant part is the linear response
to the curvature variation and the z coefficient is the linear response
to torsion. Thus the torsion-only chart is obtained by retaining the
same five base equations and replacing each of the six first-harmonic
equations by its z coefficient. No division by z or infinite-parameter
limit is involved.

Similarly, every doubled-harmonic quadratic equation before lower-data
elimination has the form

    A k2+B t2+C0+C1 z+C2 z^2.

The desired torsion-only equation is exactly A k2+B t2+C2=0. The generator
`scope_torsion_only.py` verifies this monomial support for every raw
coefficient. The independent audit instead differentiates the source
coefficient twice in z and once in k2,t2 to recover the same eighteen
augmented-matrix entries. These operations are the ordinary first and
second derivatives of the proved formal hierarchy at the circle.

The raw source files, read without modification, are
`swarm/X28/runs/circular_parametric_nuP_e1_n4.json` and its e2 counterpart.
The recurrence and scalar beta sources are proved in X28's
`higher_order_reduction.md` and `pressure_terminal.md`.

## 2. Every possible first-order branch

The two order2 equations uniquely give

    b20=-(2P nu^2+2P+2nu^4-5nu^2)/(4nu^2),
    b2c=(2P-nu^2)/(12nu^2).

The order3 coefficient matrix in (b31,b33,j,I4), in the source row order,
is

    [-2nu,  0,     1,       -1],
    [   0,  0,     0,        0],
    [ 2nu,  0,     1,       -1],
    [  -2, -6,  1/(2nu),     0].

The second row has right side -(3P-3nu^2+2)/4. The other three rows have
the nonzero minor -24nu in columns (b31,b33,j). Therefore the exact
compatibility and all solutions are

    P=nu^2-2/3,
    b20=-nu^2+13/12+1/(3nu^2),
    b2c=1/12-1/(9nu^2),
    b31=(243nu^6-477nu^4-96nu^2-44)/(648nu^4),
    b33=I4/(12nu)+(-27nu^4+68nu^2-38)/(144nu^2),
    j=I4+(81nu^6-90nu^4-6nu^2-8)/(108nu^3).

After this substitution the five order4 equations are linear in
(b40,b42,b44,P2,I4), with determinant

    -57344 nu^2/625.

It never vanishes for nu!=0. All remaining data are unique rational
functions of nu; in particular

    I4=(-63nu^6+108nu^4+129nu^2-14)/(126nu^3).

The complete rational formulas are in the `substitutions` object of
`runs/scope_torsion_only.json`, which fixes their exact coefficients
without approximation. Their only denominators are nonzero rational
constants times powers of nu. `scope_torsion_only.py` explicitly solves
the two linear systems, prints their matrices/determinant, and substitutes
the resulting formulas into all eleven original equations, giving zero
identically. `scope_torsion_audit.py` independently rebuilds the original
first-harmonic chart by differentiation and verifies every equation.
Thus the formulas describe every finite first-order branch, with no
exceptional nonzero-nu divisor or omitted scalar freedom.

## 3. Incompatible quadratic minors

Insert these necessary lower data into the six torsion-only mode4
equations and form their six-by-three augmented matrix in (k2,t2,1).
Number rows0 through5 in the source order: physical order2 coefficient u,
physical order3 coefficients v^2 and u^2, then physical order4
coefficients v^3,u v^2,u^3. The first two relevant determinants are

    det(rows0,1,2)=A(nu^2)/(3024nu^4),
    det(rows0,1,3)=B(nu^2)/(158760nu^3),

where

    A(x)=28917x^5-350784x^4+942888x^3-742428x^2+41528x-34048,
    B(x)=1076922x^6-9121329x^5-6418965x^4+34687302x^3
         +5539504x^2-28016864x-1204224.

All eighteen matrix entries are stored as exact rational expressions in
`runs/scope_torsion_only.json`. The independent audit rederives them from
the raw quadratic source by differentiation, then expands each of the
two determinants by its six signed products, reproducing the displayed
expressions exactly.

A and B have no common root over C. A compact certificate is their
degree-preserving reduction modulo101. In ascending coefficient order,

    a=[90,17,23,53,90,31],
    b=[100,31,58,64,90,82,60],
    U=[49,70,55,13,19,11],
    V=[66,89,17,65,97].

Direct polynomial multiplication gives U*a+V*b=1 modulo101. The leading
coefficients31 and60 are nonzero, so both degrees5 and6 are preserved.
Equivalently their integer Sylvester resultant is nonzero modulo101,
hence nonzero over Z. Therefore A and B are coprime in Q[x] and have no
common complex root. The audit checks the identity both with polynomial
arithmetic and independent plain-integer convolution; the certificate is
also saved in `runs/scope_torsion_bezout.json`.

If a quadratic extension existed, both augmented minors would vanish.
Their denominators are nonzero at nu!=0, forcing A(nu^2)=B(nu^2)=0,
contrary to coprimality. At least one augmented minor is nonzero, so the
augmented rank is at least3 while there are only two geometry unknowns.
This proves the theorem. No assumption on the rank of the two geometry
columns is required. QED.

## 4. Scope and reproduction

Together with a proved exclusion of the curvature-nonzero chart, this
lemma removes the missing projective first-mode direction: every
nonzero stellarator-symmetric mode2 curvature/torsion pair has either
nonzero curvature or is in this torsion-only chart. The highest-mode
lemma of `scope_audit.md` then extends these exclusions to finite first
Fourier support at most2 whose top mode2 pair is nonzero. It does not
exclude all possible eta, higher modes, asymmetric bases, resonant beta
additions, or a first variation supported only in modes0/1.

Reproduce only through the assigned lane runner:

    SW_TIMEOUT=20 swarm/sw run X30 swarm/X30/scope_torsion_only.py
    SW_TIMEOUT=20 swarm/sw run X30 swarm/X30/scope_torsion_audit.py

Both runs completed in a few seconds. Their logs are
`runs/scope_torsion_only.txt` and `runs/scope_torsion_audit.txt`.
