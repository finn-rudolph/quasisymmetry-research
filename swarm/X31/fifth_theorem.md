# Fifth-order exclusion of the nonconstant zero-quadrupole class

Evidence: exact rational polynomial algebra, including a rational Bezout identity
verified by multiplication in Singular. This is a statement about finite formal
near-axis expansions, not about convergence to a field.

## Statement

**Theorem F.** Use X28's formal Boozer hierarchy, with arclength parameter `s`,
`B0=eta=1`, `psi=r^2/2`, nonzero real `nu`, and the phi-independent particular
branch of beta, including its continuation to radial degree four. Let an axis
arc have

    kappa^2 = A + sqrt(A^2-1) cos(2 nu (s-s0)),
    tau = I2 - nu/kappa^2,
    sigma = kappa'/(nu kappa),

where `A>1` and `I2` is any real constant. No choice of the strength, pressure,
current, or transform coefficients completes physical quasisymmetry through
fifth order (the formal P6 problem) along that arc. Consequently no closed
nonconstant member of this class passes fifth order on this beta branch.

The excluded class is exactly M23's nonconstant zero-quadrupole class. Circles
and helices (`A=1`) and other resonant homogeneous beta branches are outside
the statement. No obstruction to all third-order MHS families is asserted.

## Proof

All rational coefficient calculations below are reproducible using the files
listed at the end. Files containing polynomial dictionaries or Singular input
are explicit parts of the algebraic certificate.

### 1. Independent Laurent coefficients

Put `k=kappa`, `l=1/k`, `h=kappa'`. Along the class,

    h^2 = nu^2 (2A-k^2-k^-2),
    k' = h,  h' = -nu^2 k + nu^2 k^-3.

Every reconstructed coefficient is therefore a Laurent polynomial in `k`, at
most linear in `h`. Its coefficients must vanish separately if it vanishes on
an axis interval. To see this, an identity `p(k)+h q(k)=0` with `q` nonzero
would make `h` rational in `k`. Its square is
`-nu^2 (k^4-2A k^2+1)/k^2`, which is not a rational square: the four roots of
the numerator are distinct for `A>1`. Since `k` is nonconstant on every open
axis interval, rational identities along the interval are identities in `k`.
Thus `p=q=0`. This also handles intervals that contain a turning point by
restricting to a smaller interval first.

The fifth-level axis conditions are the Laurent coefficients of `c2,c3,c4,Q5`,
where the terminal residual after eliminating the free binormal coefficient is

    q [ Q5/(4 nu) u^4 + c2 u^2 v^2 + c3 u v^3 + c4 v^4 ],
    q=u^2+v^2.

This follows from X28's pressure terminal identity and scalar free-coefficient
elimination. `fifth_direct_audit.py` checks this identity independently from
the coordinate-map output: it computes all derivatives in a separate rational
polynomial ring, solves E1 for the degree-six tangential coordinate, and checks
E2 degree six directly. It does not call the engine's differential or terminal
methods when doing that calculation.

### 2. Lower-order constants and gauge

M23 Theorem 6 gives the necessary and sufficient third-order constants. Its
free `c03=c21` is a flux-angle gauge and may be set to zero. Indeed a
flux-dependent shift of the poloidal angle beginning at order `r^2` changes
the sine first harmonic at degree three by an arbitrary constant. A simultaneous
flux-dependent toroidal shift restores the chosen zero means of beta (the
coefficient of that shift is `G`, with `G0=1`). These shifts preserve Boozer
coordinates, flux profiles, and the phi-independent particular branch. They
change higher free strength coefficients but do not restrict them. We therefore
choose `c03=c21=0`; the fourth-order odd equations give `e31=e13=0`.

Write the remaining fourth-order unknowns as `(e40,e22,e04,pp2)`. The five
equations indexed

    (Q4,0,0), (Q4,2,0), (c2,0,0), (c2,2,0), (c3,1,1)

are affine in those four unknowns. The first four coefficient rows have
determinant

    70778880 A^5 nu^5.

This is nonzero on the stated class. Their exact solution is stored in
`runs/fifth_sol4.json`; its denominators divide numerical multiples of
`A^2 nu` or `A`. The complete fourth-order system requires M23's two
polynomials `F4=D4=0`. Their explicit expanded forms are the first two
generators, after the change of variables below, in `fifth_certificate.sing`.

`fifth_lower_audit.py` independently rebuilds levels two through four and checks
the actual substitutions: all 3 and 14 lower rows vanish exactly, while the
41 fourth-order rows reduce to 3 nonzero multiples of `F4` or `D4`. This checks
the imported lower-order formulas against the recurrence itself.

If `I2=0`, then

    F4 = -nu [2 nu^2 (A^2-1)+3A],

which cannot vanish for real `A>1` and `nu!=0`. Hence any fifth-order solution
would have `I2!=0`.

### 3. Four additional necessary fifth-order conditions

