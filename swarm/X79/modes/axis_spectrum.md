# A finite angular spectrum for local strain germs at every elliptic circular axis

Evidence: **CLAIM, written proof, internally checked**. This concerns arbitrary
analytic or formal germs at one point of the circular magnetic axis. Angular
periodicity and extension from the axis to an entire torus are not assumed.

**Claim.** For every member of T, its local strain space `V(B)` at any axis
point is finite dimensional. Every local germ is annihilated by a nonzero
constant-coefficient polynomial in the Lie derivative along `K=partial_phi`.
The polynomial can be obtained from the angular-mode equations on meridional
jets through order nine at the axis. Its coefficients depend on the chosen
equilibrium. Thus every angular dependence is an exponential polynomial,
allowing generalized eigenvectors and nonintegral complex exponents. For a
real field use complex conjugate pairs. This statement alone gives neither
an absence of exceptional equilibria nor the X18 rank condition.

## 1. The angular pencil

Scale `R,z` by the axis radius so the axis has `R=1,z=0`. Define the local
flux `s` by `ds=dpsi/I(psi)` and scale it by the same radius. Write `q=s_R`,
`r=s_z`. Under this choice the field direction is `(r,1,-q)` in physical
cylindrical components. Its meridional derivatives at the axis are

    Hess s = [[A,H],[H,D]],  D != 0.

The Hessian can have either definite sign. We use the flux representation
and the displayed Hessian condition, without the Grad-Shafranov equation.
Take a complex spectral variable `t` and put `v=exp(t phi)(a e_R+b e_phi+c e_z)`.
The undifferentiated mode equations are X25 `pressure_modes.md` (4) with the
toroidal field entry scaled to one and `i n` replaced by `t`. If

    T0=q(a_z+c_R)-2r a_R,   U0=-r(a_z+c_R)+2q c_z,
    Q0=r^2 a_R-qr(a_z+c_R)+q^2 c_z,

the four equations give

    a+t b=R Q0,                 a_R+c_z=-Q0,
    b_R-b/R+t a/R=T0,           b_z+t c/R=U0.

Differentiate the first and eliminate `b` to obtain

    a_R=(1+t^2)a/R -t T0 +R (Q0)_R,
    a_z=t^2 c/R    -t U0 +R (Q0)_z.

These are necessary equations over the rational function field `C(t)`.
We prove that their compatibility, together with divergence, forces all
three physical components and all their first meridional derivatives to
vanish at the axis over this field. The same conclusion for eigenmodes at
specific values of `t` is not asserted.

## 2. Expansion at large angular frequency

Set `d=1/t`, `R=1+d^2 X`, `z=d^2 Y`. Put `u=q/d^2`, `w=r/d^2`. Both are
power series in `d` with meridional order at least one and

    u=A X+H Y+O(d^2),   w=H X+D Y+O(d^2).

Write `W=(a,c)^T` in the new variables, and set

    T=u(a_Y+c_X)-2w a_X,  U=-w(a_Y+c_X)+2u c_Y,
    N=w^2 a_X-uw(a_Y+c_X)+u^2 c_Y.

Exactly, the two differentiated equations and divergence are

    a_X=(1+d^2)a/R -d T+d^2 R N_X,
    a_Y=c/R         -d U+d^2 R N_Y,
    c_Y=-a_X-d^4 N.                                            (1)

Taking the difference of the crossed derivatives of the first two gives

    c_X=(1+d^2)a_Y+d^2 c/R+d R(U_X-T_Y)-d^4 R N_Y.           (2)

