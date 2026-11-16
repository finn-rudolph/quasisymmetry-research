# X36: the pressure `W=0` alternative and exact surviving families

Evidence levels: Sections 1--4 are proved in characteristic zero. They
supply actual analytic solutions and complete second-jet realizations
within a cylindrical ansatz. Section 5 states an open continuation
problem, not a theorem about all pressure equilibria. In particular,
finite jets are not fields.

## 1. An arbitrary-function replacement for the vacuum helicoids

Let `R>0, phi, Z` be cylindrical coordinates. Choose real-analytic
functions `f(R),g(R)` on an interval, with `F=f^2+g^2>0`, and set

    B=f(R)e_phi+g(R)e_Z,
    p'(R)=-f f'-g g'-f^2/R.                         (1)

Assume `p'!=0` on the interval. Choose any analytic profile `D(p)` and
put

    u=(g'-D f)e_phi+(-f'-f/R-D g)e_Z,
    C(p(R))=f g'-g(f'+f/R)-D(p(R))F.                (2)

Restrict to an interval where `C!=0`. Then these fields are an exact
analytic solution of the one-system, with `G=B(F)=0`, and are invariant
under stellarator reflection about any radial line.

**Proof.** Cylindrical differentiation gives

    div B=0, curl B=-g'e_phi+(f'+f/R)e_Z,
    (curl B) cross B=-(f f'+g g'+f^2/R)e_R=grad p.

By construction `curl B=-u-D B`, and `u.B=C`. Moreover
`B cross u=p'e_R=grad p`. Since `F!=0`, these two algebraic identities
are equivalent to `u=(C B+grad p cross B)/F`. Every field above depends
only on R and has no radial component, so `div u=0`, `B(p)=u(p)=0`,
`[u,B]=0`, and `u(F)=B(F)=0`. The inverse-function theorem makes C an
analytic function of p. Under the proper rotation by pi about a radial
line, R is unchanged and both tangent vector fields transform
anti-invariantly; p transforms evenly. QED.

This family has two freely chosen radial magnetic profiles (subject
only to the pressure-gradient guard). Vacuum gives `g'=0` and
`f'+f/R=0`, hence the smaller helicoid family `f=d/R,g=c`.
Therefore importing the vacuum helicoid restrictions into pressure
would discard exact solutions.

All members have two Euclidean symmetries, rotation and translation.
Their regular pressure surfaces are cylindrical and their strength is
constant on each one. They are controls for the `G=0` alternative,
not candidates for the search goal.

## 2. A non-Killing normalized witness with nonconstant total pressure

Take on R>0

    f=g=R, p=-3 R^2/2, D=0, C=-R,
    B=R(e_phi+e_Z), u=e_phi-2e_Z.

The normalization `a=C` satisfies `a'/a=C'/C=(C'-D)/C`, so

    v=u/a=-e_phi/R+2e_Z/R.

The only nonzero strain components in the orthonormal cylindrical
frame are

    (S_v)_(R,phi)=1/R^2,
    (S_v)_(R,Z)=-1/R^2.

Thus `S_v!=0` and `S_v B=0`, while `div v=0`. Total pressure is
`P=p+F/2=-R^2/2`, so its radial derivative is nonzero. This is a
stellarator-symmetric analytic example with

    C!=0, dp!=0, dF!=0, P'!=0, W=0, G=0,
    nonzero normalized strain along every radial symmetry line.

It proves that pressure does not remove the `W=0`, nonzero-strain
alternative. It also proves that the surviving magnetic family cannot
be restricted to vacuum helicoids. Multiplying a by a nonzero constant
only rescales v and does not change the conclusion.

## 3. Exact second-jet characterization of the cylindrical family

Use precisely X32's normal form at the origin:

    B0=e_z, p0=0, dp0=e_x, C0=c!=0,
    DB0=[[0,alpha,beta],[gamma,0,0],[delta,0,0]],
    Hess p0=[[r,0,0],[0,q,-alpha],[0,-alpha,-beta]],
    beta=delta+1, gamma=alpha-c-d,
    C'_0=c1, D0=d.

**Theorem C.** An actual finite-radius cylindrical equilibrium of
Section 1 has a second jet in this form only if

    alpha^2+beta*q=0,   (beta,q)!=(0,0).             (3)

Conversely every real normal-form second jet satisfying (3), with
arbitrary `c!=0,d,c1,r`, is realized by an analytic cylindrical
one-system equilibrium. Thus these second jets survive every finite
invariant stage, and satisfy every derivative of `G=0` along the line.
No condition on normalized strain t is required.

**Necessity.** At radius R0 write `B0=f0 e_phi+g0 e_Z`, with
`f0^2+g0^2=1`. Let `epsilon=+1` or `-1` according as local e_x points
outward or inward. Since `dp0=e_x`, physical `p_R(R0)=epsilon`.
The oriented frame is

    e_x=epsilon e_R,
    e_y=epsilon(g0 e_phi-f0 e_Z),
    e_z=f0 e_phi+g0 e_Z.

Differentiating B and p gives

    alpha=-f0*g0/R0, beta=-epsilon*f0^2/R0,
    q=epsilon*g0^2/R0,
    gamma=g0*f'_0-f0*g'_0,
    delta=epsilon*(f0*f'_0+g0*g'_0).

Equation (1) gives beta=delta+1. Also `q-beta=epsilon/R0`, which
cannot vanish. The cone equation in (3) follows immediately. QED.

