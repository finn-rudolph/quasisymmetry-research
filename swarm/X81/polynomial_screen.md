# The two remaining parameter charts of X26's polynomial equilibria

The geometric-axis calculation in cylinder_screen.md covers every angular sector when dΔ≠0. This calculation tests both complementary loci at the circular magnetic axis. It uses exact polynomial ideal membership over Q on five charts and modular membership on all eight. The characteristic-zero exclusion on the other three charts remains a two-prime CLAIM.

Write q=R², B=c+d−12e, and use X26's flux

    psi=(q−1)² +(c q+d) z² + e(q³−12q²z²+8qz⁴−3q+2).
    I²=A−4d psi,       P'=−(8+2c),       Delta=A−4d(1+2e).

Set the circular axis at R=1 and take the positive I sheet. The other sign is related by reflection and a flux convention. The class-T conditions give A>0, B≠0, c≠−4 and a definite Hessian. Put

    b=s_zz(1,0)=2B/sqrt(A),  W=s/b,  g=b²,  ell=W_RR(1,0)=4(1+3e)/B,
    D=d/B,  E=e/B,  C=c/B=1−D+12E,  P=1/B=(ell−12E)/4.

With v=psi/(2B), direct integration of ds=dpsi/I gives

    W=2v/(1+sqrt(1−2Dg v)).
    2v=(q−1)²[P+(q+2)E]+z²(qC+D−12Eq²)+8Eq z⁴.

This formula includes D=0. The quadratic term at the magnetic axis is (ell (R−1)²+z²)/2. The loci to test are D=0 and gD(ell−4E)=4. The latter follows from Delta=0 and A=4B²/g.

Write u0=S_RR and w0=S_Rz at the magnetic axis. A nonzero eigenstrain has at least one nonzero entry here by axis_compatibility.md. The same test includes Jordan displacements since a Killing source has zero strain. Use the projective chart u0=1 with t=w0 or the chart u0=0,w0=1. Write l=lambda/b. For l≠0 replace l² by L and lt by h. Each nonzero residual is homogeneous in parity under the simultaneous sign change of l,t. polynomial_strain.py checks this monomial by monomial and removes a power of l only on the nonzero chart. For l=0 it specializes directly before collecting residuals.

Through strain degree five these are polynomials in at most six variables, using flux through degree seven. The physical guard is

    J=g ell (ell−12E)(ell+1−D),

with the additional factor L on the nonzero-angular chart. The last physical factor is (4+c)/B. For each chart the test reduces J^8 modulo the residual ideal, with its stated additional factor included before exponentiation. A zero remainder forces the guard to vanish at every common zero over the coefficient field's algebraic closure. All class-T parameters have nonzero guard. Continuation to the circular axis, including the straight-isotropic case, is as in axis_compatibility.md.

| Parameter chart | Axis strain | Angular exponent | Coefficient fields with zero remainder |
|---|---|---|---|
| d=0 | u0≠0 | zero | Q and both primes |
| d=0 | u0≠0 | nonzero | both primes |
| d=0 | u0=0 | zero or nonzero | Q and both primes |
| Delta=0 | u0≠0 | zero | Q and both primes |
| Delta=0 | u0≠0 | nonzero | both primes |
| Delta=0 | u0=0 | zero | both primes |
| Delta=0 | u0=0 | nonzero | Q and both primes |

The primes are 40009 and 40031. Their calculations cover entire symbolic parameter charts. There were no parameter slices. The logs poly_batch_40009.txt and poly_batch_40031.txt each have eight PASS lines. poly_u0_exact.txt contains the two Q results with u0≠0 and zero angular exponent (its filename refers to the angular zero). poly_w_exact.txt records the three Q results with u0=0 and the 30-second timeout on its fourth case. poly_d0_u_nz.txt records a separate 40-second Q timeout. poly_module.py retains the attempted two-component module reformulation over the shape parameters. Its d=0 nonzero-angular run timed out at 50 seconds (module_d0.txt).

Reproduction from the repository root, prefixing each line with `SW_MEM_GB=2 swarm/sw run X81`

    swarm/X81/poly_batch.py --prime 40009 --timeout 90
    swarm/X81/poly_batch.py --prime 40031 --timeout 90
    swarm/X81/poly_batch.py --prime 0 --chart u --angular zero --timeout 30
    swarm/X81/poly_batch.py --prime 0 --chart w --timeout 30

The last command exits with status 3 if its one remaining rational chart times out. The modular results do not supply its rational certificate.