For the next steps it is legitimate to normalize the two axis values of
`W` to be integral at `d=0`, with one a unit if the pair is nonzero. Then
all required higher meridional coefficients of `W` are integral as well.
Indeed, for each homogeneous degree `m>=1`, take (1)-(2) in degree `m-1`.
They involve derivatives of `W` through degree `m` only: `u,w` have zero
constant terms, and coefficients multiplying second derivatives in the
last equation vanish at least linearly. At `d=0` the equations for the
unknown degree `m` term have left sides `a_X,a_Y,c_Y,c_X-a_Y`, with all
right sides of lower degree (one can first substitute the equation for
`a_X` in `c_Y`). These derivatives determine the homogeneous term
injectively. Select enough rows to get a square minor which is a unit at
`d=0`, and induct on `m`. In particular zero axis values force all higher
coefficients to vanish through the degrees controlled by (1)-(2).

All the computations below can use only finite jets. Taking the four
original mode equations through meridional degree 8 with unknowns through
degree 9 gives (1) through degree 7 and (2) through degree 6. It gives
the integrality just proved through degree 7. Meridional differentiation
of truncated identities below uses successively fewer coefficients.

## 3. Two curvature identities

Let `J=[[0,1],[-1,0]]`. Modulo `d`, (1)-(2) read

    W_X=W,      W_Y=J W.

Write the two derivative matrices as `I+d L+...`, `J+d M+...`.
Substituting the order-zero derivatives into (1) determines the first
rows of `L,M` and the second row of `M`. Commuting `a_X,a_Y` determines
the second row of `L`. In the formulas at this order `u=A X+H Y`,
`w=H X+D Y`. The result is

    L=[[2w, -2u], [2u+2(D-A), 2w-4H]],
    M=[[2u,  2w], [-2w,       2u]].

For derivative matrices `P,Q` with `W_X=P W`, `W_Y=Q W`, the curvature
matrix is `P_Y-Q_X+[P,Q]`. Its coefficient of `d` is

    [[0,0],[8H,4(D-A)]].                                      (3)

For a non-round real Hessian the second row is nonzero, and multiplying
it by `J` gives a second independent row. For a solution normalized as
above, apply (3) and its `Y` derivative at the axis to its order-zero
axis value. The two conditions force it to vanish. Thus generic `t`
has no nonzero axis-value solution when the Hessian is non-round.

For a round Hessian write `A=D=k, H=0`. Now `u=k X,w=k Y` to this order,
`L=2w I-2u J`, `M=2u I+2w J`. The full order-one curvature vanishes and
`[L,M]=0`. We need the order-two derivative matrices. Put

    E=1-X+5(w^2-u^2)-2k u,   F=-10u w-2k w.

They are

    P2=[[ E, F], [-F, E+1]],      Q2=[[-F, E-1], [-E, -F]].

For details, the rows acting on `W` in the first-order contributions to
`T,U` are respectively `(4u^2-4w^2,8uw)` and `(-8uw,4u^2-4w^2)`.
The order-zero row of `N` is `(w^2-u^2,-2uw)`. Differentiate this row
and use the order-zero matrices to evaluate `N_X,N_Y`. The first two
equations of (1), including `1/R=1-d^2 X+...`, give the first rows
of `P2,Q2`. The third gives the second row of `Q2`. Taking the first
row of zero curvature gives the second row of `P2`, using
`E_Y+F_X=0, F_Y-E_X=1`. Higher flux derivatives first enter (1) at
order `d^3` since the error in `u,w` has order two. Consequently the
order-two curvature is exactly

    (P2)_Y-(Q2)_X+[P2,J]+[L,M] = [[0,0],[-2,0]].              (4)

The row `(-2,0)` and its product with `J` again span both coordinates.
Applying (4) and its `Y` derivative at the axis contradicts a nonzero
order-zero axis value. Hence the conclusion also holds at round axes.

To keep track of finite truncation, the order-zero derivative matrices
hold through meridional degree 6 by (1)-(2). The order-one matrices hold
through degree 5, losing at most one degree when commuting `a_X,a_Y`.
The order-two matrices hold through degree 4, since `N_X,N_Y` use one
derivative of the order-zero matrices. Curvature and its first derivative
at the axis are therefore available. This proves that in the kernel of
the degree-nine meridional pencil over `C(t)` the two axis values
vanish. The injection in Section 2 then gives vanishing of their first
derivatives. The equations in Section 1 at the axis give the same for
`b,b_R,b_z`.

