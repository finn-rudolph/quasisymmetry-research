# Removal of the circular magnetic axis for a finite angular system

**Evidence level: CLAIM, written argument, internally checked.** The argument
uses the first prolongation in `../type/two_step.md` and the classical
one-variable Hukuhara–Levelt–Turrittin theorem. The latter is needed only
on a particular pair of complex straight separatrices. This is a statement
about linear strain fields near analytic tokamaks.

**Claim.** Let a real equilibrium belong to T. At a sufficiently near
ordinary off-axis centre let an analytic strain germ have finite-dimensional
angular orbit (the span of its iterated Lie derivatives by `K=partial_phi`).
It continues as an analytic germ to the magnetic axis, possibly on the
angular universal cover. In particular a non-Killing initial germ gives a
non-Killing axis germ. At the ordinary finite-type centres of
`../type/two_step.md` the finite-dimensional angular orbit is automatic.
Consequently, with that paper and X25 Theorem P, existence of an
exceptional tokamak is equivalent to existence of a non-Killing analytic
strain germ **at its magnetic axis**. A round axis is allowed here.

Take a constant matrix `L` for the angular derivative on a finite-dimensional
orbit and work throughout with the vector of its members. Each component is
holomorphic in two complex meridional variables after restricting to a fixed
angle. The full local fields follow by multiplication by the angular matrix
exponential. In the meridional equations the angular derivative is the
constant matrix `L`, also for a Jordan chain. We write `s=int dpsi/I(psi)`
with `s(axis)=0` and use physical coordinates without rescaling.

## 1. A meridional connection and its possible singular divisors

Write `n=grad s`, `m=(s_z,0,-s_R)` and use the orthonormal cylindrical frame.
The magnetic direction is `m+e_phi`. At a point with `n.n !=0` consider a
degree-j meridionally homogeneous initial term, `j>=2`. Rotation by a
complex orthogonal meridional matrix brings `m` to `(a,0)`, `a!=0`. In
these coordinates `(x,y)` the homogeneous strain system for components
`(v_x,b,v_y)` reads

    (v_x)_x+(v_y)_y=0,       2a(v_x)_x+b_x=0,
    a b_x=0,                 a((v_x)_y+(v_y)_x)+b_y=0.

The terms with `L` have no derivatives and do not occur. The first three
give `v_x=C y^j`, `v_y=C' x^j`, `b=C'' y^j`. The last gives `C'=0`,
`C''=-a C`. Thus the symbol is precisely one direction

    (B cross n) (n.X)^j,                                      (1)

for each coefficient in the angular vector space, up to scalar conventions.
If it lifts through one more meridional degree, its angular dependence gives
a full three-dimensional lift: take the Taylor coefficients of `exp(phi L)`
times the truncated meridional term and transform cylindrical coordinates
to local Cartesian coordinates. The lowest term is still (1), since its
lower meridional jets vanish identically in angle. In coordinates along B
it has zero longitudinal component. The first prolongation (5) of
`../type/two_step.md` now requires `k.Delta U=0`, with `k` the direction
curvature and `U` the transverse vector in (1). Its coefficient is a
nonzero factor times `(n.n) k.(B cross n)`. This Cartesian polynomial
identity works after complexification since `B.B!=0` close to the axis.

In force balance, the transverse curvature is a nonzero multiple of the
projection of `grad(p+|B|²/2)` to `B`-perpendicular. Hence its contraction
with `B cross n` is nonzero if `G=B.grad |B|² !=0`: pressure is a function
of `s`, and the meridional projection of `B cross n` is proportional to
`m`. On `G(n.n)!=0` a homogeneous term of degree two lifting to three
therefore vanishes. The remaining degree-three symbol has constant dimension
one per angular coefficient. The equations through meridional order two
determine every second derivative linearly from the first jet: when solving
for the combined degrees two and three, the kernel has the constant dimension
just computed and all its degree-two components vanish. A maximal minor
recovers these components analytically. Thus there is a complete analytic
first-jet differential system on such a patch and a meromorphic one on the
complex axis neighbourhood, using any fixed generically nonzero minor.
The domain `G(n.n)!=0` is independent of the angular matrix, and its
intersection with a small complex bidisk is path connected (the complement
of a proper complex analytic divisor). Analytic recovery works in patches
along every compact path in this domain, as detailed below. Thus a
starting ordinary germ can first be transported arbitrarily close to the
axis if a later choice of meromorphic basis requires shrinking the bidisk
for this particular `L`.

