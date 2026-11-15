# X20: the exceptional pressure family and its persistent tails

Evidence: **LEMMA, written local real analytic proof.** These are local
field and finite-jet statements. The nonlinear divided-equation theorem
requires separate exact mixed/pure Hessian ranks; none is assumed here.

## 1. Arbitrary current profiles preserve invariant Gaussian strain modes

Start with any member of X17's exceptional translation harmonic family
(`swarm/X17/translation.md`, Proposition 4) near its Gaussian point.
Write its translation generator K, `ell=|K|^2`, and use a fixed local
orthonormal frame with `K=k e_z`, `k>0`. Its vacuum field is

    B_vac=(grad H,1/k),  s=-k(T-T0), H+iT holomorphic,
    B_vac cross K=grad s, B_vac.K=1.

Replace it by

    B=(grad H,I(s)/k),
    P(s)=(1-I(s)^2)/(2ell),
    p=P(s), a=P'=-I I'/ell,
    u=a K, C(P(s))=a(s)I(s), D(P(s))=I'(s),          (1)

where I is any analytic function with `I(0)=1` and `I'(0)!=0`.
The harmonicity of s makes the translation Grad--Shafranov equation
`Delta s+I I'+ell P'=0` an identity. Thus (1) is an exact symmetric
pressure equilibrium. Restrict to the open U and C-nonzero patch near
the mu=1 Gaussian seed of `translation_pressure.md`.

The invariant strain-mode correspondence is explicit. If
`v_vac=(v_perp,R0(s))` obeys `div v_vac=0,S_vvac B_vac=0`, keep
`v_perp` and choose

    R'(s)=R0'(s)/I(s), v=(v_perp,R(s)).              (2)

The planar strain equations in the two problems are identical, since
the mixed contribution changes from `grad R0/(2k)` to
`I grad R/(2k)`. Their vertical equations are both `B_perp(R)=0`,
and divergence is unchanged. Thus (2) is an exact bijection between
invariant strain modes, up to their harmless additive vertical constants.
By Proposition T1 in `translation_pressure.md` (or the general lift in
the strain-reduction proof), every such v lifts to the full linearized
MHS system. The resulting mode depends analytically on the background
parameters and on any fixed analytic Cauchy choice for its elliptic lift.
Its nonzero base strain persists near the Gaussian point.

## 2. Dimension and immersion of the symmetric exceptional family

**Lemma A.** For m>=4, the stage-m images of (1), using the full X17
ten-parameter harmonic translation family, form an embedded analytic
manifold `A_m` of dimension

    dim A_m=m+10.                                    (3)

They have local analytic extension sections to every higher stage.
The projection to the original Cartesian level-1 solution data is a
submersion of rank six near the Gaussian pressure point.

**Proof.** We have fixed `I(0)=1`, which fixes the otherwise simultaneous
constant scaling `K->cK,s->cs,I->cI`. The ten parameters of X17's
family comprise three components of the nonzero translation K and seven
harmonic profile parameters. Its field/flux jets are embedded by degree
four, as proved in X17. At M19 stage m, the additional effective current
data are `I_1,...,I_m`, hence m parameters. In particular `I_m` must
be retained: although B uses I only through degree m-1, the pressure
through degree m and the C profile through degree m-1 involve I_m.
No higher coefficient enters any retained variable.

Here is a left inverse proving the dimension rather than only counting
parameters. X18's symmetric recovery reconstructs the magnetic Killing
field normalized by `a(0)=1`. Divide that recovered field by `C(0)`
to recover precisely our K, since `I(0)=B0.K=1`. Thus the three K
parameters are recovered. Integrating `B cross K=ds` with `s(0)=0`
recovers s through degree m. Projecting B perpendicular to K recovers
the harmonic H through degree m, and hence all seven exceptional
harmonic parameters by X17's degree-four reconstruction. The scalar
`I=B.K` recovers its profile through degree m-1 because `ds(0)!=0`.
Finally

    p=(1-I(s)^2)/(2ell)