After substituting those exact third- and fourth-order constants, the 82
Laurent rows reduce to 27 nonzero rows. Most constant-free rows are multiples
of `F4` or `D4`. Two new necessary conditions come from the coefficients
`(Q5,-4,0)` and `(Q5,-2,0)`; call their numerator equations `H0=J0=0`.

The seven rows containing the remaining even fifth-order constants are indexed
in this order:

    (c2,0,0), (c2,2,0), (c3,1,1), (c4,0,0),
    (c4,2,0), (Q5,0,0), (Q5,2,0).

For the unknown column vector `(g50,g32,g14,j4,I6)`, the coefficient matrix is

    [ 0,       4A nu,    -4A nu,   2A,          -2 ]
    [ 10nu,    -4nu,       2nu,     0,           0 ]
    [ 0,       -8/3,       8/3,    -4/(3nu),     0 ]
    [ 0,        0,         2A nu,   5A/3,       -1 ]
    [ 0,        nu/3,     -4nu/3,  -2/3,         0 ]
    [ -40A nu^2/3, 8A nu^2/3, 0, -4A nu/3, -4nu ]
    [ 0,       -4nu^2,      0,     16nu/3,       0 ].

It has rank five for the class. Two left-kernel vectors are

    l1=(-1/(4A), 0, -nu/4, 1/(2A), 1, 0, 0),
    l2=(-2nu, 4A nu/3, -4A nu^2, 0, 0, 1, 0).

Multiplication of the full affine equations by these vectors gives two further
necessary equations `K0=L0=0`. We do not need the odd fifth-order equations,
so no assumption on their free gauge is used in this exclusion.

The raw affine rows, the two left-kernel vectors, and the resulting rational
compatibilities are saved in `runs/fifth_model.json` and
`runs/fifth_complete.json`. `fifth_complete.py` derives them by exact arithmetic;
it does not use sampled parameter values.

### 4. Exact inconsistency

Make the invertible change on our real domain

    x=I2^2 > 0,       r=nu/I2 != 0.

The use of the letter `r` here is local to the algebraic certificate; it is
the ratio `nu/I2`, not the radial variable in the preceding expansion.
All numerator equations have a definite parity under `(I2,nu)->(-I2,-nu)`.
Divide any common odd factor `I2`, substitute `nu=r I2`, and replace even
powers of `I2` by powers of `x`. This gives rational polynomials in `(A,x,r)`.
Clearing denominators is legitimate because only powers of the already
nonzero `A` and `nu` occur. Rational numerical factors are also removed.

`fifth_reduce.py` reduces the transformed `H0,J0` by ordinary multivariate
division by `(F,D)`. `fifth_complete.py` similarly reduces the two left-kernel
compatibilities by the preceding generators. Each replacement differs from its
original polynomial by an explicitly computed polynomial combination of earlier
ones; therefore every hypothetical solution still annihilates the resulting
six polynomials `F,D,H,J,K,L`. Their explicit expressions are the six first
generators of the ideal `I` in `fifth_certificate.sing`.

Adjoin the saturation equation

    sat A x r (A^2-1) - 1 = 0.

It is valid at every point of the proposed real solution set. In the polynomial
ring `Q[sat,A,x,r]`, the seven generators have the identity

    sum_(j=1)^7 T_j I_j = 1.

`fifth_certificate.sing` constructs the rational polynomials `T_j` with
`lift(I,ideal(1))` and verifies the displayed identity by exact multiplication.
The recorded run returns `1`; the compact rerunnable driver prints
`EXACT_Q_BEZOUT_PASS`. Thus these seven polynomial equations have no simultaneous
solution even over an algebraic closure of Q. In particular no real parameter
point in our domain can satisfy the fifth-order hierarchy. This proves the
theorem. QED.

The fully expanded multiplier list was about 90 MB and was not retained: the
lane protocol limits saved files to 2 MB. The short certificate driver retains
the explicit generators and constructs and verifies the identity in memory.
The argument uses exact characteristic-zero multiplication, not inference from
a modular computation. A separate mod-32003 unit computation is only a check.

## Reproduction and files

From the repository root, Python must use `swarm/sw run X31`:

1. `fifth_build.py` constructs the generic level-five engine model and performs
   the exact lower-order substitution (`runs/fifth_build.txt`, about 32 s).
2. `fifth_inspect.py`, `fifth_reduce.py`, `fifth_complete.py` factor and eliminate
   the scalar constants, producing the explicit generators.
3. `fifth_certificate.sing` constructs and multiplies the Q Bezout identity;
   run Singular pinned to cores 6-11, with a bounded timeout and <=4 GB memory.
   The wrapper `fifth_certificate_check.py` also checks that the seven exported
   generators agree exactly with the elimination model, then runs the in-memory
   certificate; invoke it through `swarm/sw run X31`.
4. `fifth_direct_audit.py` independently checks the E2 degree-six identity at
   exact rational profile coefficients in a separate polynomial ring.

`fifth_scale.py` is an unused exploratory reduction. It shows that the two
constant-free fifth-order equations alone leave finitely many complex candidates;
the two affine compatibility conditions are essential to the displayed proof.
