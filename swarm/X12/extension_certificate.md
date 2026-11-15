# A validated obstruction to extending X3's particular stage-9 jet

Scope: this excludes extension of the accepted certified point and a small
coefficient neighborhood, with the lower jet held inside that neighborhood.
It is not a nonexistence theorem on the entire stage-9 family. Numerical
instantiation belongs to evidence level CLAIM (computer-assisted certificate).
The algebraic rank bound and implication below are proved without computation.

## Lemma: universal symbol rank (exact when u0!=0)

At level L>=2, fix arbitrary real constant vectors B0!=0 and u0. The new
unknowns are a harmonic homogeneous scalar h of degree L and a vector
homogeneous polynomial v of degree L-1. The homogeneous symbol equations are

    div v=0,  (u0.grad)grad h-(B0.grad)v=0,
    (u0.grad)h+B0.v=0.

Their kernel has dimension at least L+5, and exactly L+5 if u0!=0.
Consequently its rank at L=10 is at most171, and exactly171 when u0!=0
(there are21+3*55=186 unknown coefficients). The normalized witness system
u0.B0=1 always satisfies both nonzero hypotheses.

Proof. Rotate axes so B0=b e_z, b!=0, and write E=u0.grad. Necessarily
v_z=-Eh/b. The z bracket equation then says E partial_z h=0. Conversely,
for every harmonic h satisfying this condition, set v_z as above and
integrate the x,y bracket equations

    partial_z v_i = E partial_i h / b, i=x,y.

These integrals can be chosen homogeneous, with two arbitrary homogeneous
integration polynomials q_x,q_y in (x,y), each of degree L-1. All three
bracket equations hold. Their divergence gives partial_z div v=E Delta h/b=0.
Thus div v is a planar homogeneous polynomial of degree L-2. The divergence
map (q_x,q_y)->partial_x q_x+partial_y q_y is onto those polynomials (integrate
in x), so the integration constants can cancel div v. Its kernel dimension
is 2L-(L-1)=L+1.

The map E partial_z takes harmonic homogeneous degree-L polynomials into
harmonic degree-(L-2) polynomials. Those spaces have dimensions 2L+1 and
2L-3, respectively. Its kernel therefore has dimension at least4. Every
one of those h has a lift v, with L+1-dimensional homogeneous freedom.
The full symbol kernel has dimension at least4+L+1=L+5. Orthogonal coordinate
changes and nonzero b do not alter dimensions. QED.

For exactness when u0!=0, every nonzero real directional derivative maps
harmonic homogeneous degree-m polynomials ONTO harmonic degree-(m-1)
polynomials. Rotate the direction to z. For a harmonic target q integrate
it in z to a homogeneous H0. Then partial_z Delta H0=Delta q=0, so Delta H0
is planar of degree m-2. Add a planar homogeneous polynomial P of degree m
with Delta_xy P=-Delta H0. Such P exists: planar Laplacian is onto in these
degrees, since its kernel has dimension2 (real and imaginary parts of
(x+iy)^m), its source dimension is m+1, and its target dimension is m-1.
For m=1 the correction is unnecessary. This proves surjectivity.

Both partial_z and E are therefore onto between successive harmonic
spaces. Their composition E partial_z is onto the harmonic degree-(L-2)
space, so its kernel has dimension EXACTLY4. The preceding lift and planar
divergence calculation give kernel dimension exactly L+5. QED.

For general L>=2, the symbol cokernel dimension is (L-2)^2. The divergence
identity div(bracket)+B0.grad(divergence)=0 supplies C(L-1,2) independent
relations: the map differentiating the three bracket components onto
homogeneous degree-(L-3) polynomials is onto (integrate one component).
The remaining cokernel dimension is C(L-2,2). Thus at L10 the count is
36 divergence relations and28 other conditions. This is an exact
constant-symbol count at every normalized first jet, not a nonvanishing
theorem for the nonlinear compatibility conditions.

## Finite certificate

Embed the X3 center `swarm/X3/runs/certcenter_decimal.json` (594 raw
coefficients) into stage10 by setting its 186 new coefficients to zero.
The level10 equations have the form

    A(x) y+b(x)=0,

