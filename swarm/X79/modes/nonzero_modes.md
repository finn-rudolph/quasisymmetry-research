# Nonzero exponents with two real meridional strain directions

Evidence: **CLAIM, written algebraic derivations**, and exact computations
where separately identified below. All angular statements are local with
unit major radius. Derivatives `a,b,d` here are the signed Hessian entries
of the normalized flux `W=int dpsi/I`. The angular action can be nonperiodic.

**Round-axis theorem (formal and analytic).** At every definite round
axis in T, the generalized eigenspaces of the local angular derivative
at +i and -i consist exactly of the Euclidean Killing eigenmodes. The
ordinary eigenmode result is X25's Theorem 4. The first Jordan step is
excluded in all strain directions below. A longer Jordan chain would
contain such a first step. The seven reproducible commands and their
logs appear at the end of this note.

## Eigenvectors and first Jordan fields

For angular exponent `lambda` distinct from `0,+i,-i`, let the axis strain
have meridional entries `u,w,-u`. The axis meridional components `A0,Z0`
and radial shear `h=Z_x` are fixed by these two strain entries. In fact
the axis equations `A_x=(1+lambda²)A0`, `A_y=lambda² Z0` give

    A0=u/(1+lambda²),              h=2w-lambda² Z0,
    lambda(1+lambda²)Z0=(lambda+2b)w+(a-d)u.                   (1)

The last equation follows by inserting h in X26 axis_conditions.md (19).
The toroidal value is `-A0/lambda`. Thus, up to overall complex scalar,
the only modal data at the axis are a point `(u:w)` of the projective
line and the spectral parameter. This also treats `lambda=-2b` when the
axis value is nonzero.

For `lambda=i` there are only Euclidean Killing eigenvectors (X25), so a
nonzero class in strain modulo Killing must have a representative with
`(partial_phi-i)v=k` a nonzero Killing eigenfield. The two Killing
eigenfields are spanned by a horizontal translation and rotation. Write

    k=e^(i phi)[(T-Sz)(e_R+i e_phi)+S R e_z].

Subtracting a Killing eigenfield permits `A0=Z0=0` at angle zero. The
axis strain then fixes the source with

    T=u/(2i),      2i S=(1-2i b)w-i(a-d)u,
    Bv0=-T,        A_y=2i S,       Z_x=2w-2i S.                (2)

To check this, `(partial_phi)^2(v)=-v+2i k` at angle zero. The two
derivative equations in `inverse/axis.md` give `A_x=2i T, A_y=2i S`.
The constant term of their crossed derivative is
`Z_x-2i S-2i[u(a-d)+2wb]=0`. This yields (2). A representative with
`u=w=0` would be Killing by the axis one-jet argument in the same note.
The complex-conjugate case is `lambda=-i`.

## The real-independent strain case closes from flux degree five

Suppose `u,w` are independent over the reals and normalize `u=1` by a
nonzero complex scalar. The parent inverse recurrence gives the following
homogeneous equations for an undetermined update in flux degree m:

    Delta U=-p c x^e W2^k,
    2[(U_xx-U_yy)+2w U_xy]+h(m-1)[(lambda+m b)x^(m-2)
                                        +(m-2)d x^(m-3)y]=0.  (3)

Here `U` is real homogeneous, `p` real, `h` complex, with `c=1,e=0` for
even m or `c=2,e=1` for odd m and `k=floor((m-2)/2)`. This holds also
for a Jordan representative; the known source does not affect fresh columns.

For `m>=5`, taking real and imaginary parts in (3) shows that each of
`U_xy,U_xx-U_yy` has y-degree at most one. Hence mixed powers of U with
y-degree three or higher are zero. The `y²` and `y^(m-2)` coefficients in
the second derivative difference next set the y-degree-two and pure-y
terms of U to zero; these two powers are distinct for m>=5. Only
`x^m,x^(m-1)y` remain. But the GS right side for `p!=0` has y-degree at
least two. Thus `p=0`, then harmonicity gives `U=0` and (3) gives `h=0`.

The two lower updates can be counted completely. Write `c_j` for the
coefficient of `x^(m-j)y^j` in U.