## 4. From the pencil to arbitrary angular germs

Form the finite matrix `M(t)` of all four original mode equations through
meridional degree eight. Its columns are the three component jets through
degree nine, and its entries belong to `C[t]`. Let `P` project onto all
degree-zero and degree-one meridional coefficients. Sections 2-3 prove
`ker M(t) ⊂ ker P` over `C(t)`. Hence every row of `P` is a rational row
combination of `M(t)`. There is a common nonzero polynomial `p` with a
polynomial matrix `S(t)` such that

    p(t) P = S(t) M(t).                                        (5)

For any angular germ, the coefficients of its meridional Taylor jet vary
with `phi`, and the original strain equations give `M(partial_phi) jet=0`.
The matrices have constant coefficients in `phi` in the cylindrical
component frame. Thus `p(partial_phi) v` has identically zero meridional
jet through degree one along the axis.

Here that jet determines the entire germ. To see this take a remaining
germ with every component of meridional order at least `m>=2`. In the
equations of Section 1 replace `t` by the angular derivative. The two
equations for derivatives of `b` in degree `m-1` first give `b_m=0`.
The toroidal and divergence equations then give `a_m=0`, `c_m=h(phi) x^m`
where `x=R-1`, `y=z`. Now set `eta=b/R`. Twist closure is the equality
of crossed derivatives of

    eta_R=T0/R-a_phi/R^2,    eta_z=U0/R-c_phi/R^2.

In degree `m-1`, the coefficient of `x^(m-2)y` in this closure is
`m(m-1)D h(phi)` up to an overall sign. Indeed the degree `m` terms of
`T0,U0` are `m h x^(m-1)q_1` and `-m h x^(m-1)r_1`, and differentiating
`(c_m)_phi` only contributes to `x^(m-1)`. Since `D!=0`, this gives
`h=0`. Induction proves injectivity, both for analytic germs and for
formal power series. Applying it to (5) proves `p(Lie_K) v=0`.

Solutions of a scalar constant-coefficient ordinary differential equation
in one variable, including formal solutions, have the usual finite
exponential-polynomial form. There are nine scalar degree-zero and
degree-one meridional trace functions, each belonging to a space of
dimension at most `deg p`. Their injectivity proves finite dimension of
the full strain germ space. Analytic axis germs thus continue in angle on
the universal cover: each finitely many meridional exponential-polynomial
coefficients is recovered by taking finitely many angular derivatives at
the original angle, so is analytic on a common meridional neighborhood.
Descent to a single-valued field on the circle is a further condition.

This proof gives a finite angular-pencil procedure for an arbitrary
specified tokamak, including local Jordan chains. The eigenvalues, their
multiplicities and the meridional compatibility beyond the test order
may depend on the profiles. Germs given only off the axis and the full
one-system jet rank remain outside this argument.

**Formal base field.** The formal argument holds over any real closed field
K. Replace the angular pencil field by K(i)(t) and the large-frequency
expansion by its formal Laurent series at t^{-1}=0. The nonround curvature
row and its product with J have a nonzero determinant because a sum of two
squares of elements of K vanishes only when both vanish. All other
divisions use nonzero finite minors, Hessian entries, or ordinary nonzero
integers. The constant-coefficient angular ODE splits over K(i); its formal
solutions are exponential polynomials via the usual coefficient recurrence
in characteristic zero. The rotation representation of the six Euclidean
Killing fields is semisimple with eigenvalues 0,+i,-i. Thus an eigenvector
of the full strain space modulo Killing can be lifted so that its source
under (partial_phi-lambda) is a Killing eigenvector, possibly zero. The
analytic angle-continuation conclusion is only needed for real-analytic
base data. This verifies the formal-pair descent step of
`../inverse/finite_test.md`.