with235 rows, where x comprises all594 lower coefficients. A depends only
on B0,u0, and b is quadratic in the lower coefficients. The preceding lemma
gives rank A<=171 throughout the box because B0 stays nonzero.

The script chooses171 columns and171 rows of A by floating pivoted QR, and
one extra row where the inhomogeneous equation has a large residual. These
choices are ONLY heuristic choices of a minor; all proof comes from the
following interval calculation. Append b as the172nd column and the extra
row to form a172x172 submatrix of [A b].

`extension_certificate.py` independently assembles the exact rational
harmonic-polynomial equations using the explicit factorial formula copied
from X3/mp_polish.py. It does not execute or write any X3 code. Every decimal
center coefficient is parsed into an Arb interval, enlarged by the stated
radius. Every coefficient of A and b is then evaluated by Arb arithmetic
at120 decimal digits, as is the determinant. Thus a determinant interval
excluding0 certifies rank[A b]>=172 for EVERY point in that coefficient box.
Since rank A<=171 there, no point in the box can solve the stage10 equations
for ANY new high coefficients. No bound on those new coefficients is needed.

X3's accepted contraction certificate supplies an exact stage9 zero within
radius1e-40 of the same center on its square slice. Using a box of that
radius in ALL594 coefficients contains the accepted zero regardless of
which33 coordinates X3 fixed. A nonzero determinant on this box proves
that this particular real nonsymmetric stage9 zero has no stage10 extension.
Larger radii, if certified, exclude those larger boxes too.

The computed minor indices, interval determinants and successful radii are
in `runs/extension_certificate.json`; the readable log is
`runs/extension_certificate.txt`. Reproduce via

    SW_TIMEOUT=900 swarm/sw run X12 swarm/X12/extension_certificate.py

The guarantee uses python-flint/Arb's outward ball arithmetic. It is a local
obstruction at a specified finite jet, not an obstruction for the full
33-dimensional stage9 family, a formal infinite series, or toroidal fields.

## Quantitative residual lower bound

When the augmented minor M is invertible let v=M^(-T)e_172. Then v^T b=1
and v annihilates its171 chosen A columns. Those columns span the restriction
of ALL A columns: the augmented minor has rank172 and rank A<=171. Thus,
for every high vector y, v^T(Ay+b)=1 on the selected172 equation rows.
Consequently ||Ay+b||_infinity >=1/||v||_1. An outward interval solve for v
on a coefficient box provides a uniform upper bound on ||v||_1 and hence
a uniform positive lower bound on the raw maximum stage10 residual. The
certificate script reports the interval enclosing this reciprocal; its lower
endpoint is a valid uniform bound. This strengthens nonextension to a local
quantitative bound without putting any bound on the new high coefficients.

## Larger boxes via a fixed inverse and a Neumann bound

Direct interval determinants can fail from enclosure growth. Let C be any
fixed square matrix, here exact dyadic midpoints of an Arb inverse at the
smallest box. Outward arithmetic bounds

    q >= sup_box ||I-M(x) C||_infinity.

If q<1, every M(x) is invertible: use the Neumann series for I-R=M C.
Moreover M^-1=C(I-R)^-1. With v0=e_172^T C, submultiplicativity of the
row1-norm and matrix infinity norm gives

    ||e_172^T M^-1||_1 <= ||v0||_1/(1-q).

The preceding residual argument then gives the uniform bound

    ||A(x)y+b(x)||_infinity >= (1-q)/||v0||_1

for arbitrary new y and all lower x in the box. The validity of C as an
approximate inverse is NOT assumed; the outward defect bound checks it.
The script records this test separately from direct determinant success.
This can certify larger boxes even when the direct determinant interval
contains zero. Results are in the same JSON file.

A weighted variant is also checked when the ordinary infinity bound fails.
For any fixed positive weight vector w, D=diag(w), certify
q_w>=||D^-1 R D||_infinity. If q_w<1, the same argument gives

    ||A y+b||_infinity >= (1-q_w) min(w) / sum_j |v0_j| w_j.

The script proposes weights using a FLOAT calculation on entrywise upper
bounds, but rechecks the entire weighted norm in outward Arb arithmetic.
Only a successful outward q_w<1 is evidence. The float spectral radius is
merely a way to choose weights and is not used in any proof inequality.