* At m=3, GS gives `c3=-c1/3` and determines the profile in terms of
  `c0,c2`. The y slot of the remaining equation fixes
  `h=-4(c1+w c2)/d`. The x slot becomes
  `(3c0-c2)+2w c1-2(lambda+3b)(c1+w c2)/d=0`.
  Usually this is two independent real conditions, leaving one real
  scalar free. It is only one precisely if
  `w=-conjugate(lambda+3b)/d` (use `Im w!=0` when taking the two
  imaginary coefficients). Then there are two free real scalars.
* At m=4, the y² slot in (3) gives `c3=0`, `c4=c2/6`. GS gives
  `p=-8c2/d`, `c1=4bc2/(3d)`, `c0=(2a/d-1)c2/6`. The xy slot fixes
  `h=-(8/3d)(b/d+w)c2`. The x² slot becomes
  `[a-d-b(lambda+4b)/d-(lambda+2b)w]c2=0`. Thus the update is unique
  except when this complex bracket is zero, in which case there is one
  real free parameter.

Existence can still fail in the inhomogeneous rows. In particular the
`lambda=i` Jordan sector with independent strain directions has at most
the three real Hessian entries, two real entries for `w`, and one initial
real scalar on its ordinary chart. The m=3 or m=4 exceptional equations
each add at most one scalar and restrict the Hessian and strain ratio
at the same time. This count includes the meridional null strain `w=+i`
or `-i`.

For a real-aligned strain, rescale by a nonzero complex constant to make
u,w real. If Im(lambda) is nonzero, including lambda=i Jordan, the
imaginary slots of (3) first force h=0: vanishing of the y slot fixes
Im h=0, then the constant slot fixes Re h=0. Now D_s U=0, where
D_s=u(partial_xx-partial_yy)+2w partial_xy. In coordinates along the
two perpendicular real characteristic lines, U is a sum of two pure
degree-m powers. Its trace still lies in the kernel of D_s. A nonzero
fresh profile therefore requires D_s(x^e W2^k)=0. At m=3 the linear
profile column always has this property, leaving one free scalar. At m=4
and m=5 the necessary conditions are respectively D_s W2=0 and
D_s(x W2)=0. They cannot both hold: by the product rule they would
imply u W2_x+w W2_y=0, contradicting invertibility of the real Hessian.
For m>=6 the profile has the nonreal isotropic factors of the definite
quadratic W2 with multiplicity at least two. A sum of two powers in
independent real directions either has all complex linear factors
simple, or is a single pure power of a real linear form. Hence that
profile cannot lie in the required kernel. In particular, after m=5
every update is unique also on this chart.

## Entire real-aligned lambda=i Jordan chart on a round axis

Normalize W2=d(x²+y²)/2, d!=0 and u²+w²=1 with real u,w. Write
q=W_x, r=W_y, R=1+x, and use the definitions of T,U,N in
`inverse/axis.md`. At the representative (2), direct differentiation
gives

    A_x=2i k_R/R-iT+R N_x, A_y=-Z/R+2i k_z/R-iU+R N_y,
    Z_y=-A_x-N,
    0=T_y-U_x+i Z_x/R-i Z/R²-i N_y+2S/R,

where k_R=T0-Sy and k_z=SR denote the source components with T0=u/(2i),
S=w/(2i). Only known lower orders of N contribute in each recurrence.
At m the fresh shear b_m=[x^(m-1)]Z in the last row has coefficient
(m-1)[i x^(m-2)+(m-2)d x^(m-3)y], giving both real components from
the imaginary closure. To construct the real solution, integrate the
GS Poisson equation with the x^m and x^(m-1)y coefficients zero,
retaining the profile as V0 at m=3, S1 at m=4. At m>=5 apply the
Laplacian to the real closure. Its x^(m-4) and x^(m-5)y rows on the
new profile are nonzero rational multiples of u and w times d^k.
The indicated linear combination normalized by u²+w² fixes the
profile. The two lowest y slots in the real closure then fix the
harmonic contributions Re(x+iy)^m, Im(x+iy)^m using u²+w²=1.
This construction includes u=0 and w=0.

The residual real and imaginary closure slots through m=6 supply
12 polynomials in u,w,d,V0,S1. Together with the unit-circle equation
and localization at d V0 they generate the unit ideal over Q.
Reproduce with `swarm/sw run X79 swarm/X79/modes/nonzero_jordan.py aligned --n 6 --std`.
The rational original-equation check and characteristic-zero basis are
recorded in `jordan_aligned_q.txt`.