recovers I_m uniquely from p_m: the as-yet-unknown contribution is
`-I_m s_1^m/ell`, and `s_1 != 0`. Every recovery step is analytic on
the stated patch, giving an analytic left inverse and (3). Extend the
finite I jet by fixing all new profile coefficients, and use X17's
analytic harmonic family to obtain extension sections.

The original level-1 data are `(B0,g0,c0)` with `B0.g0=0`, of
dimension six. On this regular patch `c0 != 0`, recover

    u0=(c0 B0+g0 cross B0)/|B0|^2, K0=u0/c0.

Then `K0.B0=1`. The arbitrary three components of K and the two
components of the planar harmonic derivative supply all five free data
`(K0,B0)` with that dot constraint. Choosing
`I_1=-ell c0` supplies the sixth, since `a0=c0=-I_1/ell`.
Indeed `g0=c0(B0 cross K0)`, recovering the specified g0. Thus the
level-1 map is a submersion. QED.

Because every member of A carries an extra analytic mode and all
symmetric tangents have zero normalized witness strain, the rank-six
submersion allows subtraction of a smoothly selected tangent to A so
that the extra mode e satisfies

    e_1=0                                            (4)

in the ORIGINAL Cartesian M19 level convention. Its normalized base
strain remains nonzero. Normalization (4) is essential below.

## 3. A seven-dimensional persistent part of the penultimate kernel

Use X18's normal form `B0=e_z, grad p0=e_x, C0=c !=0`,
`u0=(0,-1,c)`, and put `n=L-1`, with L>=6. A level-n symbol-kernel
increment consists of `(q,b,gamma,delta)` satisfying

    curl b=-delta x^(n-2)e_z, div b=0,
    (u0.grad)b3=0, partial_z q=-b1.

Restrict to the subspace

    b=grad h_B+delta(0,-x^(n-1)/(n-1),0),
    q=-z partial_x h_B+eta(x,y),
    Delta_2 h_B=0, degree h_B=n,
    degree eta=n,
    gamma,delta arbitrary.                           (5)

Its dimension is `(n+1)+2+2=L+4`; importantly, `b3=0`.

**Lemma T.** For EVERY valid second jet with the same level-1 data,
the first transfer of (5) into genuine level-L conditions lies in
`P_(L-4)(x,y)`, independent of z. At the symmetric background its
restriction to (5) is onto this space, of dimension L-3. Hence the
kernel on (5) has dimension seven.

**Proof.** Repeat X18 `tail_geometry.md` proof of Lemma T, equations
(5)--(10), without imposing its flux-scaled-Killing condition on
`U=Du(0)`. The only term there that used that condition is
`4 U:Hess b3`, the Laplacian of the last summand in its r. On (5),
`b3=0` identically, so this term is zero even for arbitrary valid U.
All other cancellations use only the general level-2 equations
`tr A=0,A23=A32=c A33,A31=A13-1,A21-A12=-(c+D0)` and the identity
`U23=A11+(1+c^2)A33`; they do not impose symmetry. The surviving
formula is therefore exactly

    T = w.grad Delta q + 4(u0.grad)(A:Hess h_B)
      +2 A33(n-2)[(n-1)gamma-(1+c^2)delta]x^(n-3),
    w=(-2c A33,2 A13,0).                             (6)

Every term in (6) is independent of z. The pure stream restriction
`q=eta,b=gamma=delta=0` is `w.grad Delta_2 eta`; since
`c G0=2c A33 !=0`, it is onto `P_(L-4)(x,y)` by surjectivity of
the homogeneous planar Laplacian and a nonzero directional derivative.
Thus the rank is exactly L-3 and the kernel dimension is
`(L+4)-(L-3)=7`. QED.

