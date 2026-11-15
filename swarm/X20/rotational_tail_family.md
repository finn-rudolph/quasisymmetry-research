# A persistent exceptional tail family over the rotational pressure seed

Evidence: **LEMMA, complete real analytic finite-jet proof**. This note
constructs an exact singular locus inside X18's `N_L`. It does not by
itself imply nonlinear rigidity, and does not identify the whole singular
locus. No rank samples are used in the construction.

Use M19's levels and equations, X18's proved exact symbol and transfer,
and the six-parameter hyperboloidal exceptional family `A` in
`pressure_exception.md`. On the neighborhood of its rational base all
units `dp0,C0,G0,dF0 wedge dG0` are nonzero.

**Theorem.** For every `L>=6` there is an embedded analytic manifold

    D_L subset N_L,   dim D_L=L+20,

through the rotational pressure seed, such that at every point of `D_L`
the Jacobian of the stage-L equations has a kernel vector whose
normalized-witness strain at the base is nonzero. Consequently this
vector is outside `T N_L`.

## 1. Normalization of the extra mode

The full linearized lift in `strain_reduction.md` depends analytically
on the six family parameters: choose the quotient Cauchy sections and
zero data uniformly near the base in its CK construction. The strain
mode has nonzero base strain throughout this neighborhood.

Section 9 of `pressure_exception.md` proves that the first-level map
of `A` is a local diffeomorphism onto all six first-level one-system
data. Subtract the unique tangent to `A` with the same first-level
component as the lifted mode. The resulting analytic choice `e_s`
still solves the full linearized equations, still has nonzero normalized
witness strain, and satisfies

    (e_s)_1=0.                                    (1)

## 2. Seven persistent penultimate-level directions

Use the analytic real normal form of X18's transfer proof,

    B0=e_z, grad p0=e_x, C0=c, u0=(0,-1,c),

and put `n=L-1`. Let `K_n` be M19's top symbol kernel at level n. Define
a subspace `A_n subset K_n` by

    b=grad h+delta b*,
    b*=(0,-x^(n-1)/(n-1),0),
    q=-z partial_x h+psi(x,y),
    h harmonic homogeneous of degree n in (x,y),
    psi homogeneous of degree n in (x,y),
    gamma=delta c_(n-1) arbitrary,
    delta=delta d_(n-2) arbitrary.                  (2)

Here `b` is the magnetic increment of degree n-1 and `q` the pressure
increment of degree n. These formulas solve the top equations

    curl b=-delta x^(n-2)e_z, div b=0,
    (u0.grad)b3=0, partial_z q=-b1.

The dimension of (2) is `2+(n+1)+1+1=n+5`: two harmonic choices, n+1
stream coefficients, and the two profile coefficients.

We need the following stronger image property, beyond the symmetric
transfer theorem:

    T_s(A_n) subset P_(n-3)(x,y)                  (3)

for **every valid second jet with these fixed first-level data**, even
when its normalized witness has nonzero strain. To prove it, use X18's
direct transfer expressions (5)-(6), which precede the Killing
cancellation. The subspace (2) has `b3=0`, so the potentially
non-Killing term `2(Ux).grad b3` is identically zero. All terms involving
the stream pressure `psi` have Laplacian independent of z. The remaining
pressure part `-z h_x` is harmonic because h is harmonic in (x,y).
The magnetic harmonic terms in the Laplacian are constant-coefficient
derivatives of h, independent of z. The sole `delta b*` term is a
multiple of `x^(n-1)e_y`: applying `u0.grad=-partial_y+c partial_z`
to its products with the affine background differentiates away any
z dependence. The same observation applies to
`(u0.grad)(e_z.curl e)`; its only possibly z-dependent delta term is
a multiple of `x^(n-3)(Ax)_2`. Thus every term of the compatibility
functional is independent of z, proving (3) without a Killing
assumption on the varied second jet.

At symmetric data the stream restriction already surjects onto
`P_(n-3)(x,y)`, of dimension n-2, by M19's stream formula and `C0G0!=0`.
Consequently

    H_s=ker T_s intersect A_n,   dim H_s=(n+5)-(n-2)=7.    (4)

The spaces `H_s` form an analytic vector bundle near the seed.
The full symmetric transfer kernel has dimension nine; the omitted
two directions are the harmonic magnetic part invariant under `u0`
instead of `B0`. They are not asserted to persist under a strain
perturbation. Omitting them is essential to the present proof.

## 3. The exact stage-L family

For each actual symmetric exceptional germ s, X18's exact tail theorem
provides, for every `h in H_s`, a level-L correction `y_s(h)` and every
top-symbol element `k in K_L` such that

    z(s,h,k)=s+h+y_s(h)+k                          (5)

is an exact stage-L zero. All choices can be made analytic by
constant-rank right inverses. There are `L+7` free coefficients in
`K_L`. Products of the altered level-(L-1) and level-L coefficients
lie above the retained equation levels, so (5) is an exact affine
construction in these tail coordinates.

The first-level local inverse of the base family recovers its six
parameters from the stage-(L-2) projection; the next projection
recovers h, and the final one recovers k. Hence (5) is embedded, lies
inside `N_L`, and has dimension

    6+7+(L+7)=L+20.                               (6)

## 4. Persistence of the exceptional tangent

Start with the normalized extra mode `e_s` from (1). The coefficient
weight count shows that `J_L(z)e_s` vanishes through stage L-1. Its
only possible residual is at level L, from the interaction of h at
level L-1 with `(e_s)_2`. Neither `y_s(h)` nor k interacts through
stage L, because their level is L and `(e_s)_1=0`.

The genuine obstruction of this residual is

    (delta T_s[(e_s)_2])h.                        (7)

The top symbol is unchanged because the first-level variation vanishes.
Moreover the stage-two equations are affine in the second-level data
when the first-level data are fixed, so `s_2+epsilon(e_s)_2` remains
valid second-order data. Applying (3) along that affine line shows
that (7) belongs to the fixed space `P_(L-4)(x,y)=im T_s`.

Choose a stream element `r_(L-1) in K_(L-1)` whose transfer is the
negative of (7), possible by the stream surjectivity. The variation
`e_s+r_(L-1)` still solves all lower-stage linearized equations and
has zero genuine level-L obstruction. The divergence syzygies vanish
automatically for a lower-stage linearized solution, and M19's complete
symbol compatibility theorem therefore supplies a level-L correction
`r_L` cancelling the full remaining residual.

No tail interactions have been omitted: interactions of these correction
terms with the altered background tails first occur above stage L
for `L>=6`. We obtain exactly

    e_z=e_s+r_(L-1)+r_L in ker J_L(z).             (8)

Both corrections have high level, so the nonzero base normalized-witness
strain is unchanged. Every tangent to `N_L` has zero such strain because
its stage-(L-2) projection is symmetric. Hence (8) is transverse to
`T_z N_L`, proving the theorem.

The manifold (6) is a valid input to a corank-one divided-equation
rigidity theorem **only if** the independently established augmented
Hessian rank yields exactly the required dimension `L+20`. A larger
required dimension is a real gap; this proof does not fill it by counting
unconstructed tails or arbitrary symmetric extensions.