One may pass to the flat part of this meromorphic system as follows. Over
the fraction field of convergent meridional power series take the common
kernel of the strain equations on the first jet, the consistency constraints
for the reconstruction, its curvature matrices and their iterated covariant
derivatives. This intersection in a finite-dimensional vector space is
defined by finitely many of the rows and is preserved by covariant
differentiation. The connection on it is flat. Actual local solutions lie
in it by differentiation. Its horizontal sections give actual strain germs
since the necessary first-order equations, including the derivative
identifications for the components, were imposed. A meromorphic basis
gives a flat matrix connection. Off its pole and basis divisors each local
germ continues on the universal cover by the linear ordinary differential
equations for parallel transport. At `G(n.n)!=0` any artificial basis
divisor can be removed locally using the analytic first-jet reconstruction;
equivalently, the corresponding full first-jet horizontal solution can be
continued across by the analytic normal ODE and the identity theorem.

Where the reconstruction degenerates, a smooth hypersurface is
noncharacteristic for the original meridional system if `m.xi !=0` for
its normal covector `xi`. Indeed the three principal strain equations have
map `V -> (B.xi)V + xi(B.V)` which is invertible when `B.xi!=0`.
Consequently the original system gives a linear analytic Cauchy normal
equation for the three components across that hypersurface. This extends
each branch across smooth generic points of every such divisor. In detail,
choose coordinates with divisor `x=0` and a product bidisk containing no
other divisor. A branch at `x=epsilon` is analytic on a fixed tangential
disk. The local analytic Cauchy theorem for the linear first-order normal
equation provides a solution on a smaller tangential disk for
`|x-epsilon|<delta`, with `delta>0` uniform for small epsilon and independent
of the norm of Cauchy data. This last point follows from the linear
majorant proof: on a strictly smaller tangential disk normalize the bounded
initial norm to one, and the coefficients have uniform analytic bounds.
Taking `|epsilon|<delta` crosses the divisor, and uniqueness recovers the
original branch. The other equations continue by the identity theorem.

Choose all neighbourhoods as sufficiently small representatives of the
germs at the axis. Distinct components of finitely many divisor germs
intersect only at the axis, and singularities and nonidentical tangencies
on each branch can likewise be confined to the axis. At a generic point
of any characteristic divisor through the axis the vector `m` is tangent.
Since it spans `ker ds` there, the divisor must be a component of `s=0`.
Thus the local solutions continue as a local system on the complement of
`s=0`, including across all the other divisors. This gluing just uses the
preceding local continuations, which remove the local meridian monodromies
at smooth points. If there are isolated exceptional points away from the
axis one can shrink the representatives further.

The complex zero set of `s` at a real elliptic critical point is two smooth
transverse conjugate branches by the analytic Morse lemma. On either,
`G` is not identically zero: the radius is a local parameter (ellipticity),
`|B|²=I0²/rho²-2 I0²(R-rho)/rho³+O(2)` varies there, and `m` spans the
branch tangent away from the axis. A branch on which `n.n` vanishes
identically is an isotropic straight line: its tangent must coincide with
one of the two constant null directions in the meridional plane. For
every curved branch, and also every straight nonisotropic branch, the
analytic connection therefore already continues across its smooth part.
If neither branch is isotropic straight, the system thus continues on a
punctured complex bidisk. This domain is simply connected and Hartogs
extension applies component by component across the missing point.

It remains to handle the case of both straight isotropic lines. Reality
makes them conjugate, so this is precisely when `s` is divisible by
`(R-rho)^2+z²` in the analytic ring, after centring the axis height.

## 2. The equations at a straight complex separatrix