The two omitted harmonic modes depend on the u0-transverse variables
and have nonzero b3 in general. The preceding proof does not apply to
them. Adding the whole nine-dimensional transfer kernel would require
a separate persistence argument and is not claimed.

## 4. The exact exceptional family inside the tail manifold

**Theorem D.** Near the Gaussian pressure seed, the stage-L symmetric
tail manifold `N_L` contains an embedded analytic family `D_L` of
dimension

    dim D_L=(L+8)+7+(L+7)=2L+22,                     (7)

at every point of which the full Jacobian admits a vector of nonzero
normalized base strain. In particular `dim D_10=42`.

**Proof.** Start with the exceptional base `A_(L-2)`, dimension L+8
by Lemma A, and choose an analytic exceptional symmetric extension s
through stage L. At level L-1 choose h in the seven-dimensional kernel
from Lemma T. The complete compatibility theorem of M19 and X18's
exact affine-tail construction supply a level-L correction q(h), and
allow every top-symbol vector k, of dimension L+7. Thus

    z(s,h,k)=s+h+q(h)+k                              (8)

is an exact stage-L zero. Projections through L-2, L-1, L recover the
three groups of parameters, proving embedding and (7). Its low
projection is symmetric, so it lies in N_L.

Take the extra all-order mode e normalized by (4). The weight count
shows that changing the background by h+q(h)+k affects `J_L e`
only through the level-L pairing of `e_2` with h. The genuine
obstruction of that pairing is

    (delta T[e_2])h.                                (9)

This is exact, not only its leading term in h: each tail has weight
at least L-2, products of two tails lie above stage L, and `e_1=0`
eliminates the only possible interaction with top-level tails. The
level-1 symbol is fixed under e. Formula (6) shows that (9) lies
in the fixed space `P_(L-4)(x,y)` for every h in (5). The stream
part of the original transfer is onto that space, so choose a
level-(L-1) symbol correction r with

    T r=-(delta T[e_2])h.

M19's complete compatibility then supplies a level-L correction to
cancel the remaining residual. These corrections have no interactions
with the background tails at the retained order. They leave the base
normalized strain unchanged and nonzero. Thus every point of (8) has
the claimed extra Jacobian-kernel vector. All choices are analytic by
the constant-rank right inverses. QED.

This is the MHS counterpart of X17 `tail30.md`; the extra two
penultimate directions in (5) are the profile columns gamma and delta.

## 5. What exact Hessian ranks would complete nonlinear rigidity

At L=10, the ambient dimension is 964 and `dim N_10=63`. If the
separately certified rank is 900, the kernel is `T N_10` plus one
normal mode. Let H denote the full second derivative of the Cartesian
equation map and e any generator of that normal quotient. If exact
characteristic-zero computations establish

    rank[J,H(e,TN_10)]=921,
    rank[J,H(e,TN_10),H(e,e)]=922,                   (10)

then X17's one-normal-variable division proof applies with dimensions
`64-22=42`, precisely the embedded persistent family D_10 above.
It yields local `Z_10=N_10`, and then smooth/formal germ symmetry by
X18's normalized-strain argument. Equations (10) are a criterion,
not a rank assertion in this file. Their actual verification and any
different resulting rank must be reported separately.

The root's subsequent two-prime calculation instead returned the ranks
`900/916/917`. Thus (10) is NOT attained by that computation, and the
present D_10 construction does not complete a division proof: the
17-dimensional divided derivative would require a 47-dimensional
persistent family, five dimensions larger than the one proved here.
This gap must not be filled by a parameter count. At stage 11 the
proved family has dimension 44; the corresponding sufficient ranks
would be `1173/1197/1198`, if attained and certified over Q.

The later file `translation_finite_profile.md` adds one independent
finite pressure-profile parameter and strengthens the persistent-family
dimension to `2L+23` for L>=7. It still does not attain the subsequently
observed stable divided-rank dimension, so no division conclusion is
being imported back into this file.