## Direct compatibility-row certificate (implementation pending validation)

After M18's identification of the explicit compatibility operator, there is
also a simpler sufficient obstruction. This part does not need a symbol
rank calculation or a square minor. For arbitrary real first jet B0, define
C(B0)(d,b,e)=Delta(B0.grad e+B0.b). It annihilates the homogeneous level10
symbol for every u0 because its value on that symbol is
2 Delta (u0.grad)(B0.grad)chi_10=0.

Write E10=A(x)y+b(x), where x is the entire lower594-vector and y the new
186-vector. For EVERY lower x, whether or not it solves stage9,

    C(B0(x))*E10 = C(B0(x))*b(x) =: Psi(x).

This off-stage9 representative Psi is generally cubic because C is linear
in B0 and b is quadratic. On stage9 zeros it equals M18's intrinsic Phi.
Let c_i(B0) be a row of C and suppose interval arithmetic on a lower box
certifies |Psi_i(x)|>=eta>0 and ||c_i(B0(x))||_1<=M. Then for every x in
that box and every arbitrary y,

    ||E10(x,y)||_infinity >= eta/M >0.

Proof: |c_i E10|<=||c_i||_1 ||E10||_infinity, and the annihilation identity
holds exactly. This also permits B0 to vary in the box; it is not restricted
to the canonical fixed-B0 gauge used for the numerical search.

row_certificate.py independently constructs the integer directional
operators, evaluates b from the exact rational harmonic basis, forms every
row with interval B0, and tests all28 rows. It uses no floating rank or
approximate inverse. A floating comparison only selects which of several
already certified positive row bounds to print; the actual printed bound
is an outward Arb interval. Numerical instantiation is a CLAIM under swarm
conventions. Consult NOTES.md and runs/row_certificate.* for execution
status and successful radii; this section alone does not assert new radii.

### Exact cubic simplification and centered bounds

With X12_CENTERED=1, row_certificate.py first expands each Psi_i as a cubic
polynomial in the594 lower variables and combines/cancels every monomial
coefficient in exact Fraction arithmetic. For x=x0+d it then assembles
P0=Psi_i(x0), all linear Taylor coefficients g_j, all quadratic Taylor
coefficients h_jk (each unordered monomial counted once), and the cubic
coefficients a_jkl. The explicit product rule includes multiplicities for
repeated indices. If ||d||_infinity<=rho, the exact finite Taylor formula gives

    |Psi_i(x)-P0| <= rho*sum|g| + rho^2*sum|h| + rho^3*sum|a|.

All center coefficients and absolute sums are enclosed outward in Arb.
Likewise ||C_i(B0(x))||_1 <= N0+rho*N1, since the row is linear in B0 and
B0 is linear in the first three potential coefficients. A positive lower
endpoint for |P0|-the displayed error, divided by that row-norm upper bound,
is therefore a uniform lower bound on the raw maximum level10 residual.
The code also checks the expanded cubic value against the independent
C(B0)*b assembly at the center to better than1e-60.

Instantiated RESULT (computer-assisted CLAIM):
`runs/row_certificate_centered.json/txt` passes on the entire raw594-variable
closed infinity box of radius1e-2 about X3's accepted center. The row for
monomial x*y^3*z^2 has obstruction interval contained in
(-3536.142,-953.319), row1-norm at most290.946, and certified residual lower
endpoint greater than3.276627. In particular the simple uniform bound

    max raw level10 residual >3.276

holds for EVERY lower jet in that box and arbitrary186 new coefficients.
The test at radius2e-2 is inconclusive. This enlarges the earlier Neumann
box by a factor10 in radius. The natural unsimplified row evaluation also
passes at1e-3 with lower bound>4.218; its larger-box failure was interval
overestimation, not evidence for an extension.

Reproduce the stronger certificate:

    X12_CENTERED=1 SW_TIMEOUT=900 swarm/sw run X12 swarm/X12/row_certificate.py swarm/X3/runs/certcenter_decimal.json row_certificate_centered

This certificate still only concerns a specified neighborhood, including
X3's accepted exact zero. It excludes an open portion of that stage9 family,
not the whole component, the global normalized stratum, or a toroidal field.