Use `u=R-rho+i z`, `v=R-rho-i z`, `p=s_u`, `q=s_v`. Here `p` denotes a
flux derivative within this calculation, not physical pressure. On the
branch `v=0`, `p=0`, `q=f(u)` with `f(u)=cu+O(u²)`, `c!=0`. At its smooth
generic point `f f'!=0` and `(s,u)` are coordinates. Write the physical
strain-field components as `(a,b,c)` and put `P=a+i c`, `M=a-i c`.
Introduce

    E=(P+M+2L b)/(2R),        h=p/q.

The four original meridional equations in `(u,v)` are equivalently

    M_v=-E-P_u,
    M_u=-(1+2pq)E/(2q²)-(p²/q²)P_v,
    b_u=-i(1/q+p)E-(2i p²/q)P_v+(b-L M)/(2R),
    b_v=-i q E-2i p P_v+(b-L P)/(2R).                       (2)

For verification the meridional metric has `g_uv=1/2`, the poloidal
direction has components `(-2i q,2i p)`, and its meridional strain entries
are `M_u/2, (P_u+M_v)/4, P_v/2`. The toroidal equation gives
`E=-2q² M_u+2pq(P_u+M_v)-2p² P_v`; the divergence equation is
`P_u+M_v=-E`. The two remaining strain equations give the last lines.

From this point a subscript `u` means at fixed `s`. Define `X=M+hP`,
`Y=b+2i pP`. Using `partial_v=q partial_s` and
`partial_u|v=partial_u|s+p partial_s`, (2) becomes

    X_s=-(E+P_u)/q+h_s P,
    Y_s=-i E+(b-L P)/(2R q)+2i p_s P,
    M_u-hP_u=-E/(2q²),
    b_u=-i E/q+[(1-h)b-L(M-hP)]/(2R).                       (3)

Here `p=(f'/f)s+O(s²)`, `q=f+O(s)`, `h=(f'/f²)s+O(s²)`, and `R`
in leading terms below is `rho+u/2`.

## 3. Pressure excludes irregular singular factors

Consider the meromorphic flat connection of Section 1 near a generic point
of `v=0`, as a system in the normal coordinate `s` over the field of
meromorphic functions of `u`. We use the one-variable formal
Hukuhara–Levelt–Turrittin theorem. A nonzero irregular factor would give
a common formal horizontal solution of (3) with exponential `exp(Q)` where
`Q` is a ramified polynomial in `s^{-1/e}` without constant term, of pole
order `k>0`. After removing this exponential the components are Laurent-
Puiseux series times a common regular exponent and polynomials in `log s`.