**Sufficiency.** Given real (3), let

    lambda=q-beta, epsilon=sign(lambda), R0=1/abs(lambda).

The cone equation implies `lambda!=0`, `-beta/lambda>=0`, and
`q/lambda>=0`. Choose real f0,g0 with

    f0^2=-beta/lambda, g0^2=q/lambda,
    f0*g0=-alpha/abs(lambda).

Such a choice exists because the product relation squared is the
cone equation; it also has `f0^2+g0^2=1`. Put

    f'_0=g0*gamma+epsilon*f0*delta,
    g'_0=-f0*gamma+epsilon*g0*delta.

Then (1) yields `p_R(R0)=epsilon`. Choose f''_0,g''_0 so that

    -(f'_0^2+g'_0^2+f0*f''_0+g0*g''_0)
       -2*f0*f'_0/R0+f0^2/R0^2 = r.               (4)

There is always a solution: (4) is one affine equation and
`(f0,g0)` is a unit vector. Choose, for example, quadratic analytic
f,g with these jets, define p by (1), and fix p(R0)=0.
The first derivatives and the pressure Hessian are now exactly those
specified. The pressure inverse exists near R0.

Choose D(0)=d. Formula (2) gives

    C(0)=-gamma+alpha-d=c.

Its p derivative at zero is

    C'_0=epsilon*(f0*g''_0-g0*f''_0
             -g0*f'_0/R0-f0*g'_0/R0+g0*f0/R0^2-d*F'_0)-D'_0.

Therefore choose the free profile derivative D'_0 to make this equal
to the prescribed c1. Take D affine in p for definiteness and define
C by (2). C remains nonzero locally. The local rigid coordinate
change described above, centered at the chosen point, gives exactly
the X32 invariant normal form. This proves the converse. QED.

The excluded apex `alpha=beta=q=0` is realized instead by planar
fields `B=f(x)e_y+g(x)e_z`, `p=-F/2+constant`, but their total pressure
is constant. The theorem claims only the finite-radius cylindrical
ansatz and does not classify all fields at that apex.

## 4. Why `G identically zero` is sufficient for the global branch

For any regular one-system equilibrium, `B cross u=grad p!=0`
makes B,u a basis of the tangent plane of each pressure surface.
If `G=B(F)=0` identically and QS gives `u(F)=0`, then the differential
of F annihilates the entire tangent plane. Thus F is constant on
each connected pressure surface. This contradicts the search
requirement that strength vary on those surfaces.

No classification of `G=0` fields, cylindrical or otherwise, is
needed for this implication. It applies to smooth fields and does
not require an axis.

## 5. What is open: line data are not an identity on a neighborhood

At an X32 normal-form point, stellarator symmetry makes

    grad F=(2 delta,0,0), G=0.

Commutation gives `u(G)=0`, so with `u0=(0,-1,c)` one has

    grad G=(0,c h,h), W=B.(grad F cross grad G)=2*c*delta*h.

Hence when `c*delta!=0`, `W=0` on the line is exactly `dG=0` there.
If delta is analytic and not identically zero along the line, this
equivalence extends over its isolated zeros by continuity. Without
that qualification, W=0 does not imply dG=0.

The required analytic continuation statement is

    (R_p,line): W vanishes along the symmetry line and normalized
    strain is not identically zero there => G vanishes identically
    on the connected neighborhood,

under the nondegeneracy hypotheses listed in the main X36 theorem.
It has NOT been proved here. Neither `G=dG=0` on a line nor
analyticity alone proves it. The companion `pressure_uniqueness.md` now proves the needed pressure
continuation theorem from agreement of complete normal two-jets with
the same profiles. `pressure_global.md` supplies explicit finite
cylindrical matching targets and proves that those targets imply the
line alternative. Their universal algebraic validity remains open.

In particular, the cone (3) is a complete characterization only for
the displayed cylindrical family. It is an exact surviving locus and
a useful control for elimination; it is NOT proved necessary for
all pressure `G=0` equilibria or for all `W=0` line jets. No general
pressure isodynamic classification is proved here. C3 studies a related
unit-speed Euler reduction, but its open nonsymmetric branch has a
non-flux parallel-current invariant and is not automatically available
in the present one-system class. A modular exclusion off (3), if obtained,
must be reported at its actual finite stage and coefficient field.

## 6. A rational normal-form control for the invariant model

A rescaled, rotated member of Section 2 has entirely rational Taylor
coefficients. In Cartesian X32 coordinates put

    R=sqrt((3/2-x)^2+(z-y)^2/2),
    B=((z-y)/3,(R-3/2+x)/3,(R+3/2-x)/3),
    p=3/4-R^2/3,
    C(p)=-(1/3)*sqrt(1-4*p/3), D(p)=0.

Use the positive square root near the origin. This is analytic there,
and comes from `f=g=(sqrt(2)/3)R` at physical radius `R0=3/2` with
local e_x pointing inward. Its X32 parameters are

    (c,alpha,delta,d,c1,r,q)
      =(-1/3,-1/3,-2/3,0,2/9,-2/3,-1/3),
    beta=1/3, gamma=0, t=-4/9.

In particular the normalized strain is nonzero, while G and W vanish
identically. The total-pressure derivative in local x is 1/3. All
finite stages of the original invariant equations must accept the
Taylor jet of this germ, including every `W=0` line derivative.
The explicit equations and low data are checked symbolically in
`pressure_r_check.py`; output: `runs/pressure_r_check.txt`.