## Mixed lambda=i strains on a round axis

Normalize u=1 and w=r+it with real t!=0. At each m the imaginary
closure specifies all mixed monomials of W_m in terms of the two real
components of b_m=[x^(m-1)]Z. Their contributions to W_m are

    -(Re b_m) x^(m-1)y/(4t) -(Im b_m)(m-1)d x^(m-2)y²/(8t).

The m=3 GS and real closure constant slots determine V0 and the two
pure powers. The last residual of that degree is

    2(td-1) j = r(2dh+1),         j+ih=[x²]Z.             (4)

At m>=4 the GS y slot sets Re b_m. At m=4 the real-closure-plus-twice-GS
y² slot sets Im b_m affinely in the as-yet unset S1. The constant
real-closure residual then fixes S1, with extraction coefficient a
nonzero Laurent monomial in d and t. From m>=5 the real y² slot sets
Im b_m directly. The highest GS slot below the pure power (odd m) or
highest real closure plus twice GS slot (even m) fixes the fresh
profile, and the GS endpoint slots fix both pure powers. All denominators
are products of rational constants, t, and d. The discarded closure
and GS slots are retained as necessary equations.

Use T=td, G=d², H=dh. Equation (4) gives three cases:

1. r!=0, j=r*l, H=(T-1)l-1/2. After division by powers of r,d,t the
   residuals are polynomials in rho=r²,T,G,l.
2. r=0,j=0. The residual variables are T,G,H.
3. r=0,j!=0. Here T=1 and the quartic real closure y slot forces H=-1.
   The remaining variables are G and J=j². The degree-seven residuals
   generate the unit ideal over Q even without a guard, as recorded in
   `jordan_mixed_resonant_q0.txt`.

The script `mixed_reduced.py` checks even sign parity in every term after
removing only units. It tests the recovered residuals against the original
crossed derivatives, divergence, and GS equations on an independent
rational input. Cases 1 and 2 have unit ideal at 40009 through degree
six and seven respectively. These last finite-prime tests alone do not
exclude characteristic-zero solutions.

Independently, the null polarisations w=+i,-i admit an exact Q exclusion
on every round axis. Conjugation combined with toroidal reflection sends
the sign of d and the sign of the imaginary strain ratio to their
opposites, permitting w=i with signed d. For w=i, (4) forces j=0
unless d=1. When j=0, the recurrence respects reflection y -> -y with
the reflected/conjugate mode; uniqueness in each new degree fixes the
parity of all coefficients. In the d=1 family, j is retained. See
`jordan_null.py`, `null_round_q.txt`, and `null_round_resonance_q.txt`
for the two rational unit-ideal tests at degree seven.

**Axial case 2 is empty over the reals.** With the first degree-five
residual F0, take the three H-resultants with the two degree-six
residuals and one degree-seven residual. Discard their factors T,G
which are both nonzero. These three rational polynomials B0,B1,B2 in
T,G have T-degrees 28,27,35. The two T-resultants R0,R1 formed with B0
must both vanish. Their reductions at 40009 have gcd G+1/10 after
stripping pure powers of G. To bound the number of rational common
factors, use the 55-by-55 Sylvester determinant of R0. On the lower and
upper G-degree ends, integer minimum-weight matchings on its exact
support give bounds 212 and 952. Shift rows and columns by the dual
matching potentials and take the respective constant matrices over Q.
They have nullities 5 and 1, so the exact determinant has G-order at
least 217 and degree at most 951. Indeed a polynomial matrix modulo G
of corank k has determinant divisible by G^k. Both corrected bounds
are attained at 40009. Consequently each Q factor of R0 after G powers
retains its degree and nonzero constant coefficient modulo this prime,
and the Q common gcd can have degree at most one after G powers.
Finally B0,B1,B2 at G=-1/10 have an exact common linear factor in T,
so both R0,R1 do vanish there. This is the whole common root set at
nonzero G, inconsistent with G=d²>0. The computation in
`mixed_axial_endpoint.py` is recorded in `mixed_axial_endpoint_q.txt`.

