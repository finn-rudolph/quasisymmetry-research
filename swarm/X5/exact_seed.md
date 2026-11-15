# A regular all-orders zero of the chart system

This result is an independent chart realisation of X4's exact equilibrium, credited
to `swarm/X4/force_balance.md` (Lemma E) and `swarm/X4/chart_seed.md`. It answers
the local chart-consistency question. It does **not** supply a magnetic field
without Euclidean symmetry, nor compact flux tori.

## Exact construction and normalisation

For real constants A, alpha, k, ell with A alpha k nonzero, use a single-valued
local angular coordinate phi, r>0, and put v=alpha r(phi+k log r+ell). X4's field is

    B=A e_phi+A v e_z,
    p=A²(alpha z-log r-v²/2),
    J=A alpha e_r-A alpha(phi+k log r+ell+k)e_phi+A/r e_z,
    u=-J, C=A² alpha k, D=0.

The cylindrical curl and cross-product identities give div B=0, curl B=J,
J cross B=grad p and J.B=-C. Since J.B is constant and [J,B]=0, one has
S_J B=0, and hence u(|B|)=0. Thus these are exact solutions of the one-system
form. More explicitly, with R=(1+v²)/r+alpha k v,

    grad p=A²(-R,-alpha v,alpha), b=A²(1+v²),
    e=|grad p|²=A⁴[R²+alpha²(1+v²)],
    B(b)=2 A³ alpha v, u(e)=2 A⁵ alpha R(1+v²)/r².

Choose v0=-3/4, A=4/5, k=1, h=(104/125)^(1/4), r0=h, alpha=1/h,
and ell=v0-log r0. At (r0,phi,z)=(h,0,0), shift p by its base value.
Then b0=1 and u(e)_0=1 exactly. Moreover

    C0=16/(25h), |u0|=sqrt(33)/(5h), beta0=-96/(125h),
    C0/|u0|=16/(5 sqrt(33)), e_s(0)/|u0|⁴=520/1089.

In particular C0, beta0 and u(e)_0 are all nonzero. The (p,b,e) chart is regular.

## Exact sfix coordinates

For q=(p,b,s) close to (0,1,0), set

    v(b)=-sqrt(b/A²-1), r=r_base(p,b)-A alpha s,
    phi=v/(alpha r)-v0/(alpha r0)-k log(r/r0),
    z=[p/A²+log(r/r0)+(v²-v0²)/2]/alpha,
    X_raw=(r cos phi-r0,r sin phi,z).

Let e3=u0/|u0|. Define r_base(p,b) by e3 dot X_raw(p,b,r_base)=0.
At the origin, the derivative of its left side with respect to r is
-|u0|/(A alpha), nonzero: along fixed p,b, X_r=-u/(A alpha).
The analytic implicit function theorem therefore supplies a unique analytic
r_base near r0. The formal Newton iteration used in `chart_seed.py` computes
its Taylor coefficients to the requested order; it is not solving the MHS equations.

Rotate physical coordinates by the proper orthogonal matrix with third row e3
and first row proportional to X_b cross e3. Then X_s(0) is along positive z,
X_b(0) has zero x-component, X(0)=0, and X_z(p,b,0)=0 identically. These are exactly
the rotation/translation and residual s-gauge conventions of M2's sfix layout.
The coordinate derivative X_s is u, since r_s=-A alpha and v,p are constant.
Consequently beta(p,b)=2A³ alpha v(b), C=A² alpha k and D=0 satisfy every chart
equation R1,R2,R3 at every order. Also det X_q=1/beta is nonzero.

This proves existence of real regular chart solutions at stages 11, 12 and all
finite stages. Finite-order nonexistence for the whole stated chart class is false.

## Independent numerical reproduction

`chart_seed.py` constructs the map using independent NumPy/mpmath polynomial
arithmetic, packs it into the original M2 layout and evaluates the full equations
(including closure-redundant rows). The float64 construction at stage 11 has full
residual 1.92e-15; the original JAX residual is 1.97e-15. At stage 12, 70-digit
arithmetic gives full norm 1.885e-70 and maximum coefficient 5.434e-71. Decimal
coefficients and outputs are in `runs/seed_s-1_N12_d70_coefficients.txt` and
`runs/seed_mp12.txt`. These calculations verify the implementation; the analytic
formula and implicit-function argument above are the existence proof.

At stage 11, the stage-10 ranks are the same as on M15's regular branches:
lo=198, M10=572, compatibility rank46, active high-fiber rank233. Their gaps are
clear. The differential of the new conditions on the eight-dimensional base has
numerical rank3, with singular values 5.28e-5,1.81e-5,2.47e-6, then <=9.04e-14.
Thus this is a coincidence of the new conditions, not singularity of Z10.
The tangent count is a float64 CLAIM, not part of the analytic proof.

At stage12, the affine high rank is805 and the compatibility rank on the
54-dimensional tangent to Z6 is49, leaving a five-dimensional low base.
The active top fiber has rank272; all five singular values of the remaining
stage12 differential are <=1.04e-13. Thus stage12 adds no detected *linear*
condition on these five directions. The explicit analytic family accounts for
three independent low directions (singular values1.55,.732,.449).
Two extra tangent directions need a nonlinear extension test; a tangent
surviving two stages is not an actual branch of solutions. See `seed_tangent.py`
and `runs/seed_tangent.txt`.

The positive-v variant v0=+3/4, h=(296/125)^(1/4) also passes stage12 at70 digits
(full norm2.278e-70). It has beta0>0, C0/|u0|=16/45 and e_s(0)/|u0|⁴=1480/6561.
Thus the construction is not confined to the negative-beta branch used for the
tangent audit. Its coefficients are `runs/seed_s1_N12_d70_coefficients.txt`.

## Why this is not the requested toroidal field

B is invariant under translation in physical z. Pressure is not: p_z=A² alpha
is nonzero. Hence a non-Killing u and a regular (p,b,e) chart do not, locally,
exclude a Killing field of B that shifts pressure by a constant. On this germ
there is no Killing symmetry preserving both B and p, but that is a different
condition from requiring no Euclidean symmetry of B.

The field is also angularly multivalued: phi -> phi+2pi changes B_z by
2pi A alpha r. Pressure surfaces are graphs in z and cannot be compact regular
surfaces. Consequently there is no FOUND and no answer to the main toroidal
existence question. The genuinely symmetry-breaking extension of this family
is X4's lane; X5 only supplies the independent chart calibration and local count.