For clarity about the use of flatness with a parameter, one may extend the
coefficient differential field in `u` to a differentially closed field.
Over that field the one-variable theorem, including its regular singular
part, supplies a full formal `s`-horizontal basis of the displayed type.
The commuting operator `partial_u-A_u` maps this finite basis space into
itself over the `s`-constant field and preserves its summands according to
the exponential `Q` modulo regular factors: differentiation of `exp Q`
multiplies it by `Q_u`, a Laurent polynomial. Distinct exponentials in
the formal splitting are independent. A linear ODE in `u` on the
coefficient space gives a simultaneous horizontal vector in each summand.
One may choose a regular exponent class modulo the ramified lattice in
the same argument, since differentiation preserves it too (a derivative
of an exponent contributes only `log s`). This requires only ordinary
one-variable formal classification. Alternatively the multiple-derivation
statement gives the same splitting directly, and the exponents of a regular
summand are tangential constants (Proposition 2.2.12). For the standard
decomposition see
[Kedlaya, *Good formal structures for flat meromorphic connections, I*,
Theorem 2.3.3](https://arxiv.org/abs/0811.0190).

For such a vector take orders after its common exponential and regular
power are stripped. Logarithms are coefficients at each Puiseux order;
use a vector's minimum order over its components. A normal derivative
lowers the order of any nonzero entry by exactly `k+1`. A tangential
derivative lowers order by at most `l<=k` where `l` is the pole order of
`Q_u` (zero if `Q_u=0`). For `l>0` it lowers it by exactly `l`. Coefficient
or log derivatives cannot cancel this leading term.

Measure all orders relative to the minimum order of `(P,M,b)`, set to
zero. At least one is nonzero since a reconstructed first jet of a common
horizontal solution vanishes identically if the physical field vanishes.
The first two equations of (3) give `ord X>=k+1-l>=1`, `ord Y>=k+1`.
Thus `P` has order zero, `M,b` have positive order and `E` has leading
term `P/(2R)`. In the last equation of (3), write

    b_u=Y_u-2i(p_u P+p P_u).

The first term has positive order, as does `p_u P`. The right side of that
equation has order zero and leading term `-i P/(2R f)`. Since `p` has
order one, necessarily `l=1`, so `k>=1`. Let `g` be the coefficient of
`s^{-1}` in `Q` (more singular coefficients, if present, are constant in
`u`). Comparison of leading terms yields

    4 R f' g'=1.                                              (4)

With `l=1` the first equation gives `ord X>=k`. If `k>1`, `X_u` has
positive order. Then the leading part of `M_u-hP_u`, with `M=X-hP`,
is `-2(f'/f²)g' P`. By (4) this is `-P/(2R f²)`, in conflict with the
third equation of (3), whose right side starts with `-P/(4R f²)`.

If `k=1`, `Q=g/s` plus terms of strictly smaller pole order. The first
equation in (3) gives `X=(g'/(f g))sP` to leading order. The third gives

    f (g')²/g-2 f'g'=-1/(4R).

Using (4) gives `g'/g=f'/f`, so `g=C f` with `C` a nonzero constant in
`u`, and **`4R C(f')²=1`**. This necessary condition for an irregular
factor is contradicted by the equilibrium equation. Indeed for the
normalized flux,

    Delta_* s + I'(psi)(1+|grad s|²) + R² P_pressure'(psi)/I(psi)=0.

On `v=0`, `Delta_*s=4 f'(u)-f(u)/R` and `|grad s|²=4 p q=0`.
With `alpha=I'(0)`, `beta=P_pressure'(0)/I(0)!=0`, the solution is

    f(R)=C0 sqrt(R)-alpha R-beta R³/5,      R=rho+u/2.        (5)

If `R (f')²` were a nonzero constant, `sqrt(R) f'(u)` would be constant
on this patch. Substitution of (5) leaves a nonzero `R^(5/2)` term from
`beta`, an impossibility. This also works over an extension of differential
constants by differentiating the identity and using (5). Conjugating the
equations (or reversing the sign of `i`) gives the same conclusion at the
other straight separatrix. Therefore the meridional system on its flat
solution part is regular singular at generic smooth points of both.

## 4. From generic regular singularity to analyticity at the crossing

The one-variable logarithmic lattice criterion for regular singularity
gives polynomial growth of solutions on bounded-angle sectors at a
generic smooth point of each divisor, uniformly for the tangential
coordinate in a small compact disk. Here are details of the generic use
of this criterion. In the formal coefficient field, the absence of
positive slopes makes the normal differential module regular. Regularity
descends under coefficient extensions or ramification: equivalently the
iterates of `s partial_s` on a starting lattice have uniformly bounded
pole orders, a condition preserved and reflected by such extensions.
The lattice generated by all these iterates is a finitely generated
stable lattice over the one-variable power-series DVR. Truncating a
Laurent-series basis change for it to sufficiently high positive degree
preserves the simple-pole bound for the transformed connection, since
the original pole orders and the basis valuations are finite. Only
finitely many meromorphic functions of `u` enter this truncated gauge.
Away from their exceptional zeros or poles the analytic normal connection
therefore has a simple pole in the chosen gauge. Integrating the bounded
matrix for `s partial_s` along radial and bounded angular segments gives
the stated polynomial bound, with the meromorphic gauge contributing only
another finite pole. No multivariable regularity theorem at the crossing
is required.

After the continuation in Section 1, shrink to the punctured product
`0<|u|,|v|<epsilon`. The finite-dimensional space of continued germs has
two commuting invertible monodromy matrices. Choose commuting logarithms
of them (each is a polynomial in its own matrix, by its finite Jordan
decomposition) and divide them by `2 pi i`, writing them as `A,B`.
For a row of basis solutions `Z`, the matrix-adjusted row

    Z exp(-A log u-B log v)

is single-valued holomorphic on the product. The polynomial growth above
and that of the correcting factors on bounded-angle branches imply this
row has at worst a pole in `u` near a generic smooth `u=0` point,
uniformly on a nonempty disk of `v` values. Expand it in Laurent powers
of `u`. All coefficients below that finite pole bound vanish on this
disk, hence vanish on the entire punctured `v` disk. Do the same in `v`
to obtain a uniform finite lower bound in both variables. The row is thus
meromorphic with poles only on `uv=0` on the full bidisk (the double
Laurent series, multiplied by suitable `u^N v^M`, is a Taylor series).

On common generalized eigenspaces of the commuting logarithms, each
component of the original `Z` accordingly has a convergent expansion as
`u^alpha v^beta` times finitely many products of powers of `log u,log v`
with meromorphic coefficients having bounded coordinate poles. Group
the expansion by total degree. Each term of degree `j` has generalized
homogeneity `(x partial_x+y partial_y-j)^N w_j=0`, with `x=R-rho`,
`y=z`, the exponent `j` ranging through `alpha+beta+integers` bounded
below in its integer index. Each such coefficient is holomorphic at
`x=0,y!=0` on a suitable branch, since there `u v!=0`.

All those homogeneous coefficients of the physical field are actually
polynomials in `x,y`. Induct in increasing total degree, treating missing
earlier entries as zero. Write the physical meridional components as
`(a,c)` and the toroidal one as `b`. The equations in `axis_spectrum.md`,
Section 1, give polynomial derivatives in both meridional directions
for `b_j`: both normalized flux gradients start at degree one, so the
right sides at degree `j-1` use only lower physical degrees. Integrating
gives a polynomial, up to a constant. Then `a+Lb=R Q0` gives `a_j`
polynomial since `Q0` is quadratic in the flux gradients times first
physical derivatives. The divergence equation gives `(c_j)_y` polynomial.
Subtract a polynomial primitive in `y` of matching homogeneous degree
when the right side is nonzero. The remainder depends only on `x`, is
holomorphic at `x=0` for `y!=0`, and satisfies `(x partial_x-j)^N w=0`.
Its Taylor series in `x` shows it is zero unless `j` is a nonnegative
integer and in that case is a multiple of `x^j`. Integration constants
for `a_j,b_j` obey the same degree condition. This proves the induction,
including the initial degree and all possible logarithmic factors.

Every term of the convergent expansion is thus a single-valued polynomial.
Analytic continuation along either coordinate loop preserves each term
and therefore the solution itself (the regrouped Laurent-log series
converges normally on compact lifted polyannuli). Monodromy on the
physical fields is trivial. The Laurent bounds above now make the fields
meromorphic on the bidisk. Their actual Laurent expansions have only
nonnegative exponents, because each homogeneous component is a polynomial.
They are holomorphic at the crossing, which proves the claim. The continued
strain satisfies the original equations there by analyticity. If it were
Killing on an axis neighbourhood, this analytic identity would also hold
back at the original germ, proving the last assertion.

## 5. Formal axis fields converge

Let an axis strain germ be formal in all three variables. By
`axis_spectrum.md` its angular dependence lies in a finite constant matrix
system, giving a formal meridional solution for such an `L`. Over the
fraction field of the complete ring `C[[x,y]]` its first jet belongs to
the meromorphic flat part from Section 1, after scalar extension: every
finitely selected row defining this part vanishes by the formally
differentiated strain equations. On an ordinary simply connected open
patch the flat part has a full basis of analytic horizontal sections. By
Sections 1-4 every corresponding angular-vector field continues
holomorphically to the axis. Their first jets are still independent over
the meromorphic function field by a nonzero minor at an ordinary point,
and the Taylor series of that minor is nonzero at the axis. They thus
give a fundamental basis over the complete fraction field as well.
Expanding the given formal first jet in this basis yields coefficients
with both meridional derivatives zero, hence constants. For example
embed the complete fraction field into `C((x))((y))` and use the two
derivatives successively to determine its common constants. This proves
convergence in the meridional variables, then the angular matrix
exponential gives convergence in all three.