**Skew case 1, exceptional divisions.** The quartic real y row is
linear in rho, with leading coefficient proportional to
G(2G-2l+3)(2G+2l-1). At l=1/2-G it demands
T(4G²-4G+5)=0, impossible over the reals. At l=G+3/2 it determines

    T=4(G+1)(2G-1)(2G+1)/(16G³+24G²-10G+7).

The denominator is positive at G>0. The numerator is nonzero since T is.
The next three residuals of degree five become polynomials in rho,G.
Eliminating rho gives two G-resultants of degrees 87 and 95 with unit
gcd after removing the permitted denominator and numerator factors.
See `mixed_linear.py --n 6 --degenerate --resultants` and
`mixed_degenerate_res.txt`.

For the remaining quartic-leading chart solve rho=D/C. Substitute it
in all later residuals, removing only units T,G,2G-2l+3,2G+2l-1,D.
The two lowest T-degrees are two and three. Their T-resultants acquire
a further factor 2G+2l+1. On that line, retaining the original residuals,
T-elimination gives (16G²-10G-1)(G+1)². Adding its necessary equation
to the residuals over Q and localizing by the nonzero T,G,D,G+1 yields
the unit ideal. The last guard is permitted because G>0. See
`mixed_skew_elim.py --p 0 --boundary` and `mixed_skew_secondary_q.txt`.

**Generic skew chart, finite projection.** On the remaining domain
2G+2l+1!=0, let F0 be the first substituted degree-five residual and
F1,... be the following rows in generator order. Compute B_j as the
T-resultant of F0 with F_(j+1), removing only the above permitted units
that depend on G,l. The l-resultants of B0 with B1 and B2, after removing
powers of G, have degrees 594 and 609 and exact Q gcd of degree 55.
In addition to 4G+1, 8G+3, 4G²-4G+5 and 20G²-24G+3, its irreducible
factors are an irreducible of degree 32 and

    q7=400320G^7-1016928G^6+840032G^5-307408G^4+48500G³-826G²-382G+3.

The degree-32 factor and 20G²-24G+3 retain their degrees modulo 40009
and neither divides the l-resultant of B0 and B5 there. Neither can carry
a possible G in characteristic zero. The rational linear factors give
negative G, and 4G²-4G+5=(2G-1)²+4. Only q7 remains. The next fibre
check also covers the quadratic as an independent check.

For each of these two irreducibles q, work exactly in K=Q[G]/q(G).
Evaluate the B_j in K[l] and divide all powers of l-G-3/2, l+G-1/2,
l+G+1/2, already excluded. Reduce these new polynomials at a finite place
over 40009, retaining only those with a unit leading coefficient.
The resulting family has univariate gcd 1 in both number fields'
residue fields. Equivalently its univariate Bezout coefficient matrix
of sufficiently high degree has full column rank, which lifts to K by
a nonzero minor. Hence no remaining l exists over either number field's
algebraic closure. The calculation uses no height or integrality
assumption on a hypothetical l. This closes every mixed chart and
therefore **rules out the first non-Killing angular Jordan mode at
lambda=+i and -i for every real round Hessian in T**, including
nonperiodic modes, arbitrary meridional asymmetry and all profile/Cauchy
data. All closures are necessary finite-jet equations, so this exclusion
already holds for formal axis germs.

Reproduce the component proofs from the repository root, prefixing each
command with `swarm/sw run X79`:

    swarm/X79/modes/nonzero_jordan.py aligned --n 6 --std
    swarm/X79/modes/mixed_reduced.py resonant --n 7 --std --no-guard
    swarm/X79/modes/mixed_axial_endpoint.py
    swarm/X79/modes/mixed_linear.py --n 6 --degenerate --resultants
    swarm/X79/modes/mixed_skew_elim.py --p 0 --boundary
    swarm/X79/modes/mixed_skew_elim.py --p 0 --first 6 --second 2 --anchors 1,2 --certificate
    swarm/X79/modes/mixed_skew_fibres.py

The corresponding logs are `jordan_aligned_q.txt`,
`jordan_mixed_resonant_q0.txt`, `mixed_axial_endpoint_q.txt`,
`mixed_degenerate_res.txt`, `mixed_skew_secondary_q.txt`,
`mixed_skew_certificate_q.txt` and `mixed_skew_fibres_q.txt`.
